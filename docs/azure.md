# The Azure target

The `azure-arm` target builds each image into an Azure Compute Gallery. The QEMU target proves the
code; the cloud images are what people use. A run creates resources that cost money, so it starts
only by hand, and destroys everything it made at its end. The golden images have been through it end
to end; the role images and the CIS score have not yet (see the README's Roadmap).

## The flow

One run, started by hand, every step a `just` recipe. It runs from a workstation signed in with
`az login` for now; a manually started workflow is planned (see Sign-in):

1. **Gallery.** `just azure-gallery` applies `terraform/azure/gallery`: a resource group for the
   run, the gallery and an image definition for each image, with the Libre DevOps modules (`rg`,
   `compute-gallery`, `compute-gallery-image`, all azurerm 5).
2. **Build.** `just build <image> azure-arm` runs the image's `azure-arm` source, which starts from a
   Marketplace image, runs the same four playbooks as QEMU (base, tools, harden, generalise), and
   publishes a version into the image's definition. Packer makes and deletes its own temporary
   resource group for the build VM.
3. **Smoke test.** `just azure-smoke <image>` applies `terraform/azure/smoke`: a network, an NSG that
   lets in SSH from the runner's address only, and a VM from the new version (`linux-vm` module). It
   then runs `ansible/verify.yml` and the CIS audit against that VM, and the gate, as the QEMU test
   does against its throwaway VM, and destroys the VM whether the test passed or failed.
   `KEEP=1 just azure-smoke <image>` leaves it running and prints how to reach it, until
   `just azure-destroy`.
4. **Destroy.** `just azure-destroy` deletes the image versions (Terraform does not know them, and a
   definition with versions cannot be deleted), then destroys both stacks, and as a last resort
   deletes whatever is left in the run's resource group. Run it even when an earlier step fails.

The gallery, smoke test and destroy stages are `ansible/azure-run.yml`, one stage per call, run on
the control node by `scripts/azure.sh`. Each Terraform and Azure CLI call retries, Terraform's
outputs come back as data, and the smoke test VM joins the inventory so `verify.yml` checks it
directly. The script only renders the image's settings for the smoke test and runs the VM's destroy
after it, because Ansible runs no play after one in which every host failed.

Terraform state is local to the run: everything the run makes is destroyed at its end, so nothing
needs to outlive the job. Every name carries the run's id, so two runs never collide.

## Sharing the gallery

The gallery is private by default (`gallery_sharing: Private` in `azure.yml`): only this tenant
can use it, through Azure RBAC, and it needs nothing from the subscription. A private gallery has
no sharing block at all, since Azure refuses any sharing block, even a private one, unless the
subscription has the `Microsoft.Compute/SIGSharing` feature registered (found on the first run, 29
November 2026; the `compute-gallery` module leaves the block out for Private since 5.0.1).

`gallery_sharing: Groups` also shares the gallery directly with chosen subscriptions or tenants,
and needs that feature. Microsoft approves it by hand (its approval type is `ApprovalRequired`), so
Terraform cannot register it: azurerm only manages features Azure approves automatically. Request
it once with `az feature register --namespace Microsoft.Compute --name SIGSharing`, and once it is
approved, `az provider register --namespace Microsoft.Compute`. The gallery stage checks for it and
stops before making anything if it is not registered yet. Community (public) galleries are not
offered.

## Base images

On 29 November 2026 Craig chose to carve the separate volumes CIS asks for rather than record
exceptions for them:

| Image | Marketplace base | Volumes |
|---|---|---|
| `rhel-9` | Red Hat `RedHat:RHEL:9-lvm-gen2` (pay as you go, no plan) | its LVM partition grows into the rest of the bigger OS disk, its root logical volume (about 2 GiB, and it holds `/opt`) grows to `base_root_size`, and the paths it keeps on the root filesystem are carved in its volume group |
| `ubuntu-24.04` | Canonical `ubuntu-24_04-lts:server` (generation 2) | Canonical has no LVM image, so the build VM's root partition (2.5 GiB) is kept from growing on its own, the build grows it to `base_root_size`, and a new partition in the rest of the bigger OS disk gets a volume group for `/tmp`, `/var`, `/var/log`, `/var/log/audit`, `/home` and `/var/tmp`. Never a data disk: Terraform's `azurerm_linux_virtual_machine` cannot make a VM from an image that carries one |

Role images build on their golden image's version in the gallery, as they build on the base qcow2
under QEMU.

## Azure specifics in the playbooks

The playbooks branch on `image_target == "azure-arm"` where Azure differs:

- **Agent and provisioning:** Marketplace images already have the Azure Linux agent and cloud-init
  with the Azure datasource; `base.yml` keeps them and does not add the QEMU guest agent.
- **Firewall:** the host firewall must keep the Azure wire server (`168.63.129.16`) and the instance
  metadata service (`169.254.169.254`) reachable, or provisioning and the agent fail.
- **Time:** chrony uses the host's PTP clock, `/dev/ptp_hyperv` (see "On Azure, chrony must use the
  host's PTP clock" in `CLAUDE.md`), which on RHEL means a chrony configuration of the image's own
  rather than RHEL9-CIS 2.3.2's template.
- **Trusted launch:** by default (`security_type: TrustedLaunch` in `azure.yml`) the build VM runs
  with Secure Boot and a vTPM, the image definitions are `TrustedLaunch`, and every VM made from an
  image must be a trusted launch VM. Azure captures a trusted launch VM only into a `TrustedLaunch`
  definition (the first run's publish failed with "contains TrustedLaunch or ConfidentialVM
  security data that cannot be used in image with 'TrustedLaunchSupported' security type"), so the
  two always go together. `TrustedLaunchSupported` builds on a VM without them and lets each VM
  from the image choose, for a platform that cannot run trusted launch VMs.
- **Generalise:** the last step is `waagent -deprovision+user`, which removes the build account and
  the agent's state, after the image's own clean-up.

## What security tooling will see

Building an image means doing, on purpose, several things that also look like an attacker covering
their tracks. In a subscription with Microsoft Defender for Cloud, Defender XDR or Microsoft Sentinel,
a build can raise alerts or incidents. Nothing here turns any of that protection off; instead, scope
a suppression to the build, using what identifies it, and keep the alerts for everything else.

| What the build does | Why | What may flag it |
|---|---|---|
| Opens SSH to the build VM from the build host's public address (a CI runner's, which changes every run) | Packer and Ansible configure the VM over SSH; the NSG allows that one address only | Defender for Cloud: SSH from an unusual address, or a VM with a management port open to the internet |
| Runs package upgrades, installs tools and changes system configuration as root, over sudo | The base, tools and harden steps | Defender for Endpoint (XDR) if the build VM is onboarded: unusual administrative activity |
| Moves `/var`, `/home`, `/tmp` and the log directories onto new volumes and reboots | The separate volumes CIS asks for (above) | XDR or Sentinel: mass file copies and changes to `/etc/fstab` |
| Truncates every log, clears the journal, deletes shell history and the package caches | So the image carries nothing of the build, and every VM starts with clean logs | Defender for Cloud, XDR and Sentinel: log or history clearing, a defence evasion technique (MITRE ATT&CK T1070) |
| Deletes the build account and its sudo rule, and runs `waagent -deprovision+user` | The image must not carry the build's account or credentials; deprovisioning is how Azure generalises a Linux VM | Account deletion, and changes to sudoers |
| Resets the machine ID, SSH host keys and cloud-init state | Every VM made from the image must get its own | Changes to SSH host keys |
| On the smoke test VM, when the image carries Defender for Endpoint (`mde-linux`), writes the EICAR test file and runs a quick scan | The tool's own tests (`ansible-role-mde-linux-checks`) prove real-time protection detects and blocks a file | Nothing leaves a VM that is not onboarded, as the image's is not. If Defender for Servers onboards the smoke VM, Defender XDR and Defender for Cloud raise an EICAR test alert |

**Scoping a suppression.** Everything a run makes is tagged (`azure.yml` tags, plus `RunId` and
`Image`) and named with the `name_prefix` from `azure.yml`; Packer's build VM lives in a resource
group Packer creates and deletes, named `pkr-Resource-Group-<random>`, in the run's region and
subscription, with the same tags. Suppress or exempt on those, narrowly:

- **Defender for Cloud:** an alert suppression rule matching the alert types above and the build's
  resource group names or tags, with an expiry date and the reason in its comment; a workload
  protection exemption only if a recommendation must not apply to build VMs, with its reason.
- **Defender XDR:** a suppression rule for the specific detections, limited to the build VMs (by
  device name or tag), rather than an exclusion of the devices.
- **Sentinel:** an automation rule that closes incidents from those analytics rules when the
  entities are build resources, with the reason as its closing comment, so they are still on record.

Better still, run builds in a subscription or resource group kept for them, and scope every
suppression to that alone.

## Sign-in

Locally, `az login`; Packer uses the Azure CLI's sign-in and Terraform the same. In CI, the
workflow signs in with GitHub OIDC through the organisation variables the tenant bootstrap
published (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`), so no secret is stored.
That service principal is Owner of the subscription and trusts any repository in the organisation,
so only the manually started Azure workflow, when it comes, will ask for an id token, never a pull
request run.

## Cleaning up

`just azure-destroy` deletes everything a run made; run it even when an earlier step fails. Everything a run makes carries the `Application` tag from `azure.yml` and the run's id,
so after a run this lists nothing:

```bash
az resource list --tag Application=packer-images --output table
```

A failed publish can leave an image version in state Failed, which blocks deleting its definition
until it is deleted itself (`az sig image-version delete`). The tenant bootstrap's own resource
group, and Azure's `NetworkWatcherRG`, are not the run's and stay.

## Cost

A run is a build VM for each image (about half an hour on a `Standard_D2s_v5`), one smoke-test VM,
a public IP and gallery storage for a few hours at most: well under a pound per image.
