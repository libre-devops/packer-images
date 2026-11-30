# Adopting these images

These images are built to be taken up by someone else: fork the repository, change a few settings,
and build hardened images for your own subscription, network and conventions. Everything you would
change lives in one place per concern, never in the templates, playbooks or scripts. This page lists
those places, and what to review before you trust an image in your environment.

## 1. Fork and build locally

Fork the repository, then build and test an image under QEMU as the README's "Quick start" shows
(`just all ubuntu-24.04`). That needs nothing but a Linux machine with KVM, proves your copy works,
and gives you the audit report for each image before anything touches a cloud.

## 2. Settings to change

| What | Where | Default |
|---|---|---|
| Azure region, and its short code in names | `azure.yml`: `location`, `location_short` | `uksouth`, `uks` |
| Prefix on every name an Azure run makes | `azure.yml`: `name_prefix` | `ldo` |
| Publisher in each image definition's identifier | `azure.yml`: `publisher` | `libre-devops` |
| Trusted launch | `azure.yml`: `security_type` | `TrustedLaunch`: every VM from the image uses Secure Boot and a vTPM; `TrustedLaunchSupported` lets each VM choose |
| How the gallery is shared | `azure.yml`: `gallery_sharing` (see [`azure.md`](./azure.md), "Sharing the gallery") | `Private`: this tenant only |
| Build and smoke test VM sizes | `azure.yml`: `build_vm_size`, `smoke_vm_size` | `Standard_D2s_v5` |
| Size of the OS disk, which holds the CIS volumes at its end | `azure.yml`: `os_disk_size_gb` | `64` |
| Tags on everything a run makes | `azure.yml`: `tags` | `Application: packer-images` |
| Time servers (besides the Azure host's clock) | `ansible/base.yml`: `base_time_servers` | the lockdown roles' public pool |
| Sizes of the CIS volumes | `ansible/base.yml`: `base_cis_volumes` | the installers' layouts: `/var` 6 GiB, `/var/log` 3 GiB, the rest 2 GiB |
| Size of the root filesystem, which holds `/opt`, on the `azure-arm` target (the Marketplace images' are 2 to 2.5 GiB) | `ansible/base.yml`: `base_root_size` | the installer's root volume, 12 GiB |
| Which tools each image carries | each image's `image.yml` `tools`, from the catalogue in `tools/tools.yml` | see each image's README |
| The CIS score's bar: the share of CIS Level 1 Server rules an image must pass ([`score.md`](./score.md)) | `ansible/verify/vars.yml`: `verify_score_min_percent`, or an image's `image.yml` `score: {min_percent: ...}` | `85` |
| The SCAP Security Guide product and CIS profiles for each distribution the test VMs run | `versions.yml`: `score.products` | AlmaLinux 9, RHEL 9 and Ubuntu 24.04 |
| The branch each pipeline publishes its results to on `main`, and the README's CIS score badges, which name the repository | `RESULTS_BRANCH` in the image workflow's publish step; the badge addresses in `README.md` | `results`, in this repository |

In CI, any `azure.yml` setting except `tags` can be overridden for a run with an environment
variable, `AZURE_IMAGES_<SETTING>` in capitals, such as `AZURE_IMAGES_LOCATION=westeurope`.

Check your subscription has core quota for the VM sizes you choose in your region: Azure refuses a
build VM over quota at once (`QuotaExceeded`). Request more under Quotas, Compute, in the portal, or
with `az quota update` once the `Microsoft.Quota` provider is registered
(`az provider register --namespace Microsoft.Quota`).

## 3. Review the hardening and its exceptions

Every image is hardened with the ansible-lockdown role for its OS, and every CIS control an image
does not meet is a recorded decision in [`exceptions.yml`](../exceptions.yml): what it is, why, the
risk, the mitigation, who decided and when it is next reviewed. Those decisions were made for Libre
DevOps's use (build agents and runners that run containers). Read them, and each image's README,
before you rely on the images:

- **Decisions you may want to make differently:** the README's "Hardening skipped so the images
  work" table lists the controls switched off so containers run. If you do not run containers, you
  may want them on: set the variable in the image's `hardening/` profile back and retire the entry.
- **Deviations from the role's defaults:** every one is in `images/<image>/hardening/*.yml` with its
  reason, such as the outbound ports the Ubuntu firewall allows.
- **Your own decisions:** add entries to `exceptions.yml` in the same form, with your name and a
  review date. `just validate` and the audit gate enforce them the same way.

## 4. What security tooling will see

Building an image looks, in places, like an attacker covering their tracks: logs and history are
cleared, the build account is deleted, the VM is deprovisioned. In a subscription with Microsoft
Defender for Cloud, Defender XDR or Sentinel, expect alerts or incidents from a build.
[`azure.md`](./azure.md), "What security tooling will see", lists each step, why it happens, and how
to scope a suppression to the build's resources rather than turn protection off. Agree that with
whoever runs your security tooling before your first cloud build.

## 5. Run in your own Azure subscription

[`azure.md`](./azure.md) describes the Azure flow: a gallery, the build, a smoke test of a VM from
the new image, and everything destroyed at the end. Locally it signs in with `az login`. In CI it
signs in with GitHub OIDC: create an Entra application with a federated credential that trusts your
repository (the [terraform-azure-tenant-bootstrap](https://github.com/libre-devops/terraform-azure-tenant-bootstrap)
repository does this for a GitHub organisation), give it rights over the subscription or resource
group the builds use, and set `AZURE_CLIENT_ID`, `AZURE_TENANT_ID` and `AZURE_SUBSCRIPTION_ID` as
repository or organisation variables. Keep builds in a subscription or resource group of their own if
you can; it makes both permissions and security tooling simpler to scope.

## 6. Keep it current

Renovate bumps every pinned version (lockdown roles, Packer and its plugins, the tools, the
collections, the actions), and the Pins workflow pins what goes with each bump on its branch. The
installer ISOs and the Marketplace base images are bumped by hand: see
[`CONTRIBUTING.md`](../CONTRIBUTING.md) for the ISOs, and run `just pin-azure` for the Marketplace
images, then review the change like any other.
