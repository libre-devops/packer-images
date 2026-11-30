## Audit: gitlab-runner-rhel-9 (qemu)

RHEL9-CIS-Audit at `82a1ab34d5e1`, against the image as built.

| Checks | Passed | Failed | Skipped |
|---:|---:|---:|---:|
| 620 | 606 | 11 | 3 |

| Control | Check | Failed | Exception |
|---|---|---:|---|
| 1.7.2 | Ensure local login warning banner is configured properly 1.7.5: Ensure access to /etc/issue is configured | 1 | EX-016, false-positive, low risk, review by 2027-05-11: Login banner check expects a trailing space |
| 1.7.5 | Ensure local login warning banner is configured properly 1.7.5: Ensure access to /etc/issue is configured | 1 | EX-016, false-positive, low risk, review by 2027-05-11: Login banner check expects a trailing space |
| 2.1.22 | Ensure only approved services are listening on a network interface: Manual Check Required | 1 | EX-004, manual, low risk, review by 2027-05-11: Listening services (manual control) |
| 3.1.2 | Ensure wireless interfaces are disabled | 1 | EX-014, false-positive, low risk, review by 2027-05-11: No wireless hardware fails the wireless check |
| 4.2.1 | Ensure firewalld drops unnecessary services and ports: Manual Check Required | 1 | EX-009, manual, low risk, review by 2027-05-11: Firewall services (manual control) |
| 4.2.2 | Ensure firewalld loopback traffic is configured: Manual Check Required | 1 | EX-010, manual, low risk, review by 2027-05-11: Firewall loopback traffic (manual control) |
| 5.1.7 | Ensure sshd access is configured: config | 1 | EX-013, false-positive, low risk, review by 2027-05-11: SSH access check cannot match sshd syntax |
| 5.4.1.2 | Ensure minimum password days is configured: check users | 2 | EX-017, false-positive, low risk, review by 2027-05-11: Level 2 minimum password age checked at Level 1 |
| 5.4.2.4 | Ensure root account access is controlled | 1 | EX-012, false-positive, low risk, review by 2027-05-11: Locked root account fails the root access check |
| 7.1.12 | Ensure no files or directories without an owner and a group exist | 1 | EX-015, false-positive, low risk, review by 2027-05-11: Unowned files check lists every file |
| 7.1.13 | Ensure SUID and SGID files are reviewed | 1 | EX-011, manual, low risk, review by 2027-05-11: SUID and SGID files (manual control) |

Notes:

- EX-001 covers 1.4.1, which RHEL9-CIS-Audit has no check for.
- EX-002 covers 1.1.1.9, which RHEL9-CIS-Audit has no check for.
- EX-008 covers 6.2.2.1.2, which the image switches off in the role, so the audit skips it.
- EX-008 covers 6.2.2.1.3, which the image switches off in the role, so the audit skips it.
- EX-011 is a manual exception, but the audit's title for 7.1.13 does not say Manual: check it is one.
- EX-020 covers 5.4.1.6, which the image switches off in the role, so the audit skips it.

Every failed check is covered by an exception, and every exception is current and still needed.

# CIS audit of gitlab-runner-rhel-9 (qemu)

**Passed.** 1 of 1 host passed. 203 checks ran: 192 passed, 11 waived; 3 skipped.

## Hosts

| Host | Label | Platform | Verdict | Passed | Failed | Errors | Warnings | Waived | Skipped | Pass rate |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| test-vm | gitlab-runner-rhel-9 | AlmaLinux 9.9 (x86_64) | Passed | 192 | 0 | 0 | 0 | 11 | 3 | 100% |

## Accepted by a waiver

These failed, but a waiver accepts them, so they do not count against the verdict.

| Host | Severity | Check | Was | Detail | Waiver |
|---|---|---|---|---|---|
| test-vm | Medium | Ensure local login warning banner is configured properly `1.7.2` | Failed | 1 of 5 check(s) failed: Ensure local login warning banner is configured properly 1.7.5: Ensure access to /etc/issue is configured | Login banner check expects a trailing space (false-positive, low risk) (EX-016), expires 2027-05-11 |
| test-vm | Medium | Ensure access to /etc/issue is configured `1.7.5` | Failed | 1 of 5 check(s) failed: Ensure local login warning banner is configured properly 1.7.5: Ensure access to /etc/issue is configured | Login banner check expects a trailing space (false-positive, low risk) (EX-016), expires 2027-05-11 |
| test-vm | Medium | Ensure only approved services are listening on a network interface `2.1.22` | Failed | 1 of 2 check(s) failed: Ensure only approved services are listening on a network interface: Manual Check Required | Listening services (manual control) (manual, low risk) (EX-004), expires 2027-05-11 |
| test-vm | Medium | Ensure wireless interfaces are disabled `3.1.2` | Failed | 1 of 2 check(s) failed: Ensure wireless interfaces are disabled | No wireless hardware fails the wireless check (false-positive, low risk) (EX-014), expires 2027-05-11 |
| test-vm | Medium | Ensure firewalld drops unnecessary services and ports `4.2.1` | Failed | 1 of 2 check(s) failed: Ensure firewalld drops unnecessary services and ports: Manual Check Required | Firewall services (manual control) (manual, low risk) (EX-009), expires 2027-05-11 |
| test-vm | Medium | Ensure firewalld loopback traffic is configured `4.2.2` | Failed | 1 of 2 check(s) failed: Ensure firewalld loopback traffic is configured: Manual Check Required | Firewall loopback traffic (manual control) (manual, low risk) (EX-010), expires 2027-05-11 |
| test-vm | Medium | Ensure sshd access is configured `5.1.7` | Failed | 1 of 2 check(s) failed: Ensure sshd access is configured: config | SSH access check cannot match sshd syntax (false-positive, low risk) (EX-013), expires 2027-05-11 |
| test-vm | Medium | Ensure minimum password days is configured `5.4.1.2` | Failed | 2 of 4 check(s) failed: Ensure minimum password days is configured: check users | Level 2 minimum password age checked at Level 1 (false-positive, low risk) (EX-017), expires 2027-05-11 |
| test-vm | Medium | Ensure root account access is controlled `5.4.2.4` | Failed | 1 of 2 check(s) failed: Ensure root account access is controlled | Locked root account fails the root access check (false-positive, low risk) (EX-012), expires 2027-05-11 |
| test-vm | Medium | Ensure no files or directories without an owner and a group exist `7.1.12` | Failed | 1 of 2 check(s) failed: Ensure no files or directories without an owner and a group exist | Unowned files check lists every file (false-positive, low risk) (EX-015), expires 2027-05-11 |
| test-vm | Medium | Ensure SUID and SGID files are reviewed `7.1.13` | Failed | 1 of 2 check(s) failed: Ensure SUID and SGID files are reviewed | SUID and SGID files (manual control) (manual, low risk) (EX-011), expires 2027-05-11 |

## All results

### test-vm (gitlab-runner-rhel-9)

AlmaLinux 9.9 (x86_64), kernel 5.14.0-741.27.1.el9_9.x86_64.

#### CIS audit (RHEL9-CIS-Audit)

| Property | Value |
|---|---|
| audit | RHEL9-CIS-Audit 82a1ab34d5e1 |
| benchmark | CIS RHEL9 2.0.0 |
| exceptions | exceptions.yml, as waivers: the gate also checks review dates and accepted findings |
| goss checks | Count: 620, Failed: 11, Skipped: 3, Duration: 26.519s |

| Check | Severity | Outcome | Detail | Metrics |
|---|---|---|---|---|
| Ensure cramfs kernel module is not available `1.1.1.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure freevxfs kernel module is not available `1.1.1.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure hfs kernel module is not available `1.1.1.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure hfsplus kernel module is not available `1.1.1.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure jffs2 kernel module is not available `1.1.1.5` | Medium | Passed | 4 check(s) passed |  |
| Ensure usb-storage kernel module is not available `1.1.1.8` | Medium | Passed | 4 check(s) passed |  |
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
| Ensure GPG keys are configured `1.2.1.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure gpgcheck is globally activated `1.2.1.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure package manager repositories are configured `1.2.1.4` | Medium | Passed | 1 check(s) passed |  |
| Ensure updates, patches, and additional security software are installed `1.2.2.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure SELinux is installed `1.3.1.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure SELinux is not disabled in bootloader configuration `1.3.1.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure SELinux policy is configured `1.3.1.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure the SELinux mode is not disabled `1.3.1.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure the MCS Translation Service (mcstrans) is not installed `1.3.1.7` | Medium | Passed | 1 check(s) passed |  |
| Ensure SETroubleshoot is not installed `1.3.1.8` | Medium | Passed | 1 check(s) passed |  |
| CIS 1.4.2: Command efi_boot_opts `1.4.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure address space layout randomization is enabled `1.5.1` | Medium | Passed | 3 check(s) passed |  |
| Ensure ptrace_scope is restricted `1.5.2` | Medium | Passed | 3 check(s) passed |  |
| Ensure core dump backtraces are disabled `1.5.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure core dump storage is disabled `1.5.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure system wide crypto policy is not set to legacy `1.6.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure system wide crypto policy is not set in sshd configuration `1.6.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure system wide crypto policy disables sha1 hash and signature support `1.6.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure system wide crypto policy disables macs less than 128 bits `1.6.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure system wide crypto policy disables cbc for ssh `1.6.5` | Medium | Passed | 2 check(s) passed |  |
| Ensure system wide crypto policy disables chacha20- poly1305 for ssh `1.6.6` | Medium | Passed | 2 check(s) passed |  |
| Ensure system wide crypto policy disables EtM for ssh `1.6.7` | Medium | Passed | 2 check(s) passed |  |
| Ensure message of the day is configured properly `1.7.1` | Medium | Passed | 5 check(s) passed |  |
| Ensure local login warning banner is configured properly `1.7.2` | Medium | Waived: Login banner check expects a trailing space (false-positive, low risk) | 1 of 5 check(s) failed: Ensure local login warning banner is configured properly 1.7.5: Ensure access to /etc/issue is configured |  |
| Ensure remote login warning banner is configured properly `1.7.3` | Medium | Passed | 5 check(s) passed |  |
| Ensure access to /etc/motd is configured `1.7.4` | Medium | Passed | 5 check(s) passed |  |
| Ensure access to /etc/issue is configured `1.7.5` | Medium | Waived: Login banner check expects a trailing space (false-positive, low risk) | 1 of 5 check(s) failed: Ensure local login warning banner is configured properly 1.7.5: Ensure access to /etc/issue is configured |  |
| Ensure access to /etc/issue.net is configured `1.7.6` | Medium | Passed | 5 check(s) passed |  |
| Ensure autofs services are not in use `2.1.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure avahi daemon services are not in use `2.1.2` | Medium | Passed | 1 check(s) passed |  |
| Ensure dhcp server services are not in use `2.1.3` | Medium | Passed | 1 check(s) passed |  |
| Ensure dns server services are not in use `2.1.4` | Medium | Passed | 1 check(s) passed |  |
| Ensure dnsmasq services are not in use `2.1.5` | Medium | Passed | 1 check(s) passed |  |
| Ensure samba file server services are not in use `2.1.6` | Medium | Passed | 1 check(s) passed |  |
| Ensure ftp server services are not in use `2.1.7` | Medium | Passed | 1 check(s) passed |  |
| Ensure message access server services are not in use `2.1.8` | Medium | Passed | 2 check(s) passed |  |
| Ensure nis server services are not in use `2.1.10` | Medium | Passed | 1 check(s) passed |  |
| Ensure print server services are not in use `2.1.11` | Medium | Passed | 1 check(s) passed |  |
| Ensure rsync services are not in use `2.1.13` | Medium | Passed | 1 check(s) passed |  |
| Ensure snmp services are not in use `2.1.14` | Medium | Passed | 1 check(s) passed |  |
| Ensure telnet server services are not in use `2.1.15` | Medium | Passed | 1 check(s) passed |  |
| Ensure tftp server services are not in use `2.1.16` | Medium | Passed | 1 check(s) passed |  |
| Ensure web proxy server services are not in use `2.1.17` | Medium | Passed | 1 check(s) passed |  |
| Ensure web server services are not in use `2.1.18` | Medium | Passed | 2 check(s) passed |  |
| Ensure xinetd services are not in use `2.1.19` | Medium | Passed | 1 check(s) passed |  |
| Ensure X window server services are not in use `2.1.20` | Medium | Passed | 1 check(s) passed |  |
| Ensure only approved services are listening on a network interface `2.1.22` | Medium | Waived: Listening services (manual control) (manual, low risk) | 1 of 2 check(s) failed: Ensure only approved services are listening on a network interface: Manual Check Required |  |
| Ensure ftp client is not installed `2.2.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure nis client is not installed `2.2.3` | Medium | Passed | 1 check(s) passed |  |
| Ensure telnet client is not installed `2.2.4` | Medium | Passed | 1 check(s) passed |  |
| Ensure tftp client is not installed `2.2.5` | Medium | Passed | 1 check(s) passed |  |
| Ensure time synchronization is in use `2.3.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure chrony is configured `2.3.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure chrony is not run as the root user `2.3.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure cron daemon is enabled and active `2.4.1.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure permissions on /etc/crontab are configured `2.4.1.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/cron.hourly are configured `2.4.1.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/cron.daily are configured `2.4.1.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/cron.weekly are configured `2.4.1.5` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/cron.monthly are configured `2.4.1.6` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/cron.d are configured `2.4.1.7` | Medium | Passed | 4 check(s) passed |  |
| Ensure crontab is restricted to authorized users `2.4.1.8` | Medium | Passed | 5 check(s) passed |  |
| Ensure at is restricted to authorized users `2.4.2.1` | Medium | Passed | 5 check(s) passed |  |
| Ensure IPv6 status is identified `3.1.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure wireless interfaces are disabled `3.1.2` | Medium | Waived: No wireless hardware fails the wireless check (false-positive, low risk) | 1 of 2 check(s) failed: Ensure wireless interfaces are disabled |  |
| Ensure bluetooth services are not in use `3.1.3` | Medium | Passed | 1 check(s) passed |  |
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
| Ensure nftables is installed `4.1.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure a single firewall configuration utility is in use `4.1.2` | Medium | Passed | 7 check(s) passed |  |
| Ensure firewalld drops unnecessary services and ports `4.2.1` | Medium | Waived: Firewall services (manual control) (manual, low risk) | 1 of 2 check(s) failed: Ensure firewalld drops unnecessary services and ports: Manual Check Required |  |
| Ensure firewalld loopback traffic is configured `4.2.2` | Medium | Waived: Firewall loopback traffic (manual control) (manual, low risk) | 1 of 2 check(s) failed: Ensure firewalld loopback traffic is configured: Manual Check Required |  |
| Ensure permissions on /etc/ssh/sshd_config are configured `5.1.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on SSH private host key files are configured `5.1.2` | Medium | Passed | 6 check(s) passed |  |
| Ensure permissions on SSH public host key files are configured `5.1.3` | Medium | Passed | 6 check(s) passed |  |
| Ensure sshd Ciphers are configured `5.1.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd KexAlgorithms is configured `5.1.5` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd MACs are configured `5.1.6` | Medium | Passed | 2 check(s) passed |  |
| Ensure sshd access is configured `5.1.7` | Medium | Waived: SSH access check cannot match sshd syntax (false-positive, low risk) | 1 of 2 check(s) failed: Ensure sshd access is configured: config |  |
| Ensure sshd Banner is configured `5.1.8` | Medium | Passed | 4 check(s) passed |  |
| Ensure sshd ClientAliveInterval and ClientAliveCountMax are configured `5.1.9` | Medium | Passed | 4 check(s) passed |  |
| Ensure sshd HostbasedAuthentication is disabled `5.1.12` | Medium | Passed | 4 check(s) passed |  |
| Ensure sshd IgnoreRhosts is enabled `5.1.13` | Medium | Passed | 4 check(s) passed |  |
| Ensure sshd LoginGraceTime is configured `5.1.14` | Medium | Passed | 4 check(s) passed |  |
| Ensure sshd LogLevel is configured `5.1.15` | Medium | Passed | 4 check(s) passed |  |
| Ensure sshd MaxAuthTries is configured `5.1.16` | Medium | Passed | 4 check(s) passed |  |
| Ensure sshd MaxStartups is configured `5.1.17` | Medium | Passed | 4 check(s) passed |  |
| Ensure sshd MaxSessions is configured `5.1.18` | Medium | Passed | 4 check(s) passed |  |
| Ensure sshd PermitEmptyPasswords is disabled `5.1.19` | Medium | Passed | 4 check(s) passed |  |
| Ensure sshd PermitRootLogin is disabled `5.1.20` | Medium | Passed | 4 check(s) passed |  |
| Ensure sshd PermitUserEnvironment is disabled `5.1.21` | Medium | Passed | 4 check(s) passed |  |
| Ensure sshd UsePAM is enabled `5.1.22` | Medium | Passed | 4 check(s) passed |  |
| Ensure sudo is installed `5.2.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure sudo commands use pty `5.2.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure sudo log file exists `5.2.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure re-authentication for privilege escalation is not disabled globally `5.2.5` | Medium | Passed | 2 check(s) passed |  |
| Ensure sudo authentication timeout is configured correctly `5.2.6` | Medium | Passed | 2 check(s) passed |  |
| Ensure access to the su command is restricted `5.2.7` | Medium | Passed | 4 check(s) passed |  |
| Ensure latest version of pam is installed `5.3.1.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure latest version of authselect is installed `5.3.1.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure latest version of libpwquality is installed `5.3.1.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure active authselect profile includes pam modules `5.3.2.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure pam_faillock module is enabled `5.3.2.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure pam_pwquality module is enabled `5.3.2.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure pam_pwhistory module is enabled `5.3.2.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure pam_unix module is enabled `5.3.2.5` | Medium | Passed | 4 check(s) passed |  |
| Ensure password failed attempts lockout is configured `5.3.3.1.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure password unlock time is configured `5.3.3.1.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure password number of changed characters is configured `5.3.3.2.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure password length is configured `5.3.3.2.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure password complexity is configured `5.3.3.2.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure password same consecutive characters is configured `5.3.3.2.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure password maximum sequential characters is configured `5.3.3.2.5` | Medium | Passed | 4 check(s) passed |  |
| Ensure password dictionary check is enabled `5.3.3.2.6` | Medium | Passed | 4 check(s) passed |  |
| Ensure password quality is enforced for the root user `5.3.3.2.7` | Medium | Passed | 2 check(s) passed |  |
| Ensure password history remember is configured `5.3.3.3.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure password history is enforced for the root user `5.3.3.3.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure pam_pwhistory includes use_authtok `5.3.3.3.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure pam_unix does not include nullok `5.3.3.4.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure pam_unix does not include remember `5.3.3.4.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure pam_unix includes a strong password hashing algorithm `5.3.3.4.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure pam_unix includes use_authtok `5.3.3.4.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure password expiration is configured `5.4.1.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure minimum password days is configured `5.4.1.2` | Medium | Waived: Level 2 minimum password age checked at Level 1 (false-positive, low risk) | 2 of 4 check(s) failed: Ensure minimum password days is configured: check users |  |
| Ensure password expiration warning days is configured `5.4.1.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure strong password hashing algorithm is configured `5.4.1.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure inactive password lock is configured `5.4.1.5` | Medium | Passed | 4 check(s) passed |  |
| CIS 5.4.1.6 `5.4.1.6` | Medium | Skipped | Switched off in the hardening profile under EX-020: Future password change check depends on the day of the week, so the audit does not check it |  |
| Ensure root is the only UID 0 account `5.4.2.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure root is the only GID 0 account `5.4.2.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure group root is the only GID 0 group `5.4.2.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure root account access is controlled `5.4.2.4` | Medium | Waived: Locked root account fails the root access check (false-positive, low risk) | 1 of 2 check(s) failed: Ensure root account access is controlled |  |
| Ensure root path integrity `5.4.2.5` | Medium | Passed | 2 check(s) passed |  |
| Ensure root user umask is configured `5.4.2.6` | Medium | Passed | 2 check(s) passed |  |
| Ensure system accounts do not have a valid login shell `5.4.2.7` | Medium | Passed | 2 check(s) passed |  |
| Ensure default user shell timeout is configured `5.4.3.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure default user umask is configured `5.4.3.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure AIDE is installed `6.1.1` | Medium | Passed | 1 check(s) passed |  |
| Ensure filesystem integrity is regularly checked `6.1.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure cryptographic mechanisms are used to protect the integrity of audit tools `6.1.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure systemd-journal-remote is installed `6.2.2.1.1` | Medium | Passed | 1 check(s) passed |  |
| CIS 6.2.2.1.2 `6.2.2.1.2` | Medium | Skipped | Switched off in the hardening profile under EX-008: No remote journal destination in the image, so the audit does not check it |  |
| CIS 6.2.2.1.3 `6.2.2.1.3` | Medium | Skipped | Switched off in the hardening profile under EX-008: No remote journal destination in the image, so the audit does not check it |  |
| Ensure systemd-journal-remote service is not in use `6.2.2.1.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure journald ForwardToSyslog is disabled `6.2.2.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure journald Compress is configured `6.2.2.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure journald Storage is configured `6.2.2.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure access to all logfiles has been configured `6.2.4.1` | Medium | Passed | 6 check(s) passed |  |
| Ensure permissions on /etc/passwd are configured `7.1.1` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/passwd- are configured `7.1.2` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/group are configured `7.1.3` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/group- are configured `7.1.4` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/shadow are configured `7.1.5` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/shadow- are configured `7.1.6` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/gshadow are configured `7.1.7` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/gshadow- are configured `7.1.8` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/shells are configured `7.1.9` | Medium | Passed | 4 check(s) passed |  |
| Ensure permissions on /etc/security/opasswd are configured `7.1.10` | Medium | Passed | 5 check(s) passed |  |
| Ensure world writable files and directories are secured `7.1.11` | Medium | Passed | 2 check(s) passed |  |
| Ensure no files or directories without an owner and a group exist `7.1.12` | Medium | Waived: Unowned files check lists every file (false-positive, low risk) | 1 of 2 check(s) failed: Ensure no files or directories without an owner and a group exist |  |
| Ensure SUID and SGID files are reviewed `7.1.13` | Medium | Waived: SUID and SGID files (manual control) (manual, low risk) | 1 of 2 check(s) failed: Ensure SUID and SGID files are reviewed |  |
| Ensure accounts in /etc/passwd use shadowed passwords `7.2.1` | Medium | Passed | 2 check(s) passed |  |
| Ensure /etc/shadow password fields are not empty `7.2.2` | Medium | Passed | 2 check(s) passed |  |
| Ensure all groups in /etc/passwd exist in /etc/group `7.2.3` | Medium | Passed | 2 check(s) passed |  |
| Ensure no duplicate UIDs exist `7.2.4` | Medium | Passed | 2 check(s) passed |  |
| Ensure no duplicate GIDs exist `7.2.5` | Medium | Passed | 2 check(s) passed |  |
| Ensure no duplicate user names exist `7.2.6` | Medium | Passed | 2 check(s) passed |  |
| Ensure no duplicate group names exist `7.2.7` | Medium | Passed | 2 check(s) passed |  |
| Ensure local interactive user home directories are configured `7.2.8` | Medium | Passed | 6 check(s) passed |  |
| Ensure local interactive user dot files access is configured `7.2.9` | Medium | Passed | 2 check(s) passed |  |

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
| `2.1.22` (cis_audit) | Listening services (manual control) (manual, low risk) | EX-004 | 2027-05-11 | Applied | 1 |
| `4.2.1` (cis_audit) | Firewall services (manual control) (manual, low risk) | EX-009 | 2027-05-11 | Applied | 1 |
| `4.2.2` (cis_audit) | Firewall loopback traffic (manual control) (manual, low risk) | EX-010 | 2027-05-11 | Applied | 1 |
| `7.1.13` (cis_audit) | SUID and SGID files (manual control) (manual, low risk) | EX-011 | 2027-05-11 | Applied | 1 |
| `5.4.2.4` (cis_audit) | Locked root account fails the root access check (false-positive, low risk) | EX-012 | 2027-05-11 | Applied | 1 |
| `5.1.7` (cis_audit) | SSH access check cannot match sshd syntax (false-positive, low risk) | EX-013 | 2027-05-11 | Applied | 1 |
| `3.1.2` (cis_audit) | No wireless hardware fails the wireless check (false-positive, low risk) | EX-014 | 2027-05-11 | Applied | 1 |
| `7.1.12` (cis_audit) | Unowned files check lists every file (false-positive, low risk) | EX-015 | 2027-05-11 | Applied | 1 |
| `1.7.2` (cis_audit) | Login banner check expects a trailing space (false-positive, low risk) | EX-016 | 2027-05-11 | Applied | 1 |
| `1.7.5` (cis_audit) | Login banner check expects a trailing space (false-positive, low risk) | EX-016 | 2027-05-11 | Applied | 1 |
| `5.4.1.2` (cis_audit) | Level 2 minimum password age checked at Level 1 (false-positive, low risk) | EX-017 | 2027-05-11 | Applied | 1 |

## About this run

| Property | Value |
|---|---|
| commit | 0fd24d0002d5 |
| image | gitlab-runner-rhel-9 |
| run | https://github.com/libre-devops/packer-images/actions/runs/46521196007 |
| target | qemu |

---

Generated 2026-11-30T22:16:15Z by libre_devops.test_results_report. Outcomes: **Failed** and **Error** count against the verdict; Warning is a failure below the severity threshold; Waived is a failure a waiver accepts; Skipped did not run. The JSON report has every field.
