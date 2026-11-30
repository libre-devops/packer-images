<!-- Written by `just docs` from image.yml, ../../tools/tools.yml and ../../exceptions.yml. Edit those, not this file. -->

# openvox-ubuntu-24.04

OpenVox, masterless, with Defender for Endpoint and Azure Arc from the Libre DevOps Puppet modules, on the hardened ubuntu-24.04 image.

The image carries the OpenVox agent, the Libre DevOps Puppet modules from the Forge, each pinned by its SHA-256, and Hiera data that says which classes to apply. The build applies them once with no secrets: Defender for Endpoint installed and configured but not onboarded, and on the QEMU target the Azure Arc agent installed and locked down but not connected (Microsoft does not support Azure Arc on Azure VMs).

Every VM made from the image applies them again on its first boot, after cloud-init, with the deployment data cloud-init writes to /etc/puppetlabs/code/environments/production/data/local.yaml (root only, 0600): the onboarding package, Azure Arc's service principal and target, or anything else the modules take. That is the only place for secrets; the image has none.

## Built from

The finished [`ubuntu-24.04`](../ubuntu-24.04) image, so it keeps that image's hardening: UBUNTU24-CIS `1.8.0`, CIS profile `level1-server`, audited with UBUNTU24-CIS-Audit at commit `4eb9eb9e6d39`. The build boots it as a new VM, patches it, adds the tools below and generalises it again. It does not harden it a second time: the test audits the result with the same gate, so a tool that weakens the hardening fails the build.

## Tools

From the catalogue in [`tools/tools.yml`](../../tools/tools.yml). Installed after the base image's hardening, as root, readable by every user. The test runs each one as an unprivileged user.

| Tool | Version | Installed from | What |
|---|---|---|---|
| `openvox` | `1.0.0` | an Ansible role, pinned to its release and the commit it must resolve to | OpenVox, masterless, applying the Libre DevOps Puppet modules at build and first boot |

## Exceptions

The CIS controls this image does not meet, from the registry in [`exceptions.yml`](../../exceptions.yml). They include every exception for its base, `ubuntu-24.04`. The test fails the build on any other audit failure, on an exception whose control now passes, and on one past its review date.

| ID | Controls | Kind | Risk | Review by | Decision |
|---|---|---|---|---|---|
| EX-001 | 1.4.1 | deviation | low | 2027-05-11 | **No bootloader password in the image.** A bootloader password set in the image would be the same on every VM built from it, so anyone with the image would know it, and it would block the console recovery that cloud platforms and hypervisors rely on. Mitigation: Changing boot entries needs access to the VM's console, which the platform's own access control protects. Set a password per VM at deployment where policy needs one. |
| EX-002 | 1.1.1.10 | deviation | low | 2027-05-13 | **Filesystem kernel modules the image needs stay loadable.** The image needs fat, which vfat uses, to mount the EFI system partition at every boot, isofs to read cloud-init seed disks (NoCloud and config drives), and overlay for podman's overlay storage driver, which every container uses. On Azure the image also keeps udf: the platform hands each VM its provisioning data, the admin password and custom data among it, on a UDF disc, and with udf blocked cloud-init falls back to the instance metadata service, which carries neither (found on the first Azure smoke test, 29 November 2026). RHEL 9 also keeps jbd2, which ext4 needs, because CIS counts ext4 as a standard filesystem and RHEL builds both as modules. The harden step blocks every other filesystem module the kernel ships, apart from those mounted and the ones CIS counts as standard (ext2, ext3, ext4, xfs and vfat), because the lockdown roles only report on this control. The audit fails while any unused module can load, so it cannot pass in full. Podman is in the golden images because containers are the basis of most builds; its vfs driver needs no module but copies every layer in full, which is too slow and too large for CI. Mitigation: fat is mounted on every boot anyway, and isofs and udf only parse discs attached to the VM, which the platform controls. overlay is the filesystem the container engines use everywhere, and is loaded only when a container starts. Images built on this one that need another module record their own exception. |
| EX-003 | 1.2.1.2 | manual | low | 2027-05-11 | **Package repositories (manual control).** The image uses only its distribution's own signed repositories, as the installer configured them. Review any repository a deployment adds. |
| EX-004 | 2.1.22 | manual | low | 2027-05-11 | **Listening services (manual control).** The image listens on SSH (22/tcp) only, apart from local services on loopback (chronyd's command port on rhel-9) and, on ubuntu-24.04, the DHCP client. Review services a deployment adds. |
| EX-005 | 4.2.5 | manual | low | 2027-05-11 | **Outbound firewall policy (manual control).** The firewall denies outbound traffic except DNS, HTTP, HTTPS and NTP, the lockdown role's default port list, and SSH, which the image adds so git and Ansible can work over SSH. Review it against your policy. |
| EX-006 | 4.2.6 | manual | low | 2027-05-11 | **Firewall rules for open ports (manual control).** SSH is the only port open to the network, and the firewall allows it. Review ports a deployment opens. |
| EX-007 | 6.1.1.2 | manual | low | 2027-05-11 | **Journal file permissions (manual control).** The image keeps systemd's default journal file permissions. Review them against your policy. |
| EX-018 | 1.3.1.3 | deviation | low | 2027-05-13 | **AppArmor profiles stay as Ubuntu ships them, so containers run.** Running containers is a main use case for these images, and this control stops it. UBUNTU24-CIS applies it by moving every AppArmor profile into complain mode, including the ones Ubuntu ships with flags=(unconfined), which only name a program and allow it user namespaces. Tested on 13 November 2026: with podman's profile in complain mode the kernel refuses overlayfs its whiteouts and tmpfiles, so podman has no storage driver, as root or not, and with crun's no container starts. Neither logs a denial. So the image does not apply the control, and the audit skips it. Mitigation: AppArmor stays enabled and as Ubuntu ships it, checked on the image on 13 November 2026: nine profiles in enforce mode, among them chronyd, unix-chkpwd and unprivileged_userns, where the control at Level 1 left one; four in complain mode; and the ones Ubuntu ships unconfined stay unconfined. Ubuntu's restriction on unprivileged user namespaces (kernel.apparmor_restrict_unprivileged_userns) stays on. Podman confines each container itself: a rootful container runs under podman's own enforcing AppArmor profile with a seccomp filter, and a rootless one, which is how CI agents run, with a seccomp filter in a user namespace that maps root in the container to the user's subordinate IDs. |

## Targets

| Target | Packer source |
|---|---|
| `azure-arm` | [`azure-arm.pkr.hcl`](./azure-arm.pkr.hcl) |
| `qemu` | [`qemu.pkr.hcl`](./qemu.pkr.hcl) |

Build its base first, then build and test it: `just build ubuntu-24.04`, then `just all openvox-ubuntu-24.04`.
