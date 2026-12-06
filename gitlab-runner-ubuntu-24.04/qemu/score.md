# CIS score of gitlab-runner-ubuntu-24.04 (qemu): Level 1 Server 88.7%, Level 2 Server 85.5%

**Passed.** 1 of 1 host passed. 402 checks ran: 338 passed, 64 warnings; 110 skipped.

## Hosts

| Host | Label | Platform | Verdict | Passed | Failed | Errors | Warnings | Waived | Skipped | Pass rate |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| test-vm | gitlab-runner-ubuntu-24.04 | Ubuntu 24.04 (x86_64) | Passed | 338 | 0 | 0 | 64 | 0 | 110 | 84.08% |

## Needs attention

Failures and errors count against the verdict; warnings are failures below the critical severity threshold.

| Host | Severity | Check | Outcome | Detail |
|---|---|---|---|---|
| test-vm | High | Set Boot Loader Password in grub2 `grub2_password` | Warning | CIS 1.4.1: Failed |
| test-vm | High | Set the UEFI Boot Loader Password `grub2_uefi_password` | Warning | CIS 1.4.1: Failed |
| test-vm | High | Install the systemd_timesyncd Service `package_timesyncd_installed` | Warning | CIS 2.3.1.1: Failed |
| test-vm | Medium | Build and Test AIDE Database `aide_build_database` | Warning | CIS 6.3.1: Failed |
| test-vm | Medium | Configure Systemd Timer Execution of AIDE `aide_periodic_checking_systemd_timer` | Warning | CIS 6.3.2: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Minimum Digit Characters `accounts_password_pam_dcredit` | Warning | CIS 5.3.3.2.3: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Prevent the Use of Dictionary Words `accounts_password_pam_dictcheck` | Warning | CIS 5.3.3.2.6: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Minimum Different Characters `accounts_password_pam_difok` | Warning | CIS 5.3.3.2.1: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Enforce for root User `accounts_password_pam_enforce_root` | Warning | CIS 5.3.3.2.8: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Enforcing `accounts_password_pam_enforcing` | Warning | CIS 5.3.3.2.7: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Minimum Lowercase Characters `accounts_password_pam_lcredit` | Warning | CIS 5.3.3.2.3: Failed |
| test-vm | Medium | Set Password Maximum Consecutive Repeating Characters `accounts_password_pam_maxrepeat` | Warning | CIS 5.3.3.2.4: Failed |
| test-vm | Medium | Limit the maximum number of sequential characters in passwords `accounts_password_pam_maxsequence` | Warning | CIS 5.3.3.2.5: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Minimum Different Categories `accounts_password_pam_minclass` | Warning | CIS 5.3.3.2.3: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Minimum Length `accounts_password_pam_minlen` | Warning | CIS 5.3.3.2.2: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Minimum Special Characters `accounts_password_pam_ocredit` | Warning | CIS 5.3.3.2.3: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Minimum Uppercase Characters `accounts_password_pam_ucredit` | Warning | CIS 5.3.3.2.3: Failed |
| test-vm | Medium | Ensure the Group Used by pam_wheel.so Module Exists on System and is Empty `ensure_pam_wheel_group_empty` | Warning | CIS 5.2.7: Failed |
| test-vm | Medium | Enforce Usage of pam_wheel with Group Parameter for su Authentication `use_pam_wheel_group_for_su` | Warning | CIS 5.2.7: Failed |
| test-vm | Medium | Ensure All User Initialization Files Have Mode 0740 Or Less Permissive `file_permission_user_init_files` | Warning | CIS 7.2.10: Failed |
| test-vm | Medium | Ensure that All Entries in The Path of Root Are Directories `root_path_all_dirs` | Warning | CIS 5.4.2.5: Failed |
| test-vm | Medium | Ensure the Default Bash Umask is Set Correctly `accounts_umask_etc_bashrc` | Warning | CIS 5.4.3.3: Failed |
| test-vm | Medium | All AppArmor Profiles are in enforce or complain mode `all_apparmor_profiles_in_enforce_complain_mode` | Warning | CIS 1.3.1.3: Failed |
| test-vm | Medium | Ensure rsyslog is Installed `package_rsyslog_installed` | Warning | CIS 6.1.3.1: Failed |
| test-vm | Medium | Enable systemd-journal-upload Service `service_systemd-journal-upload_enabled` | Warning | CIS 6.1.2.1.3: Failed |
| test-vm | Medium | Configure systemd-journal-upload TLS parameters: ServerKeyFile, ServerCertificateFile and TrustedCertificateFile `systemd_journal_upload_server_tls` | Warning | CIS 6.1.2.1.2: Failed |
| test-vm | Medium | Configure systemd-journal-upload URL `systemd_journal_upload_url` | Warning | CIS 6.1.2.1.2: Failed |
| test-vm | Medium | Enable Kernel Parameter to Use Reverse Path Filtering on all IPv4 Interfaces `sysctl_net_ipv4_conf_all_rp_filter` | Warning | CIS 3.3.7: Failed |
| test-vm | Medium | Enable Kernel Parameter to Use Reverse Path Filtering on all IPv4 Interfaces by Default `sysctl_net_ipv4_conf_default_rp_filter` | Warning | CIS 3.3.7: Failed |
| test-vm | Medium | Remove ufw Package `package_ufw_removed` | Warning | CIS 4.3.2, 4.4.1.3: Failed |
| test-vm | Medium | Ensure ufw Default Deny Firewall Policy `set_ufw_default_rule` | Warning | CIS 4.2.7: OpenSCAP could not evaluate the rule |
| test-vm | Medium | Set UFW Loopback Traffic `set_ufw_loopback_traffic` | Warning | CIS 4.2.4: OpenSCAP could not evaluate the rule |
| test-vm | Medium | Ensure ufw Firewall Rules Exist for All Open Ports `ufw_rules_for_open_ports` | Warning | CIS 4.2.6: OpenSCAP could not evaluate the rule |
| test-vm | Medium | Ensure No World-Writable Files Exist `file_permissions_unauthorized_world_writable` | Warning | CIS 7.1.11: OpenSCAP could not evaluate the rule |
| test-vm | Medium | Ensure All Files Are Owned by a Group `file_permissions_ungroupowned` | Warning | CIS 7.1.12: OpenSCAP could not evaluate the rule |
| test-vm | Medium | Ensure All Files Are Owned by a User `no_files_unowned_by_user` | Warning | CIS 7.1.12: OpenSCAP could not evaluate the rule |
| test-vm | Medium | Verify permissions of log files `permissions_local_var_log` | Warning | CIS 6.1.4.1: Failed |
| test-vm | Medium | Verify Group Who Owns Backup gshadow File `file_groupowner_backup_etc_gshadow` | Warning | CIS 7.1.8: Failed |
| test-vm | Medium | Verify User Who Owns Backup shadow File `file_groupowner_backup_etc_shadow` | Warning | CIS 7.1.6: Failed |
| test-vm | Medium | Verify Group Who Owns gshadow File `file_groupowner_etc_gshadow` | Warning | CIS 7.1.7: Failed |
| test-vm | Medium | Verify Group Who Owns shadow File `file_groupowner_etc_shadow` | Warning | CIS 7.1.5: Failed |
| test-vm | Medium | Verify ownership of log files `file_ownerships_var_log` | Warning | CIS 6.1.4.1: OpenSCAP could not evaluate the rule |
| test-vm | Medium | Verify Group Who Owns /etc/cron.allow file `file_groupowner_cron_allow` | Warning | CIS 2.4.1.8: Failed |
| test-vm | Medium | The Chronyd service is disabled `service_chronyd_disabled` | Warning | CIS 2.3.1.1: Failed |
| test-vm | Medium | Use Only Strong MACs `sshd_use_strong_macs` | Warning | CIS 5.1.15: Failed |
| test-vm | Medium | Configure AIDE to Verify the Audit Tools `aide_check_audit_tools` | Warning | CIS 6.3.3: Failed |
| test-vm | Medium | Set Root Lockout Time for Failed Password Attempts `accounts_passwords_pam_faillock_root_unlock_time` | Warning | CIS 5.3.3.1.3: Failed |
| test-vm | Medium | Set Password Minimum Age `accounts_minimum_age_login_defs` | Warning | CIS 5.4.1.2: Failed |
| test-vm | Medium | Set Existing Passwords Minimum Age `accounts_password_set_min_life_existing` | Warning | CIS 5.4.1.2: Failed |
| test-vm | Medium | Enforce all AppArmor Profiles `all_apparmor_profiles_enforced` | Warning | CIS 1.3.1.4: Failed |
| test-vm | Medium | Disable DCCP Support `kernel_module_dccp_disabled` | Warning | CIS 3.2.1: Failed |
| test-vm | Medium | Disable SCTP Support `kernel_module_sctp_disabled` | Warning | CIS 3.2.4: Failed |
| test-vm | Medium | Disable SSH Forwarding `sshd_disable_forwarding` | Warning | CIS 5.1.8: Failed |
| test-vm | Medium | Disable GSSAPI Authentication `sshd_disable_gssapi_auth` | Warning | CIS 5.1.9: Failed |
| test-vm | Medium | Ensure the default plugins for the audit dispatcher are Installed `package_audit-audispd-plugins_installed` | Warning | CIS 6.2.1.1: Failed |
| test-vm | Medium | Ensure the audit Subsystem is Installed `package_audit_installed` | Warning | CIS 6.2.1.1: Failed |
| test-vm | Low | Disable RDS Support `kernel_module_rds_disabled` | Warning | CIS 3.2.3: Failed |
| test-vm | Low | Disable TIPC Support `kernel_module_tipc_disabled` | Warning | CIS 3.2.2: Failed |
| test-vm | Low | Ensure overlayfs kernel module is not available `kernel_module_overlayfs_disabled` | Warning | CIS 1.1.1.6: Failed |
| test-vm | Low | Enable Auditing for Processes Which Start Prior to the Audit Daemon `grub2_audit_argument` | Warning | CIS 6.2.1.3: Failed |
| test-vm | Low | Extend Audit Backlog Limit for the Audit Daemon `grub2_audit_backlog_limit_argument` | Warning | CIS 6.2.1.4: Failed |
| test-vm | Info | Enable Kernel Parameter to Log Martian Packets on all IPv4 Interfaces `sysctl_net_ipv4_conf_all_log_martians` | Warning | CIS 3.3.9: Failed |
| test-vm | Info | Enable Kernel Parameter to Log Martian Packets on all IPv4 Interfaces by Default `sysctl_net_ipv4_conf_default_log_martians` | Warning | CIS 3.3.9: Failed |
| test-vm | Info | Limit Users' SSH Access `sshd_limit_user_access` | Warning | CIS 5.1.4: Failed |

## All results

### test-vm (gitlab-runner-ubuntu-24.04)

Ubuntu 24.04 (x86_64), kernel 6.8.0-155-generic.

#### CIS Ubuntu Linux 24.04 LTS Benchmark for Level 1 - Server (OpenSCAP)

| Property | Value |
|---|---|
| content | SCAP Security Guide 0.1.82 |
| profile | cis_level1_server |
| score | 88.7%, passed / (passed + failed) |

| Check | Severity | Outcome | Detail | Metrics |
|---|---|---|---|---|
| The image scores at least 85% against CIS Ubuntu Linux 24.04 LTS Benchmark for Level 1 - Server `score` | Critical | Passed | 321 of 362 rules passed: 88.7%, counting rules with an exception as failed | rules_failed=41, rules_passed=321, score_percent=88.7 |
| Package "prelink" Must not be Installed `package_prelink_removed` | Medium | Passed | CIS 1.5.4: Passed |  |
| Install AIDE `package_aide_installed` | Medium | Passed | CIS 6.3.1: Passed |  |
| Build and Test AIDE Database `aide_build_database` | Medium | Warning | CIS 6.3.1: Failed |  |
| Configure Systemd Timer Execution of AIDE `aide_periodic_checking_systemd_timer` | Medium | Warning | CIS 6.3.2: Failed |  |
| Ensure /dev/shm is configured `partition_for_dev_shm` | Low | Passed | CIS 1.1.2.2.1: Passed |  |
| Ensure /tmp Located On Separate Partition `partition_for_tmp` | Low | Passed | CIS 1.1.2.1.1: Passed |  |
| Disable the GNOME3 Login User List `dconf_gnome_disable_user_list` | Medium | Skipped | CIS 1.7.3: Not applicable to this system |  |
| Disable XDMCP in GDM `gnome_gdm_disable_xdmcp` | High | Skipped | CIS 1.7.10: Not applicable to this system |  |
| Disable GNOME3 Automounting `dconf_gnome_disable_automount` | Medium | Skipped | CIS 1.7.6, 1.7.7: Not applicable to this system |  |
| Disable GNOME3 Automount Opening `dconf_gnome_disable_automount_open` | Medium | Skipped | CIS 1.7.6, 1.7.7: Not applicable to this system |  |
| Disable GNOME3 Automount running `dconf_gnome_disable_autorun` | Low | Skipped | CIS 1.7.8, 1.7.9: Not applicable to this system |  |
| Set GNOME3 Screensaver Inactivity Timeout `dconf_gnome_screensaver_idle_delay` | Medium | Skipped | CIS 1.7.4, 1.7.5: Not applicable to this system |  |
| Set GNOME3 Screensaver Lock Delay After Activation Period `dconf_gnome_screensaver_lock_delay` | Medium | Skipped | CIS 1.7.4, 1.7.5: Not applicable to this system |  |
| Enable GNOME3 Screensaver Lock After Idle Period `dconf_gnome_screensaver_lock_enabled` | Medium | Skipped | CIS 1.7.4, 1.7.5: Not applicable to this system |  |
| Install sudo Package `package_sudo_installed` | Medium | Passed | CIS 5.2.1: Passed |  |
| Ensure Only Users Logged In To Real tty Can Execute Sudo - sudo use_pty `sudo_add_use_pty` | Medium | Passed | CIS 5.2.2: Passed |  |
| Ensure Sudo Logfile Exists - sudo logfile `sudo_custom_logfile` | Low | Passed | CIS 5.2.3: Passed |  |
| Ensure Users Re-Authenticate for Privilege Escalation - sudo !authenticate `sudo_remove_no_authenticate` | Medium | Passed | CIS 5.2.5: Passed |  |
| Require Re-Authentication When Using the sudo Command `sudo_require_reauthentication` | Medium | Passed | CIS 5.2.6: Passed |  |
| Ensure Local Login Warning Banner Is Configured Properly `banner_etc_issue_cis` | Medium | Passed | CIS 1.6.2: Passed |  |
| Ensure Remote Login Warning Banner Is Configured Properly `banner_etc_issue_net_cis` | Medium | Passed | CIS 1.6.3: Passed |  |
| Ensure Message Of The Day Is Configured Properly `banner_etc_motd_cis` | Medium | Passed | CIS 1.6.1: Passed |  |
| Verify Group Ownership of System Login Banner `file_groupowner_etc_issue` | Medium | Passed | CIS 1.6.5: Passed |  |
| Verify Group Ownership of System Login Banner for Remote Connections `file_groupowner_etc_issue_net` | Medium | Passed | CIS 1.6.6: Passed |  |
| Verify Group Ownership of Message of the Day Banner `file_groupowner_etc_motd` | Medium | Passed | CIS 1.6.4: Passed |  |
| Verify ownership of System Login Banner `file_owner_etc_issue` | Medium | Passed | CIS 1.6.5: Passed |  |
| Verify ownership of System Login Banner for Remote Connections `file_owner_etc_issue_net` | Medium | Passed | CIS 1.6.6: Passed |  |
| Verify ownership of Message of the Day Banner `file_owner_etc_motd` | Medium | Passed | CIS 1.6.4: Passed |  |
| Verify permissions on System Login Banner `file_permissions_etc_issue` | Medium | Passed | CIS 1.6.5: Passed |  |
| Verify permissions on System Login Banner for Remote Connections `file_permissions_etc_issue_net` | Medium | Passed | CIS 1.6.6: Passed |  |
| Verify permissions on Message of the Day Banner `file_permissions_etc_motd` | Medium | Passed | CIS 1.6.4: Passed |  |
| Enable GNOME3 Login Warning Banner `dconf_gnome_banner_enabled` | Medium | Skipped | CIS 1.7.2: Not applicable to this system |  |
| Set the GNOME3 Login Warning Banner Text `dconf_gnome_login_banner_text` | Medium | Skipped | CIS 1.7.2: Not applicable to this system |  |
| Install pam-modules Package `package_pam_modules_installed` | Medium | Passed | CIS 5.3.1.2: Passed |  |
| Install pam_pwquality Package `package_pam_pwquality_installed` | Medium | Passed | CIS 5.3.1.3: Passed |  |
| Install pam-runtime Package `package_pam_runtime_installed` | Medium | Passed | CIS 5.3.1.1: Passed |  |
| Verify pam_unix module is activated `accounts_password_pam_unix_enabled` | Medium | Passed | CIS 5.3.2.1: Passed |  |
| Verify pam_pwhistory module is activated `accounts_password_pam_pwhistory_enabled` | Medium | Passed | CIS 5.3.2.4: Passed |  |
| Limit Password Reuse `accounts_password_pam_pwhistory_enforce_root` | Medium | Passed | CIS 5.3.3.3.2: Passed |  |
| Limit Password Reuse `accounts_password_pam_pwhistory_remember` | Medium | Passed | CIS 5.3.3.3.1: Passed |  |
| Enforce Password History with use_authtok `accounts_password_pam_pwhistory_use_authtok` | Medium | Passed | CIS 5.3.3.3.3: Passed |  |
| Require use_authtok for pam_unix.so `accounts_password_pam_unix_authtok` | Medium | Passed | CIS 5.3.3.4.4: Passed |  |
| Lock Accounts After Failed Password Attempts `accounts_passwords_pam_faillock_deny` | Medium | Passed | CIS 5.3.3.1.1: Passed |  |
| Ensure pam_faillock module is enabled `accounts_passwords_pam_faillock_enabled` | Medium | Passed | CIS 5.3.2.2: Passed |  |
| Set Lockout Time for Failed Password Attempts `accounts_passwords_pam_faillock_unlock_time` | Medium | Passed | CIS 5.3.3.1.2: Passed |  |
| Ensure PAM Enforces Password Requirements - Minimum Digit Characters `accounts_password_pam_dcredit` | Medium | Warning | CIS 5.3.3.2.3: Failed |  |
| Ensure PAM Enforces Password Requirements - Prevent the Use of Dictionary Words `accounts_password_pam_dictcheck` | Medium | Warning | CIS 5.3.3.2.6: Failed |  |
| Ensure PAM Enforces Password Requirements - Minimum Different Characters `accounts_password_pam_difok` | Medium | Warning | CIS 5.3.3.2.1: Failed |  |
| Ensure PAM Enforces Password Requirements - Enforce for root User `accounts_password_pam_enforce_root` | Medium | Warning | CIS 5.3.3.2.8: Failed |  |
| Ensure PAM Enforces Password Requirements - Enforcing `accounts_password_pam_enforcing` | Medium | Warning | CIS 5.3.3.2.7: Failed |  |
| Ensure PAM Enforces Password Requirements - Minimum Lowercase Characters `accounts_password_pam_lcredit` | Medium | Warning | CIS 5.3.3.2.3: Failed |  |
| Set Password Maximum Consecutive Repeating Characters `accounts_password_pam_maxrepeat` | Medium | Warning | CIS 5.3.3.2.4: Failed |  |
| Limit the maximum number of sequential characters in passwords `accounts_password_pam_maxsequence` | Medium | Warning | CIS 5.3.3.2.5: Failed |  |
| Ensure PAM Enforces Password Requirements - Minimum Different Categories `accounts_password_pam_minclass` | Medium | Warning | CIS 5.3.3.2.3: Failed |  |
| Ensure PAM Enforces Password Requirements - Minimum Length `accounts_password_pam_minlen` | Medium | Warning | CIS 5.3.3.2.2: Failed |  |
| Ensure PAM Enforces Password Requirements - Minimum Special Characters `accounts_password_pam_ocredit` | Medium | Warning | CIS 5.3.3.2.3: Failed |  |
| Verify pam_pwquality module is activated `accounts_password_pam_pwquality_enabled` | Medium | Passed | CIS 5.3.2.3: Passed |  |
| Ensure PAM Enforces Password Requirements - Minimum Uppercase Characters `accounts_password_pam_ucredit` | Medium | Warning | CIS 5.3.3.2.3: Failed |  |
| Set Password Hashing Algorithm in /etc/login.defs `set_password_hashing_algorithm_logindefs` | Medium | Passed | CIS 5.4.1.4: Passed |  |
| Set PAM Password Hashing Algorithm - system-auth `set_password_hashing_algorithm_systemauth` | Medium | Passed | CIS 5.3.3.4.3: Passed |  |
| Ensure All Accounts on the System Have Unique User IDs `account_unique_id` | Medium | Passed | CIS 7.2.5: Passed |  |
| Ensure All Groups on the System Have Unique Group ID `group_unique_id` | Medium | Passed | CIS 7.2.6: Passed |  |
| Ensure All Groups on the System Have Unique Group Names `group_unique_name` | Medium | Passed | CIS 7.2.8: Passed |  |
| Set Account Expiration Following Inactivity `account_disable_post_pw_expiration` | Medium | Passed | CIS 5.4.1.5: Passed |  |
| Ensure All Accounts on the System Have Unique Names `account_unique_name` | Medium | Passed | CIS 7.2.7: Passed |  |
| Ensure shadow Group is Empty `ensure_shadow_group_empty` | Medium | Passed | CIS 7.2.4: Passed |  |
| Set Password Maximum Age `accounts_maximum_age_login_defs` | Medium | Passed | CIS 5.4.1.1: Passed |  |
| Set Existing Passwords Maximum Age `accounts_password_set_max_life_existing` | Medium | Passed | CIS 5.4.1.1: Passed |  |
| Set Password Warning Age `accounts_password_warn_age_login_defs` | Medium | Passed | CIS 5.4.1.3: Passed |  |
| Set existing passwords a period of inactivity before they been locked `accounts_set_post_pw_existing` | Medium | Passed | CIS 5.4.1.5: Passed |  |
| Verify All Account Password Hashes are Shadowed `accounts_password_all_shadowed` | Medium | Passed | CIS 7.2.1: Passed |  |
| Ensure all users last password change date is in the past `accounts_password_last_change_is_in_past` | Medium | Passed | CIS 5.4.1.6: Passed |  |
| Avoid using remember in pam_unix module `accounts_password_pam_unix_no_remember` | Medium | Passed | CIS 5.3.3.4.2: Passed |  |
| All GIDs referenced in /etc/passwd must be defined in /etc/group `gid_passwd_group_same` | Low | Passed | CIS 7.2.3: Passed |  |
| Ensure There Are No Accounts With Blank or Null Passwords `no_empty_passwords_etc_shadow` | High | Passed | CIS 7.2.2: Passed |  |
| Prevent Login to Accounts With Empty Password `no_empty_passwords_unix` | High | Passed | CIS 5.3.3.4.1: Passed |  |
| Verify No .forward Files Exist `no_forward_files` | Medium | Passed | CIS 7.2.10: Passed |  |
| Verify No netrc Files Exist `no_netrc_files` | Medium | Passed | CIS 7.2.10: Passed |  |
| Verify Only Root Has UID 0 `accounts_no_uid_except_zero` | High | Passed | CIS 5.4.2.1: Passed |  |
| Verify Root Has A Primary GID 0 `accounts_root_gid_zero` | High | Passed | CIS 5.4.2.2: Passed |  |
| Ensure the Group Used by pam_wheel.so Module Exists on System and is Empty `ensure_pam_wheel_group_empty` | Medium | Warning | CIS 5.2.7: Failed |  |
| Ensure root account access is controlled `ensure_root_access_controlled` | Medium | Passed | CIS 5.4.2.4: Passed |  |
| Verify Only Group Root Has GID 0 `groups_no_zero_gid_except_root` | High | Passed | CIS 5.4.2.3: Passed |  |
| Verify Non-Interactive Accounts Are Locked `no_invalid_shell_accounts_unlocked` | Medium | Passed | CIS 5.4.2.8: Passed |  |
| Ensure that System Accounts Do Not Run a Shell Upon Login `no_shelllogin_for_systemaccounts` | Medium | Passed | CIS 5.4.2.7: Passed |  |
| Enforce Usage of pam_wheel with Group Parameter for su Authentication `use_pam_wheel_group_for_su` | Medium | Warning | CIS 5.2.7: Failed |  |
| Set Interactive Session Timeout `accounts_tmout` | Medium | Passed | CIS 5.4.3.2: Passed |  |
| User Initialization Files Must Be Group-Owned By The Primary Group `accounts_user_dot_group_ownership` | Medium | Passed | CIS 7.2.10: Passed |  |
| User Initialization Files Must Be Owned By the Primary User `accounts_user_dot_user_ownership` | Medium | Passed | CIS 7.2.10: Passed |  |
| All Interactive Users Home Directories Must Exist `accounts_user_interactive_home_directory_exists` | Medium | Passed | CIS 7.2.9: Passed |  |
| All Interactive User Home Directories Must Be Group-Owned By The Primary Group `file_groupownership_home_directories` | Medium | Passed | CIS 7.2.9: Passed |  |
| All Interactive User Home Directories Must Be Owned By The Primary User `file_ownership_home_directories` | Medium | Passed | CIS 7.2.9: Passed |  |
| Ensure User Bash History File Has Correct Permissions `file_permission_user_bash_history` | Medium | Passed | CIS 7.2.10: Passed |  |
| Ensure All User Initialization Files Have Mode 0740 Or Less Permissive `file_permission_user_init_files` | Medium | Warning | CIS 7.2.10: Failed |  |
| All Interactive User Home Directories Must Have mode 0750 Or Less Permissive `file_permissions_home_directories` | Medium | Passed | CIS 7.2.9: Passed |  |
| Ensure that Root's Path Does Not Include World or Group-Writable Directories `accounts_root_path_dirs_no_write` | Medium | Passed | CIS 5.4.2.5: Passed |  |
| Ensure that All Root's Path Directories Are Owned by Root `no_dirs_unowned_by_root` | Medium | Passed | CIS 5.4.2.5: Passed |  |
| Ensure that All Entries in The Path of Root Are Directories `root_path_all_dirs` | Medium | Warning | CIS 5.4.2.5: Failed |  |
| Ensure that Root's Path Does Not Include Relative Paths or Null Directories `root_path_no_dot` | Info | Passed | CIS 5.4.2.5: Passed |  |
| Ensure the Default Bash Umask is Set Correctly `accounts_umask_etc_bashrc` | Medium | Warning | CIS 5.4.3.3: Failed |  |
| Ensure the Default Umask is Set Correctly in login.defs `accounts_umask_etc_login_defs` | Medium | Passed | CIS 5.4.3.3: Passed |  |
| Ensure the Default Umask is Set Correctly in /etc/profile `accounts_umask_etc_profile` | Medium | Passed | CIS 5.4.3.3: Passed |  |
| Ensure the Root Bash Umask is Set Correctly `accounts_umask_root` | Medium | Passed | CIS 5.4.2.6: Passed |  |
| Ensure AppArmor Utils is installed `package_apparmor-utils_installed` | Medium | Passed | CIS 1.3.1.1: Passed |  |
| Ensure AppArmor is installed `package_apparmor_installed` | Medium | Passed | CIS 1.3.1.1: Passed |  |
| All AppArmor Profiles are in enforce or complain mode `all_apparmor_profiles_in_enforce_complain_mode` | Medium | Warning | CIS 1.3.1.3: Failed |  |
| Ensure AppArmor is enabled in the bootloader configuration `grub2_enable_apparmor` | Medium | Passed | CIS 1.3.1.2: Passed |  |
| Verify /boot/grub/grub.cfg User Ownership `file_owner_grub2_cfg` | Medium | Passed | CIS 1.4.2: Passed |  |
| Verify /boot/grub/grub.cfg Permissions `file_permissions_grub2_cfg` | Medium | Passed | CIS 1.4.2: Passed |  |
| Set Boot Loader Password in grub2 `grub2_password` | High | Warning | CIS 1.4.1: Failed |  |
| Set the UEFI Boot Loader Password `grub2_uefi_password` | High | Warning | CIS 1.4.1: Failed |  |
| Ensure rsyslog is Installed `package_rsyslog_installed` | Medium | Warning | CIS 6.1.3.1: Failed |  |
| Enable rsyslog Service `service_rsyslog_enabled` | Medium | Skipped | CIS 6.1.3.2: Not applicable to this system |  |
| Ensure One Logging Service Is In Use `logging_services_active` | Medium | Passed | CIS 6.1.1.4: Passed |  |
| Ensure rsyslog Default File Permissions Configured `rsyslog_filecreatemode` | Medium | Skipped | CIS 6.1.3.4: Not applicable to this system |  |
| Install systemd-journal-remote Package `package_systemd-journal-remote_installed` | Medium | Passed | CIS 6.1.2.1.1: Passed |  |
| Enable systemd-journal-upload Service `service_systemd-journal-upload_enabled` | Medium | Warning | CIS 6.1.2.1.3: Failed |  |
| Enable systemd-journald Service `service_systemd-journald_enabled` | Medium | Passed | CIS 6.1.1.1: Passed |  |
| Ensure journald is configured to compress large log files `journald_compress` | Medium | Passed | CIS 6.1.2.3: Passed |  |
| Ensure journald ForwardToSyslog is disabled `journald_disable_forward_to_syslog` | Medium | Passed | CIS 6.1.2.2: Passed |  |
| Ensure journald is configured to send logs to rsyslog `journald_forward_to_syslog` | Medium | Skipped | CIS 6.1.3.3: Not applicable to this system |  |
| Ensure journald is configured to write log files to persistent disk `journald_storage` | Medium | Passed | CIS 6.1.2.4: Passed |  |
| Disable systemd-journal-remote Socket `socket_systemd-journal-remote_disabled` | Medium | Passed | CIS 6.1.2.1.4: Passed |  |
| Configure systemd-journal-upload TLS parameters: ServerKeyFile, ServerCertificateFile and TrustedCertificateFile `systemd_journal_upload_server_tls` | Medium | Warning | CIS 6.1.2.1.2: Failed |  |
| Configure systemd-journal-upload URL `systemd_journal_upload_url` | Medium | Warning | CIS 6.1.2.1.2: Failed |  |
| Ensure rsyslog Does Not Accept Remote Messages Unless Acting As Log Server `rsyslog_nolisten` | Medium | Skipped | CIS 6.1.3.7: Not applicable to this system |  |
| Ensure Only One Firewall Service is Active `firewall_single_service_active` | Medium | Passed | CIS 4.1.1: Passed |  |
| Install iptables-persistent Package `package_iptables-persistent_installed` | Medium | Passed | CIS 4.4.1.1: Passed |  |
| Install iptables Package `package_iptables_installed` | Medium | Skipped | CIS 4.4.1.1: Not applicable to this system |  |
| Remove iptables-persistent Package `package_iptables-persistent_removed` | Medium | Passed | CIS 4.2.2: Passed |  |
| Set Default ip6tables Policy for Incoming Packets `set_ip6tables_default_rule` | Medium | Skipped | CIS 4.4.3.1: Not applicable to this system |  |
| Set configuration for IPv6 loopback traffic `set_ipv6_loopback_traffic` | Medium | Skipped | CIS 4.4.3.2: Not applicable to this system |  |
| Set configuration for loopback traffic `set_loopback_traffic` | Medium | Skipped | CIS 4.4.2.2: Not applicable to this system |  |
| Ensure ip6tables Firewall Rules Exist for All Open Ports `ip6tables_rules_for_open_ports` | Medium | Skipped | CIS 4.4.3.4: Not applicable to this system |  |
| Ensure iptables Firewall Rules Exist for All Open Ports `iptables_rules_for_open_ports` | Medium | Skipped | CIS 4.4.2.4: Not applicable to this system |  |
| Set Default iptables Policy for Incoming Packets `set_iptables_default_rule` | Medium | Skipped | CIS 4.4.2.1: Not applicable to this system |  |
| Configure Accepting Router Advertisements on All IPv6 Interfaces `sysctl_net_ipv6_conf_all_accept_ra` | Medium | Passed | CIS 3.3.11: Passed |  |
| Disable Accepting ICMP Redirects for All IPv6 Interfaces `sysctl_net_ipv6_conf_all_accept_redirects` | Medium | Passed | CIS 3.3.5: Passed |  |
| Disable Kernel Parameter for Accepting Source-Routed Packets on all IPv6 Interfaces `sysctl_net_ipv6_conf_all_accept_source_route` | Medium | Passed | CIS 3.3.8: Passed |  |
| Disable Kernel Parameter for IPv6 Forwarding `sysctl_net_ipv6_conf_all_forwarding` | Medium | Passed | CIS 3.3.1: Passed |  |
| Disable Accepting Router Advertisements on all IPv6 Interfaces by Default `sysctl_net_ipv6_conf_default_accept_ra` | Medium | Passed | CIS 3.3.11: Passed |  |
| Disable Kernel Parameter for Accepting ICMP Redirects by Default on IPv6 Interfaces `sysctl_net_ipv6_conf_default_accept_redirects` | Medium | Passed | CIS 3.3.5: Passed |  |
| Disable Kernel Parameter for Accepting Source-Routed Packets on IPv6 Interfaces by Default `sysctl_net_ipv6_conf_default_accept_source_route` | Medium | Passed | CIS 3.3.8: Passed |  |
| Disable Accepting ICMP Redirects for All IPv4 Interfaces `sysctl_net_ipv4_conf_all_accept_redirects` | Medium | Passed | CIS 3.3.5: Passed |  |
| Disable Kernel Parameter for Accepting Source-Routed Packets on all IPv4 Interfaces `sysctl_net_ipv4_conf_all_accept_source_route` | Medium | Passed | CIS 3.3.8: Passed |  |
| Enable Kernel Parameter to Log Martian Packets on all IPv4 Interfaces `sysctl_net_ipv4_conf_all_log_martians` | Info | Warning | CIS 3.3.9: Failed |  |
| Enable Kernel Parameter to Use Reverse Path Filtering on all IPv4 Interfaces `sysctl_net_ipv4_conf_all_rp_filter` | Medium | Warning | CIS 3.3.7: Failed |  |
| Disable Kernel Parameter for Accepting Secure ICMP Redirects on all IPv4 Interfaces `sysctl_net_ipv4_conf_all_secure_redirects` | Medium | Passed | CIS 3.3.6: Passed |  |
| Disable Kernel Parameter for Accepting ICMP Redirects by Default on IPv4 Interfaces `sysctl_net_ipv4_conf_default_accept_redirects` | Medium | Passed | CIS 3.3.5: Passed |  |
| Disable Kernel Parameter for Accepting Source-Routed Packets on IPv4 Interfaces by Default `sysctl_net_ipv4_conf_default_accept_source_route` | Medium | Passed | CIS 3.3.8: Passed |  |
| Enable Kernel Parameter to Log Martian Packets on all IPv4 Interfaces by Default `sysctl_net_ipv4_conf_default_log_martians` | Info | Warning | CIS 3.3.9: Failed |  |
| Enable Kernel Parameter to Use Reverse Path Filtering on all IPv4 Interfaces by Default `sysctl_net_ipv4_conf_default_rp_filter` | Medium | Warning | CIS 3.3.7: Failed |  |
| Configure Kernel Parameter for Accepting Secure Redirects By Default `sysctl_net_ipv4_conf_default_secure_redirects` | Medium | Passed | CIS 3.3.6: Passed |  |
| Enable Kernel Parameter to Ignore ICMP Broadcast Echo Requests on IPv4 Interfaces `sysctl_net_ipv4_icmp_echo_ignore_broadcasts` | Medium | Passed | CIS 3.3.4: Passed |  |
| Enable Kernel Parameter to Ignore Bogus ICMP Error Responses on IPv4 Interfaces `sysctl_net_ipv4_icmp_ignore_bogus_error_responses` | Info | Passed | CIS 3.3.3: Passed |  |
| Enable Kernel Parameter to Use TCP Syncookies on Network Interfaces `sysctl_net_ipv4_tcp_syncookies` | Medium | Passed | CIS 3.3.10: Passed |  |
| Disable Kernel Parameter for Sending ICMP Redirects on all IPv4 Interfaces `sysctl_net_ipv4_conf_all_send_redirects` | Medium | Passed | CIS 3.3.2: Passed |  |
| Disable Kernel Parameter for Sending ICMP Redirects on all IPv4 Interfaces by Default `sysctl_net_ipv4_conf_default_send_redirects` | Medium | Passed | CIS 3.3.2: Passed |  |
| Disable Kernel Parameter for IP Forwarding on IPv4 Interfaces `sysctl_net_ipv4_ip_forward` | Medium | Passed | CIS 3.3.1: Passed |  |
| Install nftables Package `package_nftables_installed` | Medium | Skipped | CIS 4.3.1: Not applicable to this system |  |
| Verify nftables Service is Enabled `service_nftables_enabled` | Medium | Skipped | CIS 4.3.9: Not applicable to this system |  |
| Verify nftables Service is Disabled `service_nftables_disabled` | Medium | Skipped | CIS 4.4.1.2: Not applicable to this system |  |
| Ensure nftables Default Deny Firewall Policy `nftables_ensure_default_deny_policy` | Medium | Skipped | CIS 4.3.8: Not applicable to this system |  |
| Ensure nftables Rules are Permanent `nftables_rules_permanent` | Medium | Skipped | CIS 4.3.10: Not applicable to this system |  |
| Ensure Base Chains Exist for Nftables `set_nftables_base_chain` | Medium | Skipped | CIS 4.3.5: Not applicable to this system |  |
| Set nftables Configuration for Loopback Traffic `set_nftables_loopback_traffic` | Medium | Skipped | CIS 4.3.6: Not applicable to this system |  |
| Ensure a Table Exists for Nftables `set_nftables_table` | Medium | Skipped | CIS 4.3.4: Not applicable to this system |  |
| Install ufw Package `package_ufw_installed` | Medium | Passed | CIS 4.2.1: Passed |  |
| Remove ufw Package `package_ufw_removed` | Medium | Warning | CIS 4.3.2, 4.4.1.3: Failed |  |
| Verify ufw Enabled `service_ufw_enabled` | Medium | Passed | CIS 4.2.3: Passed |  |
| Verify ufw Active `check_ufw_active` | Medium | Passed | CIS 4.2.3: Passed |  |
| Ensure ufw Default Deny Firewall Policy `set_ufw_default_rule` | Medium | Warning | CIS 4.2.7: OpenSCAP could not evaluate the rule |  |
| Set UFW Loopback Traffic `set_ufw_loopback_traffic` | Medium | Warning | CIS 4.2.4: OpenSCAP could not evaluate the rule |  |
| Ensure ufw Firewall Rules Exist for All Open Ports `ufw_rules_for_open_ports` | Medium | Warning | CIS 4.2.6: OpenSCAP could not evaluate the rule |  |
| Disable Bluetooth Service `service_bluetooth_disabled` | Medium | Passed | CIS 3.1.3: Passed |  |
| Deactivate Wireless Network Interfaces `wireless_disable_interfaces` | Medium | Passed | CIS 3.1.2: Passed |  |
| Ensure No World-Writable Files Exist `file_permissions_unauthorized_world_writable` | Medium | Warning | CIS 7.1.11: OpenSCAP could not evaluate the rule |  |
| Ensure All Files Are Owned by a Group `file_permissions_ungroupowned` | Medium | Warning | CIS 7.1.12: OpenSCAP could not evaluate the rule |  |
| Ensure All Files Are Owned by a User `no_files_unowned_by_user` | Medium | Warning | CIS 7.1.12: OpenSCAP could not evaluate the rule |  |
| Verify permissions of log files `permissions_local_var_log` | Medium | Warning | CIS 6.1.4.1: Failed |  |
| Verify Group Who Owns Backup group File `file_groupowner_backup_etc_group` | Medium | Passed | CIS 7.1.4: Passed |  |
| Verify Group Who Owns Backup gshadow File `file_groupowner_backup_etc_gshadow` | Medium | Warning | CIS 7.1.8: Failed |  |
| Verify Group Who Owns Backup passwd File `file_groupowner_backup_etc_passwd` | Medium | Passed | CIS 7.1.2: Passed |  |
| Verify User Who Owns Backup shadow File `file_groupowner_backup_etc_shadow` | Medium | Warning | CIS 7.1.6: Failed |  |
| Verify Group Who Owns group File `file_groupowner_etc_group` | Medium | Passed | CIS 7.1.3: Passed |  |
| Verify Group Who Owns gshadow File `file_groupowner_etc_gshadow` | Medium | Warning | CIS 7.1.7: Failed |  |
| Verify Group Who Owns passwd File `file_groupowner_etc_passwd` | Medium | Passed | CIS 7.1.1: Passed |  |
| Verify Group Who Owns /etc/security/opasswd File `file_groupowner_etc_security_opasswd` | Medium | Passed | CIS 7.1.10: Passed |  |
| Verify Group Who Owns /etc/security/opasswd.old File `file_groupowner_etc_security_opasswd_old` | Medium | Passed | CIS 7.1.10: Passed |  |
| Verify Group Who Owns shadow File `file_groupowner_etc_shadow` | Medium | Warning | CIS 7.1.5: Failed |  |
| Verify Group Who Owns /etc/shells File `file_groupowner_etc_shells` | Medium | Passed | CIS 7.1.9: Passed |  |
| Verify User Who Owns Backup group File `file_owner_backup_etc_group` | Medium | Passed | CIS 7.1.4: Passed |  |
| Verify User Who Owns Backup gshadow File `file_owner_backup_etc_gshadow` | Medium | Passed | CIS 7.1.8: Passed |  |
| Verify User Who Owns Backup passwd File `file_owner_backup_etc_passwd` | Medium | Passed | CIS 7.1.2: Passed |  |
| Verify Group Who Owns Backup shadow File `file_owner_backup_etc_shadow` | Medium | Passed | CIS 7.1.6: Passed |  |
| Verify User Who Owns group File `file_owner_etc_group` | Medium | Passed | CIS 7.1.3: Passed |  |
| Verify User Who Owns gshadow File `file_owner_etc_gshadow` | Medium | Passed | CIS 7.1.7: Passed |  |
| Verify User Who Owns passwd File `file_owner_etc_passwd` | Medium | Passed | CIS 7.1.1: Passed |  |
| Verify User Who Owns /etc/security/opasswd File `file_owner_etc_security_opasswd` | Medium | Passed | CIS 7.1.10: Passed |  |
| Verify User Who Owns /etc/security/opasswd.old File `file_owner_etc_security_opasswd_old` | Medium | Passed | CIS 7.1.10: Passed |  |
| Verify User Who Owns shadow File `file_owner_etc_shadow` | Medium | Passed | CIS 7.1.5: Passed |  |
| Verify Who Owns /etc/shells File `file_owner_etc_shells` | Medium | Passed | CIS 7.1.9: Passed |  |
| Verify Permissions on Backup group File `file_permissions_backup_etc_group` | Medium | Passed | CIS 7.1.4: Passed |  |
| Verify Permissions on Backup gshadow File `file_permissions_backup_etc_gshadow` | Medium | Passed | CIS 7.1.8: Passed |  |
| Verify Permissions on Backup passwd File `file_permissions_backup_etc_passwd` | Medium | Passed | CIS 7.1.2: Passed |  |
| Verify Permissions on Backup shadow File `file_permissions_backup_etc_shadow` | Medium | Passed | CIS 7.1.6: Passed |  |
| Verify Permissions on group File `file_permissions_etc_group` | Medium | Passed | CIS 7.1.3: Passed |  |
| Verify Permissions on gshadow File `file_permissions_etc_gshadow` | Medium | Passed | CIS 7.1.7: Passed |  |
| Verify Permissions on passwd File `file_permissions_etc_passwd` | Medium | Passed | CIS 7.1.1: Passed |  |
| Verify Permissions on /etc/security/opasswd File `file_permissions_etc_security_opasswd` | Medium | Passed | CIS 7.1.10: Passed |  |
| Verify Permissions on /etc/security/opasswd.old File `file_permissions_etc_security_opasswd_old` | Medium | Passed | CIS 7.1.10: Passed |  |
| Verify Permissions on shadow File `file_permissions_etc_shadow` | Medium | Passed | CIS 7.1.5: Passed |  |
| Verify Permissions on /etc/shells File `file_permissions_etc_shells` | Medium | Passed | CIS 7.1.9: Passed |  |
| Verify Group Who Owns /var/log/auth.log File `file_groupowner_var_log_auth` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Group Who Owns /var/log/cloud-init.log* File `file_groupowner_var_log_cloud_init` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Group Who Owns /var/log/*.journal(~) File `file_groupowner_var_log_journal` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Group Who Owns /var/log/lastlog File `file_groupowner_var_log_lastlog` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Group Who Owns /var/log/localmessages* File `file_groupowner_var_log_localmessages` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Group Who Owns /var/log/messages File `file_groupowner_var_log_messages` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Group Who Owns /var/log/secure File `file_groupowner_var_log_secure` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Group Who Owns /var/log/syslog File `file_groupowner_var_log_syslog` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Group Who Owns /var/log/waagent.log File `file_groupowner_var_log_waagent` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Group Who Owns /var/log/(b\|w)tmp(.*\|-*) File `file_groupowner_var_log_wbtmp` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify ownership of log files `file_groupownerships_var_log` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Groupownership of Files in /var/log/apt `file_groupownerships_var_log_apt` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Groupownership of Files in /var/log/gdm `file_groupownerships_var_log_gdm` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Groupownership of Files in /var/log/gdm3 `file_groupownerships_var_log_gdm3` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Groupownership of Files in /var/log/landscape `file_groupownerships_var_log_landscape` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Grouponwership of Files in /var/log/sssd `file_groupownerships_var_log_sssd` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify User Who Owns /var/log/auth.log File `file_owner_var_log_auth` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify User Who Owns /var/log/cloud-init.log File `file_owner_var_log_cloud_init` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify User Who Owns /var/log/*.journal(~) Files `file_owner_var_log_journal` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify User Who Owns /var/log/lastlog File `file_owner_var_log_lastlog` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify User Who Owns /var/log/localmessages File `file_owner_var_log_localmessages` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify User Who Owns /var/log/messages File `file_owner_var_log_messages` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify User Who Owns /var/log/secure File `file_owner_var_log_secure` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify User Who Owns /var/log/syslog File `file_owner_var_log_syslog` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify User Who Owns /var/log/waagent.log File `file_owner_var_log_waagent` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify User Who Owns /var/log/(b\|w)tmp(.*\|-*) File `file_owner_var_log_wbtmp` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify ownership of log files `file_ownerships_var_log` | Medium | Warning | CIS 6.1.4.1: OpenSCAP could not evaluate the rule |  |
| Verify Ownership of Files in /var/log/apt `file_ownerships_var_log_apt` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Ownership of Files in /var/log/gdm `file_ownerships_var_log_gdm` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Ownership of Files in /var/log/gdm3 `file_ownerships_var_log_gdm3` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Ownership of Files in /var/log/landscape `file_ownerships_var_log_landscape` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Ownership of Files in /var/log/sssd `file_ownerships_var_log_sssd` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Permissions on files in the /var/log/apt/.* directory `file_permissions_var_log_apt` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Permissions on /var/log/auth.log File `file_permissions_var_log_auth` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Permissions on /var/log/cloud-init.log(.*) Files `file_permissions_var_log_cloud-init` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Permissions of Files in /var/log/gdm `file_permissions_var_log_gdm` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Permissions of Files in /var/log/gdm3 `file_permissions_var_log_gdm3` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Permissions on /var/log/lastlog(.*) Files `file_permissions_var_log_lastlog` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Permissions on /var/log/localmessages(.*) Files `file_permissions_var_log_localmessages` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Permissions on /var/log/messages File `file_permissions_var_log_messages` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Permissions on /var/log/secure File `file_permissions_var_log_secure` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Permissions of Files in /var/log/sssd `file_permissions_var_log_sssd` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Permissions on /var/log/syslog File `file_permissions_var_log_syslog` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Permissions on /var/log/waagent.log(.*) Files `file_permissions_var_log_waagent` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Verify Permissions on /var/log/wtmp(.*) Files `file_permissions_var_log_wbtmp` | Medium | Passed | CIS 6.1.4.1: Passed |  |
| Remove autofs Package `package_autofs_removed` | Low | Passed | CIS 2.1.1: Passed |  |
| Disable the Automounter `service_autofs_disabled` | Medium | Skipped | CIS 2.1.1: Not applicable to this system |  |
| Disable Mounting of cramfs `kernel_module_cramfs_disabled` | Low | Passed | CIS 1.1.1.1: Passed |  |
| Disable Mounting of freevxfs `kernel_module_freevxfs_disabled` | Low | Passed | CIS 1.1.1.2: Passed |  |
| Disable Mounting of hfs `kernel_module_hfs_disabled` | Low | Passed | CIS 1.1.1.3: Passed |  |
| Disable Mounting of hfsplus `kernel_module_hfsplus_disabled` | Low | Passed | CIS 1.1.1.4: Passed |  |
| Disable Mounting of jffs2 `kernel_module_jffs2_disabled` | Low | Passed | CIS 1.1.1.5: Passed |  |
| Disable Modprobe Loading of USB Storage Driver `kernel_module_usb-storage_disabled` | Medium | Passed | CIS 1.1.1.9: Passed |  |
| Add nodev Option to /dev/shm `mount_option_dev_shm_nodev` | Medium | Passed | CIS 1.1.2.2.2: Passed |  |
| Add noexec Option to /dev/shm `mount_option_dev_shm_noexec` | Medium | Passed | CIS 1.1.2.2.4: Passed |  |
| Add nosuid Option to /dev/shm `mount_option_dev_shm_nosuid` | Medium | Passed | CIS 1.1.2.2.3: Passed |  |
| Add nodev Option to /home `mount_option_home_nodev` | Info | Passed | CIS 1.1.2.3.2: Passed |  |
| Add nosuid Option to /home `mount_option_home_nosuid` | Medium | Passed | CIS 1.1.2.3.3: Passed |  |
| Add nodev Option to /tmp `mount_option_tmp_nodev` | Medium | Passed | CIS 1.1.2.1.2: Passed |  |
| Add noexec Option to /tmp `mount_option_tmp_noexec` | Medium | Passed | CIS 1.1.2.1.4: Passed |  |
| Add nosuid Option to /tmp `mount_option_tmp_nosuid` | Medium | Passed | CIS 1.1.2.1.3: Passed |  |
| Add nodev Option to /var/log/audit `mount_option_var_log_audit_nodev` | Medium | Passed | CIS 1.1.2.7.2: Passed |  |
| Add noexec Option to /var/log/audit `mount_option_var_log_audit_noexec` | Medium | Passed | CIS 1.1.2.7.4: Passed |  |
| Add nosuid Option to /var/log/audit `mount_option_var_log_audit_nosuid` | Medium | Passed | CIS 1.1.2.7.3: Passed |  |
| Add nodev Option to /var/log `mount_option_var_log_nodev` | Medium | Passed | CIS 1.1.2.6.2: Passed |  |
| Add noexec Option to /var/log `mount_option_var_log_noexec` | Medium | Passed | CIS 1.1.2.6.4: Passed |  |
| Add nosuid Option to /var/log `mount_option_var_log_nosuid` | Medium | Passed | CIS 1.1.2.6.3: Passed |  |
| Add nodev Option to /var `mount_option_var_nodev` | Medium | Passed | CIS 1.1.2.4.2: Passed |  |
| Add nosuid Option to /var `mount_option_var_nosuid` | Medium | Passed | CIS 1.1.2.4.3: Passed |  |
| Add nodev Option to /var/tmp `mount_option_var_tmp_nodev` | Medium | Passed | CIS 1.1.2.5.2: Passed |  |
| Add noexec Option to /var/tmp `mount_option_var_tmp_noexec` | Medium | Passed | CIS 1.1.2.5.4: Passed |  |
| Add nosuid Option to /var/tmp `mount_option_var_tmp_nosuid` | Medium | Passed | CIS 1.1.2.5.3: Passed |  |
| Restrict usage of ptrace to descendant processes `sysctl_kernel_yama_ptrace_scope` | Medium | Passed | CIS 1.5.2: Passed |  |
| Disable Core Dumps for All Users `disable_users_coredumps` | Medium | Passed | CIS 1.5.3: Passed |  |
| Disable Core Dumps for SUID programs `sysctl_fs_suid_dumpable` | Medium | Passed | CIS 1.5.3: Passed |  |
| Enable Randomized Layout of Virtual Address Space `sysctl_kernel_randomize_va_space` | Medium | Passed | CIS 1.5.1: Passed |  |
| Disable Apport Service `service_apport_disabled` | Info | Skipped | CIS 1.5.5: Not applicable to this system |  |
| Uninstall avahi Server Package `package_avahi_removed` | Medium | Passed | CIS 2.1.2: Passed |  |
| Disable Avahi Server Software `service_avahi-daemon_disabled` | Medium | Skipped | CIS 2.1.2: Not applicable to this system |  |
| Install the cron service `package_cron_installed` | Medium | Passed | CIS 2.4.1.1: Passed |  |
| Enable cron Service `service_cron_enabled` | Medium | Passed | CIS 2.4.1.1: Passed |  |
| Verify Group Who Owns cron.d `file_groupowner_cron_d` | Medium | Passed | CIS 2.4.1.7: Passed |  |
| Verify Group Who Owns cron.daily `file_groupowner_cron_daily` | Medium | Passed | CIS 2.4.1.4: Passed |  |
| Verify Group Who Owns cron.hourly `file_groupowner_cron_hourly` | Medium | Passed | CIS 2.4.1.3: Passed |  |
| Verify Group Who Owns cron.monthly `file_groupowner_cron_monthly` | Medium | Passed | CIS 2.4.1.6: Passed |  |
| Verify Group Who Owns cron.weekly `file_groupowner_cron_weekly` | Medium | Passed | CIS 2.4.1.5: Passed |  |
| Verify Group Who Owns Crontab `file_groupowner_crontab` | Medium | Passed | CIS 2.4.1.2: Passed |  |
| Verify Owner on cron.d `file_owner_cron_d` | Medium | Passed | CIS 2.4.1.7: Passed |  |
| Verify Owner on cron.daily `file_owner_cron_daily` | Medium | Passed | CIS 2.4.1.4: Passed |  |
| Verify Owner on cron.hourly `file_owner_cron_hourly` | Medium | Passed | CIS 2.4.1.3: Passed |  |
| Verify Owner on cron.monthly `file_owner_cron_monthly` | Medium | Passed | CIS 2.4.1.6: Passed |  |
| Verify Owner on cron.weekly `file_owner_cron_weekly` | Medium | Passed | CIS 2.4.1.5: Passed |  |
| Verify Owner on crontab `file_owner_crontab` | Medium | Passed | CIS 2.4.1.2: Passed |  |
| Verify Permissions on cron.d `file_permissions_cron_d` | Medium | Passed | CIS 2.4.1.7: Passed |  |
| Verify Permissions on cron.daily `file_permissions_cron_daily` | Medium | Passed | CIS 2.4.1.4: Passed |  |
| Verify Permissions on cron.hourly `file_permissions_cron_hourly` | Medium | Passed | CIS 2.4.1.3: Passed |  |
| Verify Permissions on cron.monthly `file_permissions_cron_monthly` | Medium | Passed | CIS 2.4.1.6: Passed |  |
| Verify Permissions on cron.weekly `file_permissions_cron_weekly` | Medium | Passed | CIS 2.4.1.5: Passed |  |
| Verify Permissions on crontab `file_permissions_crontab` | Medium | Passed | CIS 2.4.1.2: Passed |  |
| Ensure that /etc/at.allow exists `file_at_allow_exists` | Medium | Passed | CIS 2.4.2.1: Passed |  |
| Ensure that /etc/cron.allow exists `file_cron_allow_exists` | Medium | Passed | CIS 2.4.1.8: Passed |  |
| Ensure that /etc/cron.deny does not exist `file_cron_deny_not_exist` | Medium | Passed | CIS 2.4.1.8: Passed |  |
| Verify Group Who Owns /etc/at.allow file `file_groupowner_at_allow` | Medium | Passed | CIS 2.4.2.1: Passed |  |
| Verify Group Who Owns /etc/at.deny file `file_groupowner_at_deny` | Medium | Passed | CIS 2.4.2.1: Passed |  |
| Verify Group Who Owns /etc/cron.allow file `file_groupowner_cron_allow` | Medium | Warning | CIS 2.4.1.8: Failed |  |
| Verify User Who Owns /etc/at.allow file `file_owner_at_allow` | Medium | Passed | CIS 2.4.2.1: Passed |  |
| Verify User Who Owns /etc/at.deny file `file_owner_at_deny` | Medium | Passed | CIS 2.4.2.1: Passed |  |
| Verify User Who Owns /etc/cron.allow file `file_owner_cron_allow` | Medium | Passed | CIS 2.4.1.8: Passed |  |
| Verify Permissions on /etc/at.allow file `file_permissions_at_allow` | Medium | Passed | CIS 2.4.2.1: Passed |  |
| Verify Permissions on /etc/at.deny file `file_permissions_at_deny` | Medium | Passed | CIS 2.4.2.1: Passed |  |
| Verify Permissions on /etc/cron.allow file `file_permissions_cron_allow` | Medium | Passed | CIS 2.4.1.8: Passed |  |
| Uninstall the nis package `package_nis_removed` | Low | Passed | CIS 2.2.1: Passed |  |
| Uninstall DHCP Server Package `package_dhcp_removed` | Medium | Passed | CIS 2.1.3: Passed |  |
| Disable DHCPD6 Service `service_dhcpd6_disabled` | Medium | Passed | CIS 2.1.3: Passed |  |
| Disable DHCP Service `service_dhcpd_disabled` | Medium | Passed | CIS 2.1.3: Passed |  |
| Uninstall dnsmasq Package `package_dnsmasq_removed` | Low | Passed | CIS 2.1.5: Passed |  |
| Disable dnsmasq Service `service_dnsmasq_disabled` | Medium | Passed | CIS 2.1.5: Passed |  |
| Uninstall bind Package `package_bind_removed` | Low | Passed | CIS 2.1.4: Passed |  |
| Disable named Service `service_named_disabled` | Medium | Passed | CIS 2.1.4: Passed |  |
| Remove ftp Package `package_ftp_removed` | Low | Passed | CIS 2.2.6: Passed |  |
| Remove tnftp Package `package_tnftp_removed` | Low | Passed | CIS 2.2.6: Passed |  |
| Uninstall vsftpd Package `package_vsftpd_removed` | High | Passed | CIS 2.1.6: Passed |  |
| Disable vsftpd Service `service_vsftpd_disabled` | Medium | Passed | CIS 2.1.6: Passed |  |
| Uninstall apache2 Package `package_httpd_removed` | Info | Passed | CIS 2.1.18: Passed |  |
| Disable apache2 Service `service_httpd_disabled` | Info | Passed | CIS 2.1.18: Passed |  |
| Uninstall nginx Package `package_nginx_removed` | Info | Passed | CIS 2.1.18: Passed |  |
| Disable nginx Service `service_nginx_disabled` | Info | Passed | CIS 2.1.18: Passed |  |
| Uninstall dovecot Package `package_dovecot_removed` | Info | Passed | CIS 2.1.8: Passed |  |
| Disable Dovecot Service `service_dovecot_disabled` | Info | Passed | CIS 2.1.8: Passed |  |
| Ensure LDAP client is not installed `package_openldap-clients_removed` | Low | Passed | CIS 2.2.5: Passed |  |
| Uninstall slapd Package `package_openldap-servers_removed` | Low | Passed | CIS 2.1.7: Passed |  |
| Disable LDAP Server (slapd) `service_slapd_disabled` | Medium | Passed | CIS 2.1.7: Passed |  |
| Ensure Mail Transfer Agent is not Listening on any non-loopback Address `has_nonlocal_mta` | Medium | Passed | CIS 2.1.21: Passed |  |
| Disable Postfix Network Listening `postfix_network_listening_disabled` | Medium | Skipped | CIS 2.1.21: Not applicable to this system |  |
| Uninstall nfs-kernel-server Package `package_nfs-kernel-server_removed` | Low | Passed | CIS 2.1.9: Passed |  |
| Uninstall rpcbind Package `package_rpcbind_removed` | Low | Passed | CIS 2.1.12: Passed |  |
| Disable rpcbind Service `service_rpcbind_disabled` | Low | Passed | CIS 2.1.12: Passed |  |
| Disable Network File System (nfs) `service_nfs_disabled` | Info | Passed | CIS 2.1.9: Passed |  |
| The Chrony package is installed `package_chrony_installed` | Medium | Passed | CIS 2.3.1.1: Passed |  |
| Install the systemd_timesyncd Service `package_timesyncd_installed` | High | Warning | CIS 2.3.1.1: Failed |  |
| The Chronyd service is enabled `service_chronyd_enabled` | Medium | Passed | CIS 2.3.1.1: Passed |  |
| Enable systemd_timesyncd Service `service_timesyncd_enabled` | High | Skipped | CIS 2.3.1.1: Not applicable to this system |  |
| The Chronyd service is disabled `service_chronyd_disabled` | Medium | Warning | CIS 2.3.1.1: Failed |  |
| Disable systemd_timesyncd Service `service_timesyncd_disabled` | Medium | Skipped | CIS 2.3.1.1: Not applicable to this system |  |
| Chrony Configure Pool and Server `chronyd_configure_pool_and_server` | Medium | Passed | CIS 2.3.3.1: Passed |  |
| Ensure that chronyd is running under chrony user account `chronyd_run_as_chrony_user` | Medium | Passed | CIS 2.3.3.2: Passed |  |
| Ensure a Single Time Synchronization Service is in Use `ntp_single_service_active` | Medium | Passed | CIS 2.3.1.1: Passed |  |
| Configure Systemd Timesyncd Servers `service_timesyncd_configured` | Medium | Skipped | CIS 2.3.2.1: Not applicable to this system |  |
| Uninstall rsync Package `package_rsync_removed` | Medium | Passed | CIS 2.1.13: Passed |  |
| Ensure rsyncd service is disabled `service_rsyncd_disabled` | Medium | Passed | CIS 2.1.13: Passed |  |
| Uninstall xinetd package if not used by network services `package_xinetd_removed` | Low | Passed | CIS 2.1.19: Passed |  |
| Disable xinetd Service `service_xinetd_disabled` | Medium | Passed | CIS 2.1.19: Passed |  |
| Uninstall ypserv Package `package_ypserv_removed` | High | Passed | CIS 2.1.10: Passed |  |
| Disable ypserv Service `service_ypserv_disabled` | Medium | Passed | CIS 2.1.10: Passed |  |
| Uninstall rsh Package `package_rsh_removed` | Info | Passed | CIS 2.2.2: Passed |  |
| Remove Rsh Trust Files `no_rsh_trust_files` | High | Skipped | CIS 7.2.10: Not applicable to this system |  |
| Uninstall talk Package `package_talk_removed` | Medium | Passed | CIS 2.2.3: Passed |  |
| Remove telnet Clients `package_inetutils-telnet_removed` | Low | Passed | CIS 2.2.4: Passed |  |
| Remove telnet Clients `package_telnet_removed` | Low | Passed | CIS 2.2.4: Passed |  |
| Uninstall tftpd-hpa Package `package_tftp-server_removed` | High | Passed | CIS 2.1.16: Passed |  |
| Disable tftpd-hpa Service `service_tftp_disabled` | High | Passed | CIS 2.1.16: Passed |  |
| Uninstall CUPS Package `package_cups_removed` | Info | Passed | CIS 2.1.11: Passed |  |
| Disable the CUPS Service `service_cups_disabled` | Info | Passed | CIS 2.1.11: Passed |  |
| Uninstall squid Package `package_squid_removed` | Info | Passed | CIS 2.1.17: Passed |  |
| Disable Squid `service_squid_disabled` | Info | Skipped | CIS 2.1.17: Not applicable to this system |  |
| Uninstall Samba Package `package_samba_removed` | Info | Passed | CIS 2.1.14: Passed |  |
| Disable Samba `service_smb_disabled` | Low | Passed | CIS 2.1.14: Passed |  |
| Uninstall net-snmp Package `package_net-snmp_removed` | Info | Passed | CIS 2.1.15: Passed |  |
| Disable snmpd Service `service_snmpd_disabled` | Low | Skipped | CIS 2.1.15: Not applicable to this system |  |
| Verify Group Who Owns SSH Server config file `file_groupowner_sshd_config` | Medium | Passed | CIS 5.1.1: Passed |  |
| Verify Group Who Owns SSH Server Configuration Files `file_groupowner_sshd_drop_in_config` | Medium | Passed | CIS 5.1.1: Passed |  |
| Verify Owner on SSH Server config file `file_owner_sshd_config` | Medium | Passed | CIS 5.1.1: Passed |  |
| Verify Owner on SSH Server Configuration Files `file_owner_sshd_drop_in_config` | Medium | Passed | CIS 5.1.1: Passed |  |
| Verify Permissions on SSH Server config file `file_permissions_sshd_config` | Medium | Passed | CIS 5.1.1: Passed |  |
| Verify Permissions on SSH Server Config File `file_permissions_sshd_drop_in_config` | Medium | Passed | CIS 5.1.1: Passed |  |
| Verify Permissions on SSH Server Private *_key Key Files `file_permissions_sshd_private_key` | Medium | Passed | CIS 5.1.2: Passed |  |
| Verify Permissions on SSH Server Public *.pub Key Files `file_permissions_sshd_pub_key` | Medium | Passed | CIS 5.1.3: Passed |  |
| Set SSH Client Alive Count Max `sshd_set_keepalive` | Medium | Passed | CIS 5.1.7: Passed |  |
| Set SSH Client Alive Interval `sshd_set_idle_timeout` | Medium | Passed | CIS 5.1.7: Passed |  |
| Disable Host-Based Authentication `disable_host_auth` | Medium | Passed | CIS 5.1.10: Passed |  |
| Disable SSH Access via Empty Passwords `sshd_disable_empty_passwords` | High | Passed | CIS 5.1.19: Passed |  |
| Disable SSH Support for .rhosts Files `sshd_disable_rhosts` | Medium | Passed | CIS 5.1.11: Passed |  |
| Disable SSH Root Login `sshd_disable_root_login` | Medium | Passed | CIS 5.1.20: Passed |  |
| Do Not Allow SSH Environment Options `sshd_do_not_permit_user_env` | Medium | Passed | CIS 5.1.21: Passed |  |
| Enable PAM `sshd_enable_pam` | Medium | Passed | CIS 5.1.22: Passed |  |
| Enable SSH Warning Banner `sshd_enable_warning_banner_net` | Medium | Passed | CIS 5.1.5: Passed |  |
| Limit Users' SSH Access `sshd_limit_user_access` | Info | Warning | CIS 5.1.4: Failed |  |
| Ensure SSH LoginGraceTime is configured `sshd_set_login_grace_time` | Medium | Passed | CIS 5.1.13: Passed |  |
| Set LogLevel to INFO `sshd_set_loglevel_info` | Low | Passed | CIS 5.1.14: Passed |  |
| Set SSH authentication attempt limit `sshd_set_max_auth_tries` | Medium | Passed | CIS 5.1.16: Passed |  |
| Set SSH MaxSessions limit `sshd_set_max_sessions` | Medium | Passed | CIS 5.1.17: Passed |  |
| Ensure SSH MaxStartups is configured `sshd_set_maxstartups` | Medium | Passed | CIS 5.1.18: Passed |  |
| Use Only Strong Ciphers `sshd_use_strong_ciphers` | Medium | Passed | CIS 5.1.6: Passed |  |
| Use Only Strong Key Exchange algorithms `sshd_use_strong_kex` | Medium | Passed | CIS 5.1.12: Passed |  |
| Use Only Strong MACs `sshd_use_strong_macs` | Medium | Warning | CIS 5.1.15: Failed |  |

#### CIS Ubuntu Linux 24.04 LTS Benchmark for Level 2 - Server (OpenSCAP)

| Property | Value |
|---|---|
| content | SCAP Security Guide 0.1.82 |
| profile | cis_level2_server |
| rules listed | those the other profile's suite does not list with the same result; the score counts every rule |
| score | 85.5%, passed / (passed + failed) |

| Check | Severity | Outcome | Detail | Metrics |
|---|---|---|---|---|
| The image's score against CIS Ubuntu Linux 24.04 LTS Benchmark for Level 2 - Server, reported and not gated `score` | Info | Passed | 336 of 393 rules passed: 85.5%, counting rules with an exception as failed | rules_failed=57, rules_passed=336, score_percent=85.5 |
| Configure AIDE to Verify the Audit Tools `aide_check_audit_tools` | Medium | Warning | CIS 6.3.3: Failed |  |
| Ensure /home Located On Separate Partition `partition_for_home` | Low | Passed | CIS 1.1.2.3.1: Passed |  |
| Ensure /var Located On Separate Partition `partition_for_var` | Low | Passed | CIS 1.1.2.4.1: Passed |  |
| Ensure /var/log Located On Separate Partition `partition_for_var_log` | Low | Passed | CIS 1.1.2.6.1: Passed |  |
| Ensure /var/log/audit Located On Separate Partition `partition_for_var_log_audit` | Low | Passed | CIS 1.1.2.7.1: Passed |  |
| Ensure /var/tmp Located On Separate Partition `partition_for_var_tmp` | Medium | Passed | CIS 1.1.2.5.1: Passed |  |
| Remove the GDM Package Group `package_gdm_removed` | Medium | Skipped | CIS 1.7.1: Not applicable to this system |  |
| Ensure Users Re-Authenticate for Privilege Escalation - sudo `sudo_require_authentication` | Medium | Passed | CIS 5.2.4: Passed |  |
| Set Root Lockout Time for Failed Password Attempts `accounts_passwords_pam_faillock_root_unlock_time` | Medium | Warning | CIS 5.3.3.1.3: Failed |  |
| Ensure nologin Shell is Not Listed in /etc/shells `no_nologin_in_shells` | Medium | Passed | CIS 5.4.3.1: Passed |  |
| Set Password Minimum Age `accounts_minimum_age_login_defs` | Medium | Warning | CIS 5.4.1.2: Failed |  |
| Set Existing Passwords Minimum Age `accounts_password_set_min_life_existing` | Medium | Warning | CIS 5.4.1.2: Failed |  |
| Enforce all AppArmor Profiles `all_apparmor_profiles_enforced` | Medium | Warning | CIS 1.3.1.4: Failed |  |
| Disable DCCP Support `kernel_module_dccp_disabled` | Medium | Warning | CIS 3.2.1: Failed |  |
| Disable RDS Support `kernel_module_rds_disabled` | Low | Warning | CIS 3.2.3: Failed |  |
| Disable SCTP Support `kernel_module_sctp_disabled` | Medium | Warning | CIS 3.2.4: Failed |  |
| Disable TIPC Support `kernel_module_tipc_disabled` | Low | Warning | CIS 3.2.2: Failed |  |
| Ensure overlayfs kernel module is not available `kernel_module_overlayfs_disabled` | Low | Warning | CIS 1.1.1.6: Failed |  |
| Disable Mounting of udf `kernel_module_udf_disabled` | Low | Passed | CIS 1.1.1.8: Passed |  |
| Disable SSH Forwarding `sshd_disable_forwarding` | Medium | Warning | CIS 5.1.8: Failed |  |
| Disable GSSAPI Authentication `sshd_disable_gssapi_auth` | Medium | Warning | CIS 5.1.9: Failed |  |
| Remove the X Windows Package Group `package_xorg-x11-server-common_removed` | Medium | Passed | CIS 2.1.20: Passed |  |
| Ensure the default plugins for the audit dispatcher are Installed `package_audit-audispd-plugins_installed` | Medium | Warning | CIS 6.2.1.1: Failed |  |
| Ensure the audit Subsystem is Installed `package_audit_installed` | Medium | Warning | CIS 6.2.1.1: Failed |  |
| Enable auditd Service `service_auditd_enabled` | Medium | Skipped | CIS 6.2.1.2: Not applicable to this system |  |
| Enable Auditing for Processes Which Start Prior to the Audit Daemon `grub2_audit_argument` | Low | Warning | CIS 6.2.1.3: Failed |  |
| Extend Audit Backlog Limit for the Audit Daemon `grub2_audit_backlog_limit_argument` | Low | Warning | CIS 6.2.1.4: Failed |  |
| Make the auditd Configuration Immutable `audit_rules_immutable` | Medium | Skipped | CIS 6.2.3.20: Not applicable to this system |  |
| Record Events that Modify the System's Mandatory Access Controls (/etc/apparmor) `audit_rules_mac_modification_etc_apparmor` | Medium | Skipped | CIS 6.2.3.14: Not applicable to this system |  |
| Record Events that Modify the System's Mandatory Access Controls (/etc/apparmor.d) `audit_rules_mac_modification_etc_apparmor_d` | Medium | Skipped | CIS 6.2.3.14: Not applicable to this system |  |
| Ensure auditd Collects Information on Exporting to Media (successful) `audit_rules_media_export` | Medium | Skipped | CIS 6.2.3.10: Not applicable to this system |  |
| Record Events that Modify the System's Network Environment `audit_rules_networkconfig_modification` | Medium | Skipped | CIS 6.2.3.5: Not applicable to this system |  |
| Record Attempts to Alter Process and Session Initiation Information `audit_rules_session_events` | Medium | Skipped | CIS 6.2.3.11: Not applicable to this system |  |
| Record Events When Executables Are Run As Another User `audit_rules_suid_auid_privilege_function` | Medium | Skipped | CIS 6.2.3.2: Not applicable to this system |  |
| Ensure auditd Collects System Administrator Actions `audit_rules_sysadmin_actions` | Medium | Skipped | CIS 6.2.3.1: Not applicable to this system |  |
| Record Events that Modify User/Group Information - /etc/group `audit_rules_usergroup_modification_group` | Medium | Skipped | CIS 6.2.3.8: Not applicable to this system |  |
| Record Events that Modify User/Group Information - /etc/gshadow `audit_rules_usergroup_modification_gshadow` | Medium | Skipped | CIS 6.2.3.8: Not applicable to this system |  |
| Record Events that Modify User/Group Information - /etc/nsswitch.conf `audit_rules_usergroup_modification_nsswitch_conf` | Medium | Skipped | CIS 6.2.3.8: Not applicable to this system |  |
| Record Events that Modify User/Group Information - /etc/security/opasswd `audit_rules_usergroup_modification_opasswd` | Medium | Skipped | CIS 6.2.3.8: Not applicable to this system |  |
| Record Events that Modify User/Group Information - /etc/pam.conf `audit_rules_usergroup_modification_pam_conf` | Medium | Skipped | CIS 6.2.3.8: Not applicable to this system |  |
| Record Events that Modify User/Group Information - /etc/pam.d/ `audit_rules_usergroup_modification_pamd` | Medium | Skipped | CIS 6.2.3.8: Not applicable to this system |  |
| Record Events that Modify User/Group Information - /etc/passwd `audit_rules_usergroup_modification_passwd` | Medium | Skipped | CIS 6.2.3.8: Not applicable to this system |  |
| Record Events that Modify User/Group Information - /etc/shadow `audit_rules_usergroup_modification_shadow` | Medium | Skipped | CIS 6.2.3.8: Not applicable to this system |  |
| Record Attempts to perform maintenance activities `audit_sudo_log_events` | Medium | Skipped | CIS 6.2.3.3: Not applicable to this system |  |
| System Audit Logs Must Have Mode 0750 or Less Permissive `directory_permissions_var_log_audit` | Medium | Skipped | CIS 6.2.4.4: Not applicable to this system |  |
| System Audit Logs Must Be Group Owned By Root `file_group_ownership_var_log_audit` | Medium | Skipped | CIS 6.2.4.3: Not applicable to this system |  |
| Audit Configuration Files Must Be Owned By Group root `file_groupownership_audit_configuration` | Medium | Skipped | CIS 6.2.4.7: Not applicable to this system |  |
| Audit Configuration Files Must Be Owned By Root `file_ownership_audit_configuration` | Medium | Skipped | CIS 6.2.4.6: Not applicable to this system |  |
| System Audit Logs Must Be Owned By Root `file_ownership_var_log_audit_stig` | Medium | Skipped | CIS 6.2.4.2: Not applicable to this system |  |
| System Audit Logs Must Have Mode 0640 or Less Permissive `file_permissions_var_log_audit` | Medium | Skipped | CIS 6.2.4.1: Not applicable to this system |  |
| Record Events that Modify the System's Discretionary Access Controls - chmod `audit_rules_dac_modification_chmod` | Medium | Skipped | CIS 6.2.3.9: Not applicable to this system |  |
| Record Events that Modify the System's Discretionary Access Controls - chown `audit_rules_dac_modification_chown` | Medium | Skipped | CIS 6.2.3.9: Not applicable to this system |  |
| Record Events that Modify the System's Discretionary Access Controls - fchmod `audit_rules_dac_modification_fchmod` | Medium | Skipped | CIS 6.2.3.9: Not applicable to this system |  |
| Record Events that Modify the System's Discretionary Access Controls - fchmodat `audit_rules_dac_modification_fchmodat` | Medium | Skipped | CIS 6.2.3.9: Not applicable to this system |  |
| Record Events that Modify the System's Discretionary Access Controls - fchown `audit_rules_dac_modification_fchown` | Medium | Skipped | CIS 6.2.3.9: Not applicable to this system |  |
| Record Events that Modify the System's Discretionary Access Controls - fchownat `audit_rules_dac_modification_fchownat` | Medium | Skipped | CIS 6.2.3.9: Not applicable to this system |  |
| Record Events that Modify the System's Discretionary Access Controls - fremovexattr `audit_rules_dac_modification_fremovexattr` | Medium | Skipped | CIS 6.2.3.9: Not applicable to this system |  |
| Record Events that Modify the System's Discretionary Access Controls - fsetxattr `audit_rules_dac_modification_fsetxattr` | Medium | Skipped | CIS 6.2.3.9: Not applicable to this system |  |
| Record Events that Modify the System's Discretionary Access Controls - lchown `audit_rules_dac_modification_lchown` | Medium | Skipped | CIS 6.2.3.9: Not applicable to this system |  |
| Record Events that Modify the System's Discretionary Access Controls - lremovexattr `audit_rules_dac_modification_lremovexattr` | Medium | Skipped | CIS 6.2.3.9: Not applicable to this system |  |
| Record Events that Modify the System's Discretionary Access Controls - lsetxattr `audit_rules_dac_modification_lsetxattr` | Medium | Skipped | CIS 6.2.3.9: Not applicable to this system |  |
| Record Events that Modify the System's Discretionary Access Controls - removexattr `audit_rules_dac_modification_removexattr` | Medium | Skipped | CIS 6.2.3.9: Not applicable to this system |  |
| Record Events that Modify the System's Discretionary Access Controls - setxattr `audit_rules_dac_modification_setxattr` | Medium | Skipped | CIS 6.2.3.9: Not applicable to this system |  |
| Record Any Attempts to Run chacl `audit_rules_execution_chacl` | Medium | Skipped | CIS 6.2.3.17: Not applicable to this system |  |
| Record Any Attempts to Run setfacl `audit_rules_execution_setfacl` | Medium | Skipped | CIS 6.2.3.16: Not applicable to this system |  |
| Record Any Attempts to Run chcon `audit_rules_execution_chcon` | Medium | Skipped | CIS 6.2.3.15: Not applicable to this system |  |
| Ensure auditd Collects File Deletion Events by User - rename `audit_rules_file_deletion_events_rename` | Medium | Skipped | CIS 6.2.3.13: Not applicable to this system |  |
| Ensure auditd Collects File Deletion Events by User - renameat `audit_rules_file_deletion_events_renameat` | Medium | Skipped | CIS 6.2.3.13: Not applicable to this system |  |
| Ensure auditd Collects File Deletion Events by User - unlink `audit_rules_file_deletion_events_unlink` | Medium | Skipped | CIS 6.2.3.13: Not applicable to this system |  |
| Ensure auditd Collects File Deletion Events by User - unlinkat `audit_rules_file_deletion_events_unlinkat` | Medium | Skipped | CIS 6.2.3.13: Not applicable to this system |  |
| Record Unsuccessful Access Attempts to Files - creat `audit_rules_unsuccessful_file_modification_creat` | Medium | Skipped | CIS 6.2.3.7: Not applicable to this system |  |
| Record Unsuccessful Access Attempts to Files - ftruncate `audit_rules_unsuccessful_file_modification_ftruncate` | Medium | Skipped | CIS 6.2.3.7: Not applicable to this system |  |
| Record Unsuccessful Access Attempts to Files - open `audit_rules_unsuccessful_file_modification_open` | Medium | Skipped | CIS 6.2.3.7: Not applicable to this system |  |
| Record Unsuccessful Access Attempts to Files - openat `audit_rules_unsuccessful_file_modification_openat` | Medium | Skipped | CIS 6.2.3.7: Not applicable to this system |  |
| Record Unsuccessful Access Attempts to Files - truncate `audit_rules_unsuccessful_file_modification_truncate` | Medium | Skipped | CIS 6.2.3.7: Not applicable to this system |  |
| Ensure auditd Collects Information on Kernel Module Unloading - create_module `audit_rules_kernel_module_loading_create` | Medium | Skipped | CIS 6.2.3.19: Not applicable to this system |  |
| Ensure auditd Collects Information on Kernel Module Unloading - delete_module `audit_rules_kernel_module_loading_delete` | Medium | Skipped | CIS 6.2.3.19: Not applicable to this system |  |
| Ensure auditd Collects Information on Kernel Module Loading and Unloading - finit_module `audit_rules_kernel_module_loading_finit` | Medium | Skipped | CIS 6.2.3.19: Not applicable to this system |  |
| Ensure auditd Collects Information on Kernel Module Loading - init_module `audit_rules_kernel_module_loading_init` | Medium | Skipped | CIS 6.2.3.19: Not applicable to this system |  |
| Ensure auditd Collects Information on Kernel Module Loading and Unloading - query_module `audit_rules_kernel_module_loading_query` | Medium | Skipped | CIS 6.2.3.19: Not applicable to this system |  |
| Record Attempts to Alter Logon and Logout Events - faillock `audit_rules_login_events_faillock` | Medium | Skipped | CIS 6.2.3.12: Not applicable to this system |  |
| Record Attempts to Alter Logon and Logout Events - lastlog `audit_rules_login_events_lastlog` | Medium | Skipped | CIS 6.2.3.12: Not applicable to this system |  |
| Ensure auditd Collects Information on the Use of Privileged Commands `audit_rules_privileged_commands` | Medium | Skipped | CIS 6.2.3.6: Not applicable to this system |  |
| Ensure auditd Collects Information on the Use of Privileged Commands - kmod `audit_rules_privileged_commands_kmod` | Medium | Skipped | CIS 6.2.3.19: Not applicable to this system |  |
| Ensure auditd Collects Information on the Use of Privileged Commands - usermod `audit_rules_privileged_commands_usermod` | Medium | Skipped | CIS 6.2.3.18: Not applicable to this system |  |
| Record attempts to alter time through adjtimex `audit_rules_time_adjtimex` | Medium | Skipped | CIS 6.2.3.4: Not applicable to this system |  |
| Record Attempts to Alter Time Through clock_settime `audit_rules_time_clock_settime` | Medium | Skipped | CIS 6.2.3.4: Not applicable to this system |  |
| Record attempts to alter time through settimeofday `audit_rules_time_settimeofday` | Medium | Skipped | CIS 6.2.3.4: Not applicable to this system |  |
| Record Attempts to Alter the localtime File `audit_rules_time_watch_localtime` | Medium | Skipped | CIS 6.2.3.4: Not applicable to this system |  |
| Configure auditd Disk Error Action on Disk Error `auditd_data_disk_error_action` | Medium | Skipped | CIS 6.2.2.3: Not applicable to this system |  |
| Configure auditd Disk Full Action when Disk Space Is Full `auditd_data_disk_full_action` | Medium | Skipped | CIS 6.2.2.3: Not applicable to this system |  |
| Configure auditd mail_acct Action on Low Disk Space `auditd_data_retention_action_mail_acct` | Medium | Skipped | CIS 6.2.2.4: Not applicable to this system |  |
| Configure auditd admin_space_left Action on Low Disk Space `auditd_data_retention_admin_space_left_action` | Medium | Skipped | CIS 6.2.2.4: Not applicable to this system |  |
| Configure auditd Max Log File Size `auditd_data_retention_max_log_file` | Medium | Skipped | CIS 6.2.2.1: Not applicable to this system |  |
| Configure auditd max_log_file_action Upon Reaching Maximum Log Size `auditd_data_retention_max_log_file_action` | Medium | Skipped | CIS 6.2.2.2: Not applicable to this system |  |
| Configure auditd space_left Action on Low Disk Space `auditd_data_retention_space_left_action` | Medium | Skipped | CIS 6.2.2.4: Not applicable to this system |  |
| Verify that audit tools are owned by group root `file_groupownership_audit_binaries` | Medium | Passed | CIS 6.2.4.10: Passed |  |
| Verify that audit tools are owned by root `file_ownership_audit_binaries` | Medium | Passed | CIS 6.2.4.9: Passed |  |
| Verify that audit tools Have Mode 0755 or less `file_permissions_audit_binaries` | Medium | Passed | CIS 6.2.4.8: Passed |  |
| Verify Permissions on /etc/audit/auditd.conf `file_permissions_etc_audit_auditd` | Medium | Passed | CIS 6.2.4.5: Passed |  |
| Verify Permissions on /etc/audit/audit.rules `file_permissions_etc_audit_rules` | Medium | Passed | CIS 6.2.4.5: Passed |  |
| Verify Permissions on /etc/audit/rules.d/*.rules `file_permissions_etc_audit_rulesd` | Medium | Passed | CIS 6.2.4.5: Passed |  |

## How it was judged

| Setting | Value |
|---|---|
| Failures that count | Critical severity and above (lower ones are warnings) |
| Failures allowed per host | 0 |
| Minimum pass rate per host | None |
| Minimum checks run per host | 1 |
| Failed hosts allowed | 0 |
| Expected checks | None |

## About this run

| Property | Value |
|---|---|
| commit | 0fd24d0002d5 |
| content | SCAP Security Guide 0.1.82 |
| gate | CIS Level 1 Server at least 85%, raw |
| image | gitlab-runner-ubuntu-24.04 |
| run | https://github.com/libre-devops/packer-images/actions/runs/47680041954 |
| target | qemu |

---

Generated 2026-12-06T18:00:09Z by libre_devops.test_results_report. Outcomes: **Failed** and **Error** count against the verdict; Warning is a failure below the severity threshold; Waived is a failure a waiver accepts; Skipped did not run. The JSON report has every field.
