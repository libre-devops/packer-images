<div align="center">
  <a href="https://libredevops.org">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://libredevops.org/assets/libre-devops-white.png">
      <img alt="Libre DevOps" src="https://libredevops.org/assets/libre-devops-black.png" width="300">
    </picture>
  </a>
</div>

# Packer images

Golden VM images built with Packer and configured with Ansible. Each image is installed from a pinned vendor ISO (`qemu`) or started from a pinned Azure Marketplace image (`azure-arm`), patched, hardened to a CIS benchmark with the matching [ansible-lockdown](https://github.com/ansible-lockdown) role, generalised, and then booted as a new VM, audited, and scored against CIS by OpenSCAP, independently of the role that hardened it. Every CIS control an image does not meet is a decision in one registry, [`exceptions.yml`](./exceptions.yml), with a reason, a risk and a review date, and any audit failure the registry does not cover fails the build.

[![CI](https://github.com/libre-devops/packer-images/actions/workflows/ci.yml/badge.svg)](https://github.com/libre-devops/packer-images/actions/workflows/ci.yml)
[![ubuntu-24.04](https://github.com/libre-devops/packer-images/actions/workflows/ubuntu-24.04.yml/badge.svg)](https://github.com/libre-devops/packer-images/actions/workflows/ubuntu-24.04.yml)
[![rhel-9](https://github.com/libre-devops/packer-images/actions/workflows/rhel-9.yml/badge.svg)](https://github.com/libre-devops/packer-images/actions/workflows/rhel-9.yml)
[![Licence](https://img.shields.io/github/license/libre-devops/packer-images)](./LICENSE)

---

## Images

| Image | Targets | Hardening | CIS score | Pipeline |
|---|---|---|---|---|
| [`ubuntu-24.04`](./images/ubuntu-24.04) | `qemu`, `azure-arm` | CIS Ubuntu Linux 24.04 LTS v1.0.0, Level 1 Server, with [UBUNTU24-CIS](https://github.com/ansible-lockdown/UBUNTU24-CIS) | [![CIS Level 1](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/ubuntu-24.04/qemu/level1.json)](https://github.com/libre-devops/packer-images/tree/results/ubuntu-24.04/qemu) [![CIS Level 2](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/ubuntu-24.04/qemu/level2.json)](https://github.com/libre-devops/packer-images/tree/results/ubuntu-24.04/qemu) | [`ubuntu-24.04.yml`](./.github/workflows/ubuntu-24.04.yml) |
| [`rhel-9`](./images/rhel-9) | `qemu` (AlmaLinux 9), `azure-arm` (RHEL 9) | CIS Red Hat Enterprise Linux 9 v2.0.0, Level 1 Server, with [RHEL9-CIS](https://github.com/ansible-lockdown/RHEL9-CIS) | [![CIS Level 1](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/rhel-9/qemu/level1.json)](https://github.com/libre-devops/packer-images/tree/results/rhel-9/qemu) [![CIS Level 2](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/rhel-9/qemu/level2.json)](https://github.com/libre-devops/packer-images/tree/results/rhel-9/qemu) | [`rhel-9.yml`](./.github/workflows/rhel-9.yml) |
| [`azdo-agent-ubuntu-24.04`](./images/azdo-agent-ubuntu-24.04) | `qemu`, `azure-arm` | As its base, `ubuntu-24.04`: a role image for Azure DevOps scale set agents | [![CIS Level 1](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/azdo-agent-ubuntu-24.04/qemu/level1.json)](https://github.com/libre-devops/packer-images/tree/results/azdo-agent-ubuntu-24.04/qemu) [![CIS Level 2](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/azdo-agent-ubuntu-24.04/qemu/level2.json)](https://github.com/libre-devops/packer-images/tree/results/azdo-agent-ubuntu-24.04/qemu) | [`azdo-agent-ubuntu-24.04.yml`](./.github/workflows/azdo-agent-ubuntu-24.04.yml) |
| [`azdo-agent-rhel-9`](./images/azdo-agent-rhel-9) | `qemu` (AlmaLinux 9), `azure-arm` (RHEL 9) | As its base, `rhel-9`: the same agent, on RHEL 9 | [![CIS Level 1](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/azdo-agent-rhel-9/qemu/level1.json)](https://github.com/libre-devops/packer-images/tree/results/azdo-agent-rhel-9/qemu) [![CIS Level 2](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/azdo-agent-rhel-9/qemu/level2.json)](https://github.com/libre-devops/packer-images/tree/results/azdo-agent-rhel-9/qemu) | [`azdo-agent-rhel-9.yml`](./.github/workflows/azdo-agent-rhel-9.yml) |
| [`gh-runner-ubuntu-24.04`](./images/gh-runner-ubuntu-24.04) | `qemu`, `azure-arm` | As its base, `ubuntu-24.04`: a role image for GitHub Actions self-hosted runners | [![CIS Level 1](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/gh-runner-ubuntu-24.04/qemu/level1.json)](https://github.com/libre-devops/packer-images/tree/results/gh-runner-ubuntu-24.04/qemu) [![CIS Level 2](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/gh-runner-ubuntu-24.04/qemu/level2.json)](https://github.com/libre-devops/packer-images/tree/results/gh-runner-ubuntu-24.04/qemu) | [`gh-runner-ubuntu-24.04.yml`](./.github/workflows/gh-runner-ubuntu-24.04.yml) |
| [`gh-runner-rhel-9`](./images/gh-runner-rhel-9) | `qemu` (AlmaLinux 9), `azure-arm` (RHEL 9) | As its base, `rhel-9`: the same runner, on RHEL 9 | [![CIS Level 1](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/gh-runner-rhel-9/qemu/level1.json)](https://github.com/libre-devops/packer-images/tree/results/gh-runner-rhel-9/qemu) [![CIS Level 2](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/gh-runner-rhel-9/qemu/level2.json)](https://github.com/libre-devops/packer-images/tree/results/gh-runner-rhel-9/qemu) | [`gh-runner-rhel-9.yml`](./.github/workflows/gh-runner-rhel-9.yml) |
| [`gitlab-runner-ubuntu-24.04`](./images/gitlab-runner-ubuntu-24.04) | `qemu`, `azure-arm` | As its base, `ubuntu-24.04`: a role image for GitLab Runner, for the instance executor's job VMs or the shell executor | [![CIS Level 1](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/gitlab-runner-ubuntu-24.04/qemu/level1.json)](https://github.com/libre-devops/packer-images/tree/results/gitlab-runner-ubuntu-24.04/qemu) [![CIS Level 2](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/gitlab-runner-ubuntu-24.04/qemu/level2.json)](https://github.com/libre-devops/packer-images/tree/results/gitlab-runner-ubuntu-24.04/qemu) | [`gitlab-runner-ubuntu-24.04.yml`](./.github/workflows/gitlab-runner-ubuntu-24.04.yml) |
| [`gitlab-runner-rhel-9`](./images/gitlab-runner-rhel-9) | `qemu` (AlmaLinux 9), `azure-arm` (RHEL 9) | As its base, `rhel-9`: the same runner, on RHEL 9 | [![CIS Level 1](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/gitlab-runner-rhel-9/qemu/level1.json)](https://github.com/libre-devops/packer-images/tree/results/gitlab-runner-rhel-9/qemu) [![CIS Level 2](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/gitlab-runner-rhel-9/qemu/level2.json)](https://github.com/libre-devops/packer-images/tree/results/gitlab-runner-rhel-9/qemu) | [`gitlab-runner-rhel-9.yml`](./.github/workflows/gitlab-runner-rhel-9.yml) |
| [`openvox-ubuntu-24.04`](./images/openvox-ubuntu-24.04) | `qemu`, `azure-arm` | As its base, `ubuntu-24.04`: a role image with OpenVox, masterless, applying the Libre DevOps Puppet modules at build and first boot | [![CIS Level 1](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/openvox-ubuntu-24.04/qemu/level1.json)](https://github.com/libre-devops/packer-images/tree/results/openvox-ubuntu-24.04/qemu) [![CIS Level 2](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/openvox-ubuntu-24.04/qemu/level2.json)](https://github.com/libre-devops/packer-images/tree/results/openvox-ubuntu-24.04/qemu) | [`openvox-ubuntu-24.04.yml`](./.github/workflows/openvox-ubuntu-24.04.yml) |
| [`openvox-rhel-9`](./images/openvox-rhel-9) | `qemu` (AlmaLinux 9), `azure-arm` (RHEL 9) | As its base, `rhel-9`: the same, on RHEL 9 | [![CIS Level 1](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/openvox-rhel-9/qemu/level1.json)](https://github.com/libre-devops/packer-images/tree/results/openvox-rhel-9/qemu) [![CIS Level 2](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/libre-devops/packer-images/results/openvox-rhel-9/qemu/level2.json)](https://github.com/libre-devops/packer-images/tree/results/openvox-rhel-9/qemu) | [`openvox-rhel-9.yml`](./.github/workflows/openvox-rhel-9.yml) |

Each CIS score badge is the image's latest run on `main` under QEMU, with OpenSCAP and the pinned SCAP Security Guide (see [`docs/score.md`](./docs/score.md)): Level 1 Server is green at or over its bar, 85% by default, and red under it, and Level 2 Server, scored but not gated, is blue. Each pipeline publishes the scores, the CIS audit gate's verdict and the reports to the [`results`](https://github.com/libre-devops/packer-images/tree/results) branch, which the badges read, and each badge opens its image's page there.

The `rhel-9` image's QEMU target installs AlmaLinux 9, which is built from the same sources as RHEL 9 and which RHEL9-CIS supports, because the RHEL ISO needs a Red Hat login and a subscription to patch. The work to build it from RHEL itself is in [`docs/rhel.md`](./docs/rhel.md). Its `azure-arm` target starts from Red Hat's own RHEL 9 image (`RedHat:RHEL:9-lvm-gen2`, pay as you go), so in Azure it is RHEL, patched from Red Hat's update infrastructure.

The golden images are the Linux bases; the role images built on them are Azure DevOps agents (`azdo-agent-*`), GitHub Actions runners (`gh-runner-*`), GitLab runners (`gitlab-runner-*`) and OpenVox nodes (`openvox-*`, see [OpenVox images](#openvox-images)). The CI images carry the same tools as the Libre DevOps container images' toolbox: Azure CLI, ldo-cli, Ansible with Molecule, Terraform through tenv, PowerShell 7 with LibreDevOpsHelpers, Python and uv, and podman-compose (see [Role images and tools](#role-images-and-tools)). What comes next is in the [Roadmap](#roadmap).

## How a build works

Every golden image goes through the same steps. Packer only starts the VM and runs the playbooks; Ansible does all the configuration. Every step that reaches the network retries, so a mirror or DNS failing for a moment does not fail a pipeline: Ansible's package and download tasks retry 5 times, apt retries each download, and if a build still fails, `just build` runs it again from the start (`BUILD_ATTEMPTS`, default 2; set it to 1 to stop at the first failure). A role image skips the install and the harden step: see [Role images and tools](#role-images-and-tools).

| Step | Where | What it does |
|---|---|---|
| Install | the image's `qemu.pkr.hcl`, with `autoinstall/` (Ubuntu) or `kickstart/` (Red Hat family); `azure.pkr.hcl` for `azure-arm` | Under QEMU, boots the pinned ISO with UEFI and installs unattended, with an LVM volume for each path CIS asks to be its own partition. Creates a build account with an SSH key made for this build only and a random password used only for `sudo`. On `azure-arm`, starts a build VM from the pinned Marketplace image instead, and the base step carves those volumes at the end of a bigger OS disk (see [Azure](#azure)). |
| Base | [`ansible/base.yml`](./ansible/base.yml) | Waits for first boot, applies every update, adds cloud-init where the installer did not and the target's guest agent, and reboots into the upgraded system. |
| Tools | [`ansible/tools.yml`](./ansible/tools.yml) | Installs the tools the image's `image.yml` lists, from the catalogue in [`tools/tools.yml`](./tools/tools.yml), such as podman. Before the harden step, so the lockdown role hardens them with the rest of the system. |
| Harden | [`ansible/harden.yml`](./ansible/harden.yml) | Runs the pinned lockdown role with the image's hardening profile and the profile's tag, such as `level1-server`. Then blocks every filesystem kernel module the image does not use or keep, and sets the firewall services the image allows, where the profile lists them: two controls the lockdown roles only report on. |
| Generalise | [`ansible/generalise.yml`](./ansible/generalise.yml) | Removes the installer's logs and copies of its answers, and its cloud-init and network configuration. Cleans the package cache, sets AIDE to make a new database on each VM's first boot, and installs the finalise script. |
| Finalise | Packer's shutdown command | Deletes the build account, resets cloud-init, the machine ID, the SSH host keys and the random seed, empties the logs, trims free space and powers off. Packer then compresses the disk and writes its SHA-256. |
| Test | [`scripts/test.sh`](./scripts/test.sh), [`ansible/verify.yml`](./ansible/verify.yml) | Boots the image on a throwaway overlay disk with a cloud-init seed, as a platform would start a VM. Checks the first boot succeeded with no failed units, AIDE made the VM's own database, and nothing of the build is left, not even a sudo rule. Runs the pinned audit content through the lockdown role's audit-only mode, and scores the VM against CIS Level 1 and Level 2 Server with OpenSCAP and the pinned SCAP Security Guide (see [`docs/score.md`](./docs/score.md)), both before anything else writes to the VM. Then runs every tool's check as an unprivileged user, which must show the pinned version, and any test role a tool names. The audit, the score and the tools' tests are each reported through `ansible-role-test-results-report`, and the test fails if the Level 1 score is below 85% or a tool's test fails. |
| Gate | `scripts/images.py gate` | Checks the audit report against the exception registry (see [Exceptions](#exceptions)) and writes `audit/summary.md`. It runs whichever report failed, so its summary is always written. |

```text
pinned ISO ─► install ─► base ─► tools ─► harden ─► generalise ─► finalise ─► qcow2 + SHA-256
   ─► boot as a new VM ─► check generalised ─► audit ─► score ─► tools' checks and tests ─► gate
```

The output lands in `output/<image>/<target>/`:

| File | What it is |
|---|---|
| `<image>.qcow2` | The image, compressed. |
| `image.sha256` | The SHA-256 of the image and of `efivars.fd`. |
| `efivars.fd` | The UEFI variables from the build. You do not need them: the image boots with fresh UEFI variables, which is how the test boots it. |
| `image.json` | Exactly what it was built from: the ISO, the role tag and commit, the audit commit, the profile, every setting with its reason, the exceptions that applied, and this repository's commit. |
| `hardening.yml` | The hardening variables the role ran with. |
| `packer-manifest.json` | Packer's build manifest. |
| `audit/` | The goss report, the gate's summary and the test VM's console log, and in `report/` the audit as a report: an HTML page, Markdown, JSON and JUnit, with each exception as a waiver. |
| `score/` | OpenSCAP's results and its own HTML report for each CIS level, and in `report/` the score as a report. |
| `tests/` | The report of the tools' own tests, for an image whose tools have them. |

## Role images and tools

A role image is a golden image with tools added for one job, such as an Azure DevOps agent. Its `image.yml` names a golden image as its `base` and lists its `tools`, and it has no ISO and no hardening of its own. The build starts from the base's finished qcow2 and boots it with a cloud-init seed that makes the build account, as a platform gives a new VM its first user. Then it runs the base, tools and generalise steps. It does not harden a second time: the test audits the result with the base's audit content and gate, and the base's exceptions apply, so a tool that weakens the hardening fails the build. A role image can add exceptions of its own.

```text
base image's qcow2 ─► boot with a seed ─► base ─► tools ─► generalise ─► finalise ─► qcow2 + SHA-256
   ─► boot as a new VM ─► check generalised ─► audit ─► score ─► tools' checks and tests ─► gate
```

Every tool is defined once in [`tools/tools.yml`](./tools/tools.yml), with a method:

| Method | How it installs | How it is pinned |
|---|---|---|
| `package` | From the base image's own signed repositories. | Not by version: the base step upgrades every package at every build, so the OS vendor patches it. |
| `archive` | A release archive: either only the binaries it names go to `/usr/local/bin`, or the whole archive goes to a folder under `/opt`, with commands linked into `/usr/local/bin` (PowerShell, which runs from its own folder). | Version, and the archive's SHA-256, checked when pinned against the vendor's checksums, their signature where the vendor signs them, and GitHub's digest. |
| `binary` | A single release binary, as a command in `/usr/local/bin` (GitLab Runner). | Version, and the binary's SHA-256, checked the same way: GitLab Runner's against GitLab's checksums, signed by the key whose fingerprint the catalogue pins. |
| `python` | Its own virtual environment under `/opt`, on the base image's Python, by uv, with no pip in it. `with` adds packages to the same environment, as Molecule shares Ansible's. | Version (and each `with` package's), and hash-locked requirements in `tools/locks/`: every package and hash, wheels only. |
| `tenv` | Through tenv, which checks HashiCorp's signature with the key this repository pins. | Version. |
| `psmodule` | A PowerShell module for every user, from its PowerShell Gallery package, installed by PSResourceGet from a repository of that one checked file, so a module that needs others fails until they are in the catalogue too. | Version, and the package's SHA-256, pinned once it matches the hash the Gallery lists for it. |
| `role` | An Ansible role, such as a Libre DevOps one, run during the tools step with the entry's `vars`. Its `tests` name a test role the test runs against the VM afterwards; their results go into one report next to the audit's, and a failed test fails the build. | The role's release tag and the commit it must point at, as for the lockdown roles; `just deps` refuses a tag that has moved, and `just pin-tools` updates the commit after a bump. |
| `directory` | A directory a group shares, such as the tool cache: owned by root and the group, setgid, with default ACLs, so only members write and everyone reads. | Not versioned. |

The Azure DevOps and GitHub images share a tool cache at `/opt/hostedtoolcache`, the path Microsoft's hosted runners use, so `setup-python` and its kind on GitHub and `UsePythonVersion` on Azure DevOps find and keep toolchains there (`RUNNER_TOOL_CACHE` and `AGENT_TOOLSDIRECTORY`). Unlike Microsoft's, it is not world-writable: only the `toolcache` group can write to it, and the group lists the accounts that run jobs by name, `AzDevOps` (which Azure DevOps creates) and `runner` (which the runner images' deployment creates), so each is a member as soon as it exists. The test checks that any other user cannot write to it.

Adding a tool is an entry in the catalogue, `just pin-tools <tool>`, and its name in an image's `tools`. Renovate bumps the versions, and the Pins workflow pins the new hashes on its branch. Everything installs as root and readable by every user, because the hardened umask is 027, and the test runs each tool's `check` as an unprivileged user and wants the pinned version in its output. [`CONTRIBUTING.md`](./CONTRIBUTING.md) walks through adding a tool with each method.

What the role images' test proves is that each tool runs, as a user, at its pinned version: the GitHub Actions runner starts from a copy in a user's home as a deployment runs it, GitLab Runner and every other tool print their versions, podman runs a rootless container, git reaches GitHub over SSH, and only the `toolcache` group can write to the tool cache. It does not yet register a runner or an agent with GitHub, GitLab or Azure DevOps and run a job on it: that is on the [Roadmap](#roadmap).

## OpenVox images

The `openvox-*` images chain Ansible, Packer and Puppet. The build runs [`libre_devops.openvox`](https://github.com/libre-devops/ansible-role-openvox) as a role tool: it installs the OpenVox agent from Vox Pupuli's signed repository, the Libre DevOps Puppet modules from the Forge, each pinned by its SHA-256 ([`packages_microsoft_com`](https://github.com/libre-devops/puppet-packages-microsoft-com), [`mde_linux`](https://github.com/libre-devops/puppet-mde-linux) and [`azure_arc`](https://github.com/libre-devops/puppet-azure-arc)), and Hiera data that lists the classes to apply. It applies them once with no secrets, so Defender for Endpoint is installed and configured but not onboarded, and on the `qemu` target the Azure Arc agent is installed and locked down but not connected (Microsoft does not support Azure Arc on Azure VMs). Then it removes what the apply leaves behind that identifies the build VM.

Every VM made from the image applies them again on its first boot, after cloud-init, with the deployment data cloud-init writes:

```yaml
#cloud-config
write_files:
  - path: /etc/puppetlabs/code/environments/production/data/local.yaml
    owner: root:root
    permissions: "0600"
    content: |
      mde_linux::onboard: true
      mde_linux::onboarding_content: |
        { ...the onboarding package from the Defender portal... }
```

The image has no secrets, so one image serves every tenant. cloud-init keeps its user data on the VM (root only) and Azure keeps custom data too, so the values above are a first step: next, `local.yaml` will hold only a reference to a secret in Azure Key Vault, which the VM fetches with its managed identity when Puppet applies (see the [Roadmap](#roadmap)). The image records its name and target as the facts `image_name` and `image_target`, so its Hiera data can differ per target. The test checks the first-boot apply ran and succeeded, and runs Defender for Endpoint's checks role against the VM, the same tests as for Defender installed by Ansible.

## Hardening

Each image's `hardening/` folder is the whole record of how it applies its lockdown role:

- `common.yml` holds the CIS profile, as the role tag that selects it, every setting that differs from the role's defaults, and which filesystem kernel modules stay loadable. Each setting has a reason.
- `<target>.yml`, one per Packer source type, adds or overrides settings for that target only. Cloud images cannot have the separate partitions an ISO install gives, for example.

`just validate` refuses a setting with no reason, a duplicate, or a variable the pinned role does not have, so a variable renamed in a new role release cannot silently stop applying. It also refuses a setting that switches a CIS control off without naming its exception, and one that switches off a whole section. The audit checks the controls the role was asked to apply, because the role writes the audit's variables from its own, so a control switched off silently would also vanish from the audit.

### Hardening skipped so the images work

The images do not apply a CIS control where it stops something they exist to do. Running containers is one: build agents and most workloads depend on it. Such a control is switched off in the hardening profile, or left out of the harden step's own blocking, and recorded as an exception that says what it would break and how that was proven, so it is never applied and then quietly worked around. The audit then skips a switched-off control, and the image's README lists it as switched off. So far:

| Control | Images | What applying it breaks | Exception |
|---|---|---|---|
| Unused filesystem kernel modules blocked (1.1.1.10 on Ubuntu, 1.1.1.9 on RHEL) | both | The `overlay` module stays loadable: podman's storage driver needs it for every container. | [EX-002](./exceptions.yml) |
| Every AppArmor profile in enforce or complain mode (1.3.1.3) | `ubuntu-24.04` | The role moves every profile into complain mode, in which podman and crun cannot run any container, and logs no denial. AppArmor stays as Ubuntu ships it. | [EX-018](./exceptions.yml) |

Each image's README, such as [`images/rhel-9`](./images/rhel-9), lists its pins, its changes to the role's defaults and its exceptions. `just docs` writes it from the files above and the registry, and `just validate` fails if it is out of date.

## Exceptions

[`exceptions.yml`](./exceptions.yml) is the one registry of CIS controls the images do not meet. Each entry is a decision: what the exception is, whether it is a deliberate `deviation`, a `manual` control the audit cannot check, or a `false-positive` where the pinned audit check is wrong for the image, its risk, the reason, what mitigates it, which controls it covers on which images, who decided, when, and when it must be reviewed. An entry covers one subject across images, because the same decision usually applies to each, under each benchmark's own control numbers.

The registry is checked twice:

| When | Check | Fails on |
|---|---|---|
| `just validate`, on every change | Each entry on its own | A missing field, an unknown kind, risk or status, a review date more than a year after the decision or already past, or a duplicate id. |
| | Each entry against the images | An image or target that does not exist, a control the pinned lockdown role does not have (so a renumbered benchmark is caught on the role bump), or a control two entries both cover. |
| | Each image's hardening files against the registry | A setting that switches a control off without naming an entry that covers it, or kept filesystem modules that differ from their entry's `findings`. |
| The gate, after every test | The audit report against the entries for that image | A failed check no entry covers, an entry whose control now passes (so a fixed audit retires its false positives), an entry past its review date, and, for an entry with `findings`, anything the audit found beyond what it accepts. It notes, without failing, controls the audit has no check for and `manual` entries whose check the audit does not title Manual. |

`just validate` warns 30 days before a review is due. `just exceptions` lists the registry, soonest review first, and `EXCEPTIONS_TODAY=<date> just exceptions` shows what will be due by a date. To review an entry, decide again, then set `decided_on` to the day and a new `review_by`. To end one, set `status: retired` with `retired_on` and `retired_reason` rather than delete it, so the decision stays on record.

The audit content is pinned to the last commit before the role release, not the head of its branch. The lockdown team updates the audit first and releases the role afterwards, so the head of the branch often expects variables the released role does not pass yet, and goss then fails before it runs a check. `just pin-audit <image>` sets the matching commit, and `just deps` refuses a newer one.

## Azure

The `azure-arm` target builds each image into an Azure Compute Gallery, from a pinned Marketplace image: Canonical's Ubuntu 24.04 server image, and Red Hat's RHEL 9 LVM image. A run is four `just` recipes, each a stage of [`ansible/azure-run.yml`](./ansible/azure-run.yml), and [`docs/azure.md`](./docs/azure.md) has the detail:

| Stage | Recipe | What it does |
|---|---|---|
| Gallery | `just azure-gallery` | A resource group for the run, the gallery and an image definition for each image, with Terraform and the Libre DevOps modules. |
| Build | `just build <image> azure-arm` | The same four playbooks as under QEMU on a build VM, with the CIS volumes carved at the end of a bigger OS disk, published as a version in the image's definition. Packer deletes the build VM's resource group itself. |
| Smoke test | `just azure-smoke <image>` | A VM from the new version, behind an NSG that lets in SSH from the runner's address only. The same test as under QEMU, the Azure host's clock and cloud-init's provisioning included, then the VM is destroyed, pass or fail. |
| Destroy | `just azure-destroy` | Deletes the image versions and everything the run made. Nothing outlives a run, which costs well under a pound an image. |

Everything a run makes carries the `Application: packer-images` tag and the run's id, so `az resource list --tag Application=packer-images` lists nothing once it is destroyed. Runs cost money, so they start only by hand, from a workstation signed in with `az login`, and no image is kept in a gallery between runs yet. [`docs/azure.md`](./docs/azure.md) also lists what Defender for Cloud, Defender XDR and Sentinel will see during a build, and why.

## Using an image

A VM built from an image is a first boot for cloud-init, so give it a NoCloud seed (or your platform's datasource) with at least one user and an SSH key. [`scripts/test.sh`](./scripts/test.sh) is a worked example. Some things work differently from a stock install:

| What | Why |
|---|---|
| `sudo` asks for a password, so give your user one (`passwd`, with `lock_passwd: false`) in the seed. | CIS requires a password for privilege escalation. A `NOPASSWD` rule in your seed still works, but takes the VM out of line with that control. |
| On `ubuntu-24.04`, outbound traffic is denied except DNS, HTTP, HTTPS and NTP, and inbound except SSH. On `rhel-9`, firewalld's default zone allows SSH and DHCPv6 replies only. | The CIS firewall controls, with each role's defaults. Open more with `ufw` or `firewall-cmd` at deployment. |
| `/tmp`, `/var/tmp`, `/var/log` and `/var/log/audit` are `noexec`, and each of those plus `/home` and `/var` is its own LVM volume. | CIS 1.1.2. The volume group has free space: grow a volume with `lvextend --resizefs`. |
| Only the filesystem modules the image needs can load: see each image's README. Containers need `overlay`, for example. | CIS asks for unused filesystem modules to be blocked. To allow one, remove its lines from `/etc/modprobe.d/image-unused-filesystems.conf`, or build an image on this one that keeps it, with its own exception. |
| AIDE makes its database on the VM's first boot, after cloud-init, at idle priority. It takes a few minutes, and starts again at the next boot if you restart before it is done. | The image's database describes the build VM, so AIDE would report every change deployment made. |
| There is no swap. | Add it at deployment if the workload needs it. |

To try an image on your own machine, use [vagrant-boxes](https://github.com/libre-devops/vagrant-boxes): it builds the golden images from a commit of this repository, adds only what Vagrant needs, and packs them for Hyper-V and libvirt.

## Adopting these images

They are built to be taken up by others: fork the repository, change a few settings, and build
hardened images for your own subscription and conventions. [`docs/adopting.md`](./docs/adopting.md)
lists every setting and where it lives (`azure.yml` for the Azure target), the hardening decisions to
review before you trust the images, what Defender for Cloud, Defender XDR and Sentinel will see
during a build and how to scope it, and how to run in your own Azure subscription.

## Quick start

You need [uv](https://docs.astral.sh/uv/), [just](https://github.com/casey/just), git, gpg, QEMU with KVM, the `ovmf` UEFI firmware and `xorriso`. On Ubuntu or Debian:

```bash
sudo apt-get install qemu-system-x86 qemu-utils ovmf xorriso
sudo usermod -aG kvm "$USER"   # then log in again
```

Build and test an image:

```bash
just all ubuntu-24.04
```

With KVM, a build takes 8 to 15 minutes and the test a few more on a 32 core machine. The first build also downloads the ISO (about 3 GB) into `.cache/packer`.

## Recipes

| Recipe | What it does |
|---|---|
| `just images` | Lists the images. |
| `just targets <image>` | Lists an image's targets, which are its Packer source types. |
| `just tools` | Installs the pinned Packer and gitleaks into `.tools`, checking each download: Packer against HashiCorp's signed checksums, gitleaks against its release's checksums and GitHub's recorded SHA-256. |
| `just deps` | Installs the locked Python tools and the pinned collections, and fetches every image's lockdown role (refusing a tag that has moved), its audit content, and the goss binary the role names, checked against the role's own SHA-256, which the test copies into the VM. |
| `just lint` | yamllint, ansible-lint on the production profile, shellcheck, `packer fmt -check` and zizmor. |
| `just unit` | Unit tests the build tooling, `scripts/images.py`: no network and no VM. |
| `just validate` | Checks every image definition, hardening profile and exception, then runs `packer validate` for each image and target. |
| `just build <image> [target]` | Builds into `output/<image>/<target>`. The target defaults to `qemu`. |
| `just test <image> [target]` | Boots the built image as a new VM, checks it, audits it, scores it against CIS, runs the tools' checks and tests, and runs the gate. With `KEEP=1` it leaves the VM running and prints how to connect. |
| `just all <image> [target]` | Build, then test. |
| `just gate <image> [target]` | Re-runs the gate on the last audit report, for example after editing `exceptions.yml`. |
| `just report <image> [target]` | Prints the last test's results: the audit gate's summary, the CIS score and the report of the tools' own tests, with the paths of the HTML pages for the CIS audit, the score and the tools' tests, all from `ansible-role-test-results-report`. In GitHub Actions it adds the gate's summary to the job's summary, where each report puts its own, and the workflow keeps every report's files, the HTML pages included, as an artifact. |
| `just publish <image> [target]` | Publishes the last test's results to the `results` branch: the image's page with its CIS scores, the audit gate's verdict and the tools' tests, the reports' Markdown, a badge for each score, and the branch's index of every image. Each image's pipeline runs it on `main`; it needs `GH_TOKEN` and `GITHUB_REPOSITORY`, and `DRY_RUN=1` writes what it would commit to `output/<image>/<target>/published/` instead. |
| `just pin-azure [image...]` | Pins each golden image's Azure Marketplace base to its newest version. Needs `az login`. |
| `just azure-gallery`, `just azure-smoke <image>`, `just azure-destroy` | The Azure run's stages (see [Azure](#azure)). Need `az login`, and cost money. |
| `just exceptions` | Lists the exception registry, soonest review first. |
| `just docs` | Writes each image's README from its `image.yml`, `hardening/` and the exception registry. |
| `just pin-tools [tool...]` | Pins the tools in `tools/tools.yml`: each archive's SHA-256, checked against the vendor's checksums, and each Python tool's hash-locked requirements. Run it after Renovate bumps a tool. |
| `just pin-audit [image...]` | Pins each image's audit content to the commit that matches its role release. |
| `just repin` | Brings every pin up to date with its version: tool SHA-256s and Python locks, audit content and READMEs. What a Renovate pull request needs; the Pins workflow runs it there. |
| `just secrets` | Scans the full git history with the pinned gitleaks. |
| `just clean [image]` | Deletes build output. |

CI runs these same recipes: [`ci.yml`](./.github/workflows/ci.yml) lints and validates every change, and each image's own workflow calls [`image.yml`](./.github/workflows/image.yml) to build, test and gate it on a GitHub-hosted runner with KVM. An image's workflow runs when anything it is built from changes, every Sunday for security updates, and by hand.

## Layout

```text
images/<image>/
  image.yml            pinned ISO, Marketplace base image (azure-arm), lockdown role and audit content
  plugins.pkr.hcl      Packer and plugin versions
  variables.pkr.hcl    inputs, all rendered by scripts/images.py
  locals.pkr.hcl       shared Ansible settings and the per-build password
  qemu.pkr.hcl         the QEMU source; one file per target (azure.pkr.hcl for Azure)
  build.pkr.hcl        the steps, the same for every target
  autoinstall/         Ubuntu installer answers for the ISO targets
  kickstart/           Red Hat family installer answers for the ISO targets
  hardening/           common.yml and one file per target
  README.md            written by `just docs`
exceptions.yml         the CIS exception registry
tools/                 tools.yml, the tool catalogue, and locks/, the Python tools' hash-locked requirements
docs/                  adopting.md (taking the images up elsewhere), azure.md (the Azure target), rhel.md (building
                       rhel-9 from RHEL), score.md (the CIS audit and score reports), and diagrams/, the CI/CD
                       diagram for draw.io
azure.yml              settings for the Azure target: region, names, publisher, sharing, VM and disk sizes, tags
terraform/azure/       the Azure run's gallery and smoke test stacks, on the Libre DevOps modules
ansible/               base, tools, harden, generalise and verify playbooks; tools/ holds a task file per tool method;
                       azure-run.yml and azure-run/ are the Azure run's stages, on the control node (inventory/)
scripts/               images.py (pins, rendering, validation, gate, reports), build, test, report, publish and validate scripts
tests/                 unit tests of images.py, run by `just unit`
keys/                  HashiCorp's release signing key, which `just tools` checks Packer with
versions.yml           pinned tools, the report role and the SCAP Security Guide
requirements.yml       pinned Ansible collections
```

## CI/CD

Everything runs on GitHub Actions, and every step is the `just` recipe a local run uses. [CI](./.github/workflows/ci.yml) scans every commit for secrets, lints, unit tests the build tooling, and validates every image definition, hardening profile, exception and Packer template, on each pull request and push to `main`. Each image has its own pipeline (see [Images](#images)), which runs on a change to anything the image is built from, every Sunday for security updates, and by hand: it builds the image, with its golden base first for a role image, boots it as a new VM, checks it, audits it, scores it against CIS with OpenSCAP and runs the gate. On `main`, a job of its own then publishes the results to the `results` branch, which the CIS score badges read; the build job's token can only read. Renovate's pull requests get their pins from the Pins workflow first (see [Pins and updates](#pins-and-updates)). A pull request is squash-merged once every check passes, and the images build again on `main`. The Azure run is started by hand from a workstation for now, and no image is published yet.

```mermaid
flowchart TB
  renovate["Renovate, Saturdays: releases at least 7 days old"] -- "opens a pull request" --> pins["Pins: just repin on its branch, one commit GitHub signs"]
  pins -- "starts the checks" --> pr["Pull request to main"]
  branch["Your change, on a branch"] --> pr
  weekly["Sundays and by hand: every image, for security updates"]
  subgraph ci["CI, pull requests and main"]
    direction LR
    secrets["Secret scan: gitleaks, every commit"]
    lint["Lint: yamllint, ansible-lint, shellcheck, packer fmt, zizmor"] --> validate["Validate: images, profiles, exceptions, READMEs, Packer templates"]
  end
  subgraph image["A pipeline per image"]
    direction LR
    golden["Golden image: pinned ISO, patched, hardened with ansible-lockdown"] --> role["Role image, if any: the golden disk and pinned tools"]
    role --> boot["Boot as a new VM: first boot, nothing left of the build, tools as a user"]
    boot --> audit["CIS audit: the lockdown role's pinned audit content"] --> score["CIS score: OpenSCAP and SSG, Level 1 at least 85%"] --> gate{"Every failure in exceptions.yml?"}
  end
  pr --> ci
  pr -- "a change to what it is built from" --> image
  weekly --> image
  ci --> checks{"Every check passes?"}
  image --> checks
  image --> report["Build record and the audit, score and test reports, kept 90 days"]
  image -- "on main" --> results["Scores, gate verdict and reports on the results branch, read by the README badges"]
  checks -- "no" --> fix["Fix it on the branch and push: the checks run again"]
  checks -- "yes" --> merge["Squash merge to main: the images build again"]
  merge -.-> publish["Planned: publish to Azure Compute Gallery, then AWS"]
```

The same flow, with icons, is in [`docs/diagrams/cicd.drawio`](./docs/diagrams/cicd.drawio), which [draw.io](https://www.drawio.com) opens and edits.

## Pins and updates

Every third-party input is pinned, and [`SECURITY.md`](./SECURITY.md) lists how each one is checked. Renovate opens a pull request for new lockdown role releases (one per image, so that image's pipeline builds, tests and audits the change before it merges), the role images' tools, Packer and its plugins, the SCAP Security Guide the score uses, the Ansible collections, the Python tools and GitHub Actions digests. Renovate bumps versions only. On its branches, the [Pins](./.github/workflows/pins.yml) workflow runs `just repin`, which pins what goes with each new version (an archive's SHA-256, a Python tool's locked requirements, a role's audit content), commits it as one commit GitHub signs, and starts the checks on it, so nobody edits a pin by hand. Pull requests are squash-merged, the only merge the repository allows, so every commit on `main` is signed: the maintainers' own, and GitHub's for each squash. Installer ISOs are bumped by hand: see [`CONTRIBUTING.md`](./CONTRIBUTING.md).

## Roadmap

Done so far: the Linux golden images and the CI images on them, built and tested under QEMU in CI every week; and the golden images in Azure end to end, from a subscription with only the tenant bootstrap in it to a gallery, a build, a smoke-tested VM and nothing left, with a Libre DevOps Ansible role as a tool and its test role in the test (Microsoft Defender for Endpoint and its checks, tried on `rhel-9`). [`CHANGELOG.md`](./CHANGELOG.md) has the detail. Next:

| Next | Why |
|---|---|
| Run the role images' `azure-arm` target, and the CIS score in Azure | The role images' target validates and builds on the golden images' versions in the gallery, but only the golden images have been through an Azure run, and that was before the score joined the test. |
| Run a real job on each CI image | A GitHub Actions job on a just-in-time runner, a GitLab job, and an Azure DevOps scale set pool, so the test proves the images do the job they are for, not only that their tools start. |
| The Azure run as a workflow | Started by hand, signed in with GitHub OIDC through the tenant bootstrap's variables, instead of from a workstation. |
| Publish image versions | Keep each version in the gallery, with its CIS score beside it in its release notes, and fail a build whose score drops against the last release. |
| Secrets from a store, OpenVox tasks, and a Puppet server | The OpenVox images fetch their secrets from Azure Key Vault at apply time with the VM's managed identity (a Libre DevOps fork of `tragiccode-azure_key_vault`), the Puppet modules gain OpenBolt tasks such as Defender's health check, and the images are tested joining an OpenVox Server, Vox Pupuli's container, as agents. |
| Easier tools | One shared toolbox entry the CI images name once, instead of the same list in six files, and a method for a vendor's own apt or dnf repository with a pinned signing key. |
| Level 2 golden images | Such as `ubuntu-24.04-level2`, under QEMU first, with their audit daemon's cost to a build agent measured. |
| More targets and images | The AWS AMI target, Windows Server 2025 and Windows 11 with their ansible-lockdown roles, Azure Virtual Desktop hosts, and `rhel-9` built from RHEL itself under QEMU ([`docs/rhel.md`](./docs/rhel.md)). |

## Contributing

See [`CONTRIBUTING.md`](./CONTRIBUTING.md). Report security problems as [`SECURITY.md`](./SECURITY.md) describes.

## Licence

[MIT](./LICENSE).
