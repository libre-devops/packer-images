## Audit: gitlab-runner-ubuntu-24.04 (qemu)

UBUNTU24-CIS-Audit at `4eb9eb9e6d39`, against the image as built.

| Checks | Passed | Failed | Skipped |
|---:|---:|---:|---:|
| 589 | 580 | 8 | 1 |

| Control | Check | Failed | Exception |
|---|---|---:|---|
| 1.1.1.10 | Ensure unused filesystems kernel modules are not available | 2 | EX-002, deviation, low risk, review by 2027-05-13: Filesystem kernel modules the image needs stay loadable |
| 1.2.1.2 | Ensure package manager repositories are configured: Manual | 1 | EX-003, manual, low risk, review by 2027-05-11: Package repositories (manual control) |
| 1.4.1 | Ensure bootloader password is set | 1 | EX-001, deviation, low risk, review by 2027-05-11: No bootloader password in the image |
| 2.1.22 | Ensure only approved services are listening on a network interface: Manual Check required | 1 | EX-004, manual, low risk, review by 2027-05-11: Listening services (manual control) |
| 4.2.5 | Ensure ufw outbound connections are configured: Manual | 1 | EX-005, manual, low risk, review by 2027-05-11: Outbound firewall policy (manual control) |
| 4.2.6 | Ensure ufw firewall rules exist for all open ports: Manual | 1 | EX-006, manual, low risk, review by 2027-05-11: Firewall rules for open ports (manual control) |
| 6.1.1.2 | Ensure journald log file access is configured: Manual Check Required | 1 | EX-007, manual, low risk, review by 2027-05-11: Journal file permissions (manual control) |

Notes:

- EX-018 covers 1.3.1.3, which the image switches off in the role, so the audit skips it.

Every failed check is covered by an exception, and every exception is current and still needed.

# CIS audit of gitlab-runner-ubuntu-24.04 (qemu)

**Passed.** 1 of 1 host passed. 193 checks ran: 186 passed, 7 waived; 1 skipped.

## Hosts

| Host | Label | Platform | Verdict | Passed | Failed | Errors | Warnings | Waived | Skipped | Pass rate |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| test-vm | gitlab-runner-ubuntu-24.04 | Ubuntu 24.04 (x86_64) | Passed | 186 | 0 | 0 | 0 | 7 | 1 | 100% |

## Accepted by a waiver

These failed, but a waiver accepts them, so they do not count against the verdict.

| Host | Severity | Check | Was | Detail | Waiver |
|---|---|---|---|---|---|
| test-vm | Medium | Ensure unused filesystems kernel modules are not available `1.1.1.10` | Failed | 2 of 2 check(s) failed: Ensure unused filesystems kernel modules are not available | Filesystem kernel modules the image needs stay loadable (deviation, low risk) (EX-002), expires 2027-05-13 |
| test-vm | Medium | Ensure package manager repositories are configured `1.2.1.2` | Failed | 1 of 2 check(s) failed: Ensure package manager repositories are configured: Manual | Package repositories (manual control) (manual, low risk) (EX-003), expires 2027-05-11 |
| test-vm | Medium | Ensure bootloader password is set `1.4.1` | Failed | 1 of 1 check(s) failed: Ensure bootloader password is set | No bootloader password in the image (deviation, low risk) (EX-001), expires 2027-05-11 |
| test-vm | Medium | Ensure only approved services are listening on a network interface `2.1.22` | Failed | 1 of 2 check(s) failed: Ensure only approved services are listening on a network interface: Manual Check required | Listening services (manual control) (manual, low risk) (EX-004), expires 2027-05-11 |
| test-vm | Medium | Ensure ufw outbound connections are configured `4.2.5` | Failed | 1 of 2 check(s) failed: Ensure ufw outbound connections are configured: Manual | Outbound firewall policy (manual control) (manual, low risk) (EX-005), expires 2027-05-11 |
| test-vm | Medium | Ensure ufw firewall rules exist for all open ports `4.2.6` | Failed | 1 of 2 check(s) failed: Ensure ufw firewall rules exist for all open ports: Manual | Firewall rules for open ports (manual control) (manual, low risk) (EX-006), expires 2027-05-11 |
| test-vm | Medium | Ensure journald log file access is configured `6.1.1.2` | Failed | 1 of 2 check(s) failed: Ensure journald log file access is configured: Manual Check Required | Journal file permissions (manual control) (manual, low risk) (EX-007), expires 2027-05-11 |

## All results

### test-vm (gitlab-runner-ubuntu-24.04)

Ubuntu 24.04 (x86_64), kernel 6.8.0-151-generic.

#### CIS audit (UBUNTU24-CIS-Audit)

| Property | Value |
|---|---|
| audit | UBUNTU24-CIS-Audit 4eb9eb9e6d39 |
| benchmark | CIS UBUNTU24 1.0.0 |
| exceptions | exceptions.yml, as waivers: the gate also checks review dates and accepted findings |
| goss checks | Count: 589, Failed: 8, Skipped: 1, Duration: 0.830s |

| Check | Severity | Outcome | Detail | Metrics |
|---|---|---|---|---|
| Ensure cramfs kernel module is not available `1.1.1.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure freevxfs kernel module is not available `1.1.1.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure hfs kernel module is not available `1.1.1.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure hfsplus kernel module is not available `1.1.1.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure jffs2 kernel module is not available `1.1.1.5` | Medium | Passed | 4 check(s) passed |  |
| Ensure unused filesystems kernel modules are not available `1.1.1.10` | Medium | Waived: Filesystem kernel modules the image needs stay loadable (deviation, low risk) | 2 of 2 check(s) failed: Ensure unused filesystems kernel modules are not available |  |
| Ensure /tmp is a separate partition `1.1.2.1.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure nodev option set on /tmp partition `1.1.2.1.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure nosuid option set on /tmp partition `1.1.2.1.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure noexec option set on /tmp partition `1.1.2.1.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure /dev/shm is a separate partition `1.1.2.2.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure nodev option set on /dev/shm partition `1.1.2.2.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure nosuid option set on /dev/shm partition `1.1.2.2.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure noexec option set on /dev/shm partition `1.1.2.2.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure nodev option set on /home partition `1.1.2.3.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure nosuid option set on /home partition `1.1.2.3.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure nodev option set on /var partition `1.1.2.4.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure nosuid option set on /var partition `1.1.2.4.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure nodev option set on /var/tmp partition `1.1.2.5.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure nosuid option set on /var/tmp partition `1.1.2.5.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure noexec option set on /var/tmp partition `1.1.2.5.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure nodev option set on /var/log partition `1.1.2.6.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure nosuid option set on /var/log partition `1.1.2.6.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure noexec option set on /var/log partition `1.1.2.6.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure nodev option set on /var/log/audit partition `1.1.2.7.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure nosuid option set on /var/log/audit partition `1.1.2.7.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure noexec option set on /var/log/audit partition `1.1.2.7.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure package manager repositories are configured `1.2.1.2` | Medium | Waived: Package repositories (manual control) (manual, low risk) | 1 of 2 check(s) failed: Ensure package manager repositories are configured: Manual |  |
| Ensure updates, patches, and additional security software are installed `1.2.2.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure AppArmor is installed `1.3.1.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure AppArmor is enabled in the bootloader configuration `1.3.1.2` | Medium | Passed | 4 check(s) passed |  |
| CIS 1.3.1.3 `1.3.1.3` | Medium | Skipped | Switched off in the hardening profile under EX-018: AppArmor profiles stay as Ubuntu ships them, so containers run, so the audit does not check it |  |
| Ensure bootloader password is set `1.4.1` | Medium | Waived: No bootloader password in the image (deviation, low risk) | 1 of 1 check(s) failed: Ensure bootloader password is set |  |
| Ensure access to bootloader config is configured `1.4.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure address space layout randomization is enabled `1.5.1` | Medium | Passed | 3 check(s) passed |  |
| Ensure ptrace_scope is restricted `1.5.2` | Medium | Passed | 3 check(s) passed |  |
| Ensure core dumps are restricted `1.5.3` | Medium | Passed | 9 check(s) passed |  |
| Ensure prelink is not installed `1.5.4` | Medium | Passed | 1 check(s) passed |  |
| Ensure Automatic Error Reporting is not enabled `1.5.5` | Medium | Passed | 3 check(s) passed |  |
| Ensure message of the day is configured properly `1.6.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure local login warning banner is configured properly `1.6.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure remote login warning banner is configured properly `1.6.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure access to /etc/motd is configured `1.6.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure access to /etc/issue is configured `1.6.5` | Medium | Passed | 4 check(s) passed |  |
| Ensure access to /etc/issue.net is configured `1.6.6` | Medium | Passed | 4 check(s) passed |  |
| Ensure dhcp server services are not in use `2.1.3` | Medium | Passed | 1 check(s) passed |  |
| Ensure dns server services are not in use `2.1.4` | Medium | Passed | 1 check(s) passed |  |
| Ensure dnsmasq services are not in use `2.1.5` | Medium | Passed | 1 check(s) passed |  |
| Ensure ftp server services are not in use `2.1.6` | Medium | Passed | 1 check(s) passed |  |
| Ensure ldap server services are not in use `2.1.7` | Medium | Passed | 1 check(s) passed |  |
| Ensure message access server services are not in use `2.1.8` | Medium | Passed | 2 check(s) passed |  |
| Ensure rsync services are not in use `2.1.13` | Medium | Passed | 1 check(s) passed |  |
| Ensure samba file server services are not in use `2.1.14` | Medium | Passed | 1 check(s) passed |  |
| Ensure snmp services are not in use `2.1.15` | Medium | Passed | 1 check(s) passed |  |
| Ensure tftp server services are not in use `2.1.16` | Medium | Passed | 1 check(s) passed |  |
| Ensure web proxy server services are not in use `2.1.17` | Medium | Passed | 1 check(s) passed |  |
| Ensure web server services are not in use `2.1.18` | Medium | Passed | 2 check(s) passed |  |
| Ensure xinetd services are not in use `2.1.19` | Medium | Passed | 1 check(s) passed |  |
| Ensure only approved services are listening on a network interface `2.1.22` | Medium | Waived: Listening services (manual control) (manual, low risk) | 1 of 2 check(s) failed: Ensure only approved services are listening on a network interface: Manual Check required |  |
| Ensure rsh client is not installed `2.2.2` | Medium | Passed | 1 check(s) passed |  |
| Ensure talk client is not installed `2.2.3` | Medium | Passed | 1 check(s) passed |  |
| Ensure telnet client is not installed `2.2.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure ldap client is not installed `2.2.5` | Medium | Passed | 1 check(s) passed |  |
| Ensure ftp client is not installed `2.2.6` | Medium | Passed | 2 check(s) passed |  |
| Ensure a single time synchronization daemon is in use `2.3.1.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure chrony is configured with authorized timeserver `2.3.3.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure chrony is running as user _chrony `2.3.3.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure chrony is enabled and running `2.3.3.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure cron daemon is enabled and active `2.4.1.1` | Medium | Passed | 3 check(s) passed |  |
| Ensure permissions on /etc/crontab are configured `2.4.1.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/cron.hourly are configured `2.4.1.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/cron.daily are configured `2.4.1.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/cron.weekly are configured `2.4.1.5` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/cron.monthly are configured `2.4.1.6` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/cron.d are configured `2.4.1.7` | Medium | Passed | 4 check(s) passed |  |
| Ensure crontab is restricted to authorized users `2.4.1.8` | Medium | Passed | 9 check(s) passed |  |
| Ensure at is restricted to authorized users `2.4.2.1` | Medium | Passed | 5 check(s) passed |  |
| Ensure wireless interfaces are disabled `3.1.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure ip forwarding is disabled `3.3.1` | Medium | Passed | 6 check(s) passed |  |
| Ensure packet redirect sending is disabled `3.3.2` | Medium | Passed | 6 check(s) passed |  |
| Ensure bogus icmp responses are ignored `3.3.3` | Medium | Passed | 3 check(s) passed |  |
| Ensure broadcast icmp requests are ignored `3.3.4` | Medium | Passed | 3 check(s) passed |  |
| Ensure icmp redirects are not accepted `3.3.5` | Medium | Passed | 12 check(s) passed |  |
| Ensure secure icmp redirects are not accepted `3.3.6` | Medium | Passed | 6 check(s) passed |  |
| Ensure reverse path filtering is enabled `3.3.7` | Medium | Passed | 6 check(s) passed |  |
| Ensure source routed packets are not accepted `3.3.8` | Medium | Passed | 12 check(s) passed |  |
| Ensure suspicious packets are logged `3.3.9` | Medium | Passed | 6 check(s) passed |  |
| Ensure tcp syn cookies is enabled `3.3.10` | Medium | Passed | 3 check(s) passed |  |
| Ensure ipv6 router advertisements are not accepted `3.3.11` | Medium | Passed | 6 check(s) passed |  |
| Ensure a single firewall configuration utility is in use `4.1.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure ufw is installed `4.2.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure iptables-persistent is not installed with ufw `4.2.2` | Medium | Passed | 1 check(s) passed |  |
| Ensure ufw service is enabled `4.2.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure ufw loopback traffic is configured `4.2.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure ufw outbound connections are configured `4.2.5` | Medium | Waived: Outbound firewall policy (manual control) (manual, low risk) | 1 of 2 check(s) failed: Ensure ufw outbound connections are configured: Manual |  |
| Ensure ufw firewall rules exist for all open ports `4.2.6` | Medium | Waived: Firewall rules for open ports (manual control) (manual, low risk) | 1 of 2 check(s) failed: Ensure ufw firewall rules exist for all open ports: Manual |  |
| Ensure ufw default deny firewall policy `4.2.7` | Medium | Passed | 2 check(s) passed |  |
| Ensure permissions on /etc/ssh/sshd_config are configured `5.1.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on SSH private host key files are configured `5.1.2` | Medium | Passed | 6 check(s) passed |  |
| Ensure permissions on SSH public host key files are configured `5.1.3` | Medium | Passed | 6 check(s) passed |  |
| Ensure sshd access is configured `5.1.4` | Medium | Passed | 1 check(s) passed |  |
| Ensure sshd Banner is configured `5.1.5` | Medium | Passed | 4 check(s) passed |  |
| Ensure sshd Ciphers are configured `5.1.6` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured `5.1.7` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd HostbasedAuthentication is disabled `5.1.10` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd IgnoreRhosts is enabled `5.1.11` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd KexAlgorithms is configured `5.1.12` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd LoginGraceTime is configured `5.1.13` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd LogLevel is configured `5.1.14` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd MACs are configured `5.1.15` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd MaxAuthTries is configured `5.1.16` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd MaxSessions is configured `5.1.17` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd MaxStartups is configured `5.1.18` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd PermitEmptyPasswords is disabled `5.1.19` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd PermitRootLogin is disabled `5.1.20` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd PermitUserEnvironment is disabled `5.1.21` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd UsePAM is enabled `5.1.22` | Medium | Passed | 2 check(s) passed |  |
| Ensure sudo is installed `5.2.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure sudo commands use pty `5.2.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure sudo log file exists `5.2.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure re-authentication for privilege escalation is not disabled globally `5.2.5` | Medium | Passed | 2 check(s) passed |  |
| Ensure sudo authentication timeout is configured correctly `5.2.6` | Medium | Passed | 2 check(s) passed |  |
| Ensure access to the su command is restricted `5.2.7` | Medium | Passed | 4 check(s) passed |  |
| Ensure latest version of pam is installed `5.3.1.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure libpam-modules is installed `5.3.1.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure libpam-pwquality is installed `5.3.1.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure pam_unix module is enabled `5.3.2.1` | Medium | Passed | 8 check(s) passed |  |
| Ensure pam_faillock module is enabled `5.3.2.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure pam_pwquality module is enabled `5.3.2.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure pam_pwhistory module is enabled `5.3.2.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure password failed attempts lockout is configured `5.3.3.1.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure password unlock time is configured `5.3.3.1.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure password number of changed characters is configured `5.3.3.2.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure minimum password length is configured `5.3.3.2.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure password complexity is configured `5.3.3.2.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure password same consecutive characters is configured `5.3.3.2.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure password maximum sequential characters is configured `5.3.3.2.5` | Medium | Passed | 4 check(s) passed |  |
| Ensure password dictionary check is enabled `5.3.3.2.6` | Medium | Passed | 4 check(s) passed |  |
| Ensure password quality checking is enforced `5.3.3.2.7` | Medium | Passed | 4 check(s) passed |  |
| Ensure password quality is enforced for the root user `5.3.3.2.8` | Medium | Passed | 2 check(s) passed |  |
| Ensure password history remember is configured `5.3.3.3.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure password history is enforced for the root user `5.3.3.3.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure pam_pwhistory includes use_authtok `5.3.3.3.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure pam_unix does not include nullok `5.3.3.4.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure pam_unix does not include remember `5.3.3.4.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure pam_unix includes a strong password hashing algorithm `5.3.3.4.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure pam_unix includes use_authtok `5.3.3.4.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure password expiration is configured `5.4.1.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure password expiration warning days is configured `5.4.1.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure strong password hashing algorithm is configured `5.4.1.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure inactive password lock is configured `5.4.1.5` | Medium | Passed | 4 check(s) passed |  |
| Ensure all users last password change date is in the past `5.4.1.6` | Medium | Passed | 2 check(s) passed |  |
| Ensure root is the only UID 0 account `5.4.2.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure root is the only GID 0 account `5.4.2.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure group root is the only GID 0 group `5.4.2.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure root account access is controlled `5.4.2.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure root path integrity `5.4.2.5` | Medium | Passed | 2 check(s) passed |  |
| Ensure root user umask is configured `5.4.2.6` | Medium | Passed | 2 check(s) passed |  |
| Ensure system accounts do not have a valid login shell `5.4.2.7` | Medium | Passed | 2 check(s) passed |  |
| Ensure accounts without a valid login shell are locked `5.4.2.8` | Medium | Passed | 2 check(s) passed |  |
| Ensure default user shell timeout is configured `5.4.3.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure default user umask is configured `5.4.3.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure journald service is enabled and active `6.1.1.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure journald log file access is configured `6.1.1.2` | Medium | Waived: Journal file permissions (manual control) (manual, low risk) | 1 of 2 check(s) failed: Ensure journald log file access is configured: Manual Check Required |  |
| Ensure journald log file rotation is configured `6.1.1.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure only one logging system is in use `6.1.1.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure systemd-journal-remote is installed `6.1.2.1.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure systemd-journal-remote service is not in use `6.1.2.1.4` | Medium | Passed | 7 check(s) passed |  |
| Ensure journald ForwardToSyslog is disabled `6.1.2.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure journald Compress is configured `6.1.2.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure journald Storage is configured `6.1.2.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure access to all logfiles has been configured `6.1.4.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure AIDE is installed `6.3.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure filesystem integrity is regularly checked `6.3.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure permissions on /etc/passwd are configured `7.1.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/passwd- are configured `7.1.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/group are configured `7.1.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/group- are configured `7.1.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/shadow are configured `7.1.5` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/shadow- are configured `7.1.6` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/gshadow are configured `7.1.7` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/gshadow- are configured `7.1.8` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/shells are configured `7.1.9` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/security/opasswd are configured `7.1.10` | Medium | Passed | 4 check(s) passed |  |
| Ensure accounts in /etc/passwd use shadowed passwords `7.2.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure /etc/shadow password fields are not empty `7.2.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure all groups in /etc/passwd exist in /etc/group `7.2.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure shadow group is empty `7.2.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure no duplicate UIDs exist `7.2.5` | Medium | Passed | 2 check(s) passed |  |
| Ensure no duplicate GIDs exist `7.2.6` | Medium | Passed | 2 check(s) passed |  |
| Ensure no duplicate user names exist `7.2.7` | Medium | Passed | 2 check(s) passed |  |
| Ensure no duplicate group names exist `7.2.8` | Medium | Passed | 2 check(s) passed |  |
| Ensure local interactive user home directories are configured `7.2.9` | Medium | Passed | 6 check(s) passed |  |
| Ensure local interactive user dot files access is configured `7.2.10` | Medium | Passed | 6 check(s) passed |  |

## How it was judged

| Setting | Value |
|---|---|
| Failures that count | Low severity and above (lower ones are warnings) |
| Failures allowed per host | 0 |
| Minimum pass rate per host | None |
| Minimum checks run per host | 1 |
| Failed hosts allowed | 0 |
| Expected checks | None |

### Waivers

| Check | Reason | Reference | Expires | State | Used |
|---|---|---|---|---|---:|
| `1.4.1` (cis_audit) | No bootloader password in the image (deviation, low risk) | EX-001 | 2027-05-11 | Applied | 1 |
| `1.1.1.10` (cis_audit) | Filesystem kernel modules the image needs stay loadable (deviation, low risk) | EX-002 | 2027-05-13 | Applied | 1 |
| `1.2.1.2` (cis_audit) | Package repositories (manual control) (manual, low risk) | EX-003 | 2027-05-11 | Applied | 1 |
| `2.1.22` (cis_audit) | Listening services (manual control) (manual, low risk) | EX-004 | 2027-05-11 | Applied | 1 |
| `4.2.5` (cis_audit) | Outbound firewall policy (manual control) (manual, low risk) | EX-005 | 2027-05-11 | Applied | 1 |
| `4.2.6` (cis_audit) | Firewall rules for open ports (manual control) (manual, low risk) | EX-006 | 2027-05-11 | Applied | 1 |
| `6.1.1.2` (cis_audit) | Journal file permissions (manual control) (manual, low risk) | EX-007 | 2027-05-11 | Applied | 1 |

## About this run

| Property | Value |
|---|---|
| commit | f3f15233a7cb |
| image | gitlab-runner-ubuntu-24.04 |
| run | https://github.com/libre-devops/packer-images/actions/runs/46491924998 |
| target | qemu |

---

Generated 2026-11-30T19:35:11Z by libre_devops.test_results_report. Outcomes: **Failed** and **Error** count against the verdict; Warning is a failure below the severity threshold; Waived is a failure a waiver accepts; Skipped did not run. The JSON report has every field.
