# CIS score of gitlab-runner-rhel-9 (qemu): Level 1 Server 89.7%, Level 2 Server 73.6%

**Passed.** 1 of 1 host passed. 369 checks ran: 272 passed, 97 warnings; 18 skipped.

## Hosts

| Host | Label | Platform | Verdict | Passed | Failed | Errors | Warnings | Waived | Skipped | Pass rate |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| test-vm | gitlab-runner-rhel-9 | AlmaLinux 9.9 (x86_64) | Passed | 272 | 0 | 0 | 97 | 0 | 18 | 73.71% |

## Needs attention

Failures and errors count against the verdict; warnings are failures below the critical severity threshold.

| Host | Severity | Check | Outcome | Detail |
|---|---|---|---|---|
| test-vm | High | Set Boot Loader Password in grub2 `grub2_password` | Warning | CIS 1.4.1: Failed |
| test-vm | Medium | Build and Test AIDE Database `aide_build_database` | Warning | CIS 6.1.1: Failed |
| test-vm | Medium | Configure AIDE to Verify the Audit Tools `aide_check_audit_tools` | Warning | CIS 6.1.3: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Prevent the Use of Dictionary Words `accounts_password_pam_dictcheck` | Warning | CIS 5.3.3.2.6: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Minimum Different Characters `accounts_password_pam_difok` | Warning | CIS 5.3.3.2.1: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Enforce for root User `accounts_password_pam_enforce_root` | Warning | CIS 5.3.3.2.7: Failed |
| test-vm | Medium | Set Password Maximum Consecutive Repeating Characters `accounts_password_pam_maxrepeat` | Warning | CIS 5.3.3.2.4: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Minimum Different Categories `accounts_password_pam_minclass` | Warning | CIS 5.3.3.2.3: Failed |
| test-vm | Medium | Ensure PAM Enforces Password Requirements - Minimum Length `accounts_password_pam_minlen` | Warning | CIS 5.3.3.2.2: Failed |
| test-vm | Medium | Ensure Authentication Required for Single User Mode `ensure_root_password_configured` | Warning | CIS 5.4.2.4: Failed |
| test-vm | Medium | Set Interactive Session Timeout `accounts_tmout` | Warning | CIS 5.4.3.2: Failed |
| test-vm | Medium | Ensure All User Initialization Files Have Mode 0740 Or Less Permissive `file_permission_user_init_files` | Warning | CIS 7.2.9: Failed |
| test-vm | Medium | Ensure the Default Bash Umask is Set Correctly `accounts_umask_etc_bashrc` | Warning | CIS 5.4.3.3: Failed |
| test-vm | Medium | Ensure the Default Umask is Set Correctly in login.defs `accounts_umask_etc_login_defs` | Warning | CIS 5.4.3.3: Failed |
| test-vm | Medium | Ensure the Default Umask is Set Correctly in /etc/profile `accounts_umask_etc_profile` | Warning | CIS 5.4.3.3: Failed |
| test-vm | Medium | Ensure journald is configured to compress large log files `journald_compress` | Warning | CIS 6.2.2.3: Failed |
| test-vm | Medium | Ensure journald is configured to write log files to persistent disk `journald_storage` | Warning | CIS 6.2.2.4: Failed |
| test-vm | Medium | Configure Firewalld to Restrict Loopback Traffic `firewalld_loopback_traffic_restricted` | Warning | CIS 4.2.2: Failed |
| test-vm | Medium | Configure Firewalld to Trust Loopback Traffic `firewalld_loopback_traffic_trusted` | Warning | CIS 4.2.2: Failed |
| test-vm | Medium | Ensure No World-Writable Files Exist `file_permissions_unauthorized_world_writable` | Warning | CIS 7.1.11: Failed |
| test-vm | Medium | Install the cron service `package_cron_installed` | Warning | CIS 2.4.1.1: Failed |
| test-vm | Medium | Verify Group Ownership on SSH Server Private *_key Key Files `file_groupownership_sshd_private_key` | Warning | CIS 5.1.2: Failed |
| test-vm | Medium | Verify Permissions on SSH Server Private *_key Key Files `file_permissions_sshd_private_key` | Warning | CIS 5.1.2: Failed |
| test-vm | Medium | Set SSH Client Alive Count Max `sshd_set_keepalive` | Warning | CIS 5.1.9: Failed |
| test-vm | Medium | Set SSH Client Alive Interval `sshd_set_idle_timeout` | Warning | CIS 5.1.9: Failed |
| test-vm | Medium | Set SSH Daemon LogLevel to VERBOSE `sshd_set_loglevel_verbose` | Warning | CIS 5.1.15: Failed |
| test-vm | Medium | Use Only Strong Key Exchange algorithms `sshd_use_strong_kex` | Warning | CIS 5.1.5: Failed |
| test-vm | Medium | Use Only Strong MACs `sshd_use_strong_macs` | Warning | CIS 5.1.6: Failed |
| test-vm | Medium | Configure the root Account for Failed Password Attempts `accounts_passwords_pam_faillock_deny_root` | Warning | CIS 5.3.3.1.3: Failed |
| test-vm | Medium | Set Password Minimum Age `accounts_minimum_age_login_defs` | Warning | CIS 5.4.1.2: Failed |
| test-vm | Medium | Set Existing Passwords Minimum Age `accounts_password_set_min_life_existing` | Warning | CIS 5.4.1.2: Failed |
| test-vm | Medium | Disable DCCP Support `kernel_module_dccp_disabled` | Warning | CIS 3.2.1: Failed |
| test-vm | Medium | Disable SCTP Support `kernel_module_sctp_disabled` | Warning | CIS 3.2.4: Failed |
| test-vm | Medium | Disable GSSAPI Authentication `sshd_disable_gssapi_auth` | Warning | CIS 5.1.11: Failed |
| test-vm | Medium | Make the auditd Configuration Immutable `audit_rules_immutable` | Warning | CIS 6.3.3.20: Failed |
| test-vm | Medium | Record Events that Modify the System's Mandatory Access Controls `audit_rules_mac_modification` | Warning | CIS 6.3.3.14: Failed |
| test-vm | Medium | Record Events that Modify the System's Mandatory Access Controls in usr/share `audit_rules_mac_modification_usr_share` | Warning | CIS 6.3.3.14: Failed |
| test-vm | Medium | Ensure auditd Collects Information on Exporting to Media (successful) `audit_rules_media_export` | Warning | CIS 6.3.3.10: Failed |
| test-vm | Medium | Record Events that Modify the System's Network Environment `audit_rules_networkconfig_modification` | Warning | CIS 6.3.3.5: Failed |
| test-vm | Medium | Record Events that Modify the System's Network Environment - /etc/sysconfig/network-scripts `audit_rules_networkconfig_modification_network_scripts` | Warning | CIS 6.3.3.5: Failed |
| test-vm | Medium | Record Attempts to Alter Process and Session Initiation Information `audit_rules_session_events` | Warning | CIS 6.3.3.11: Failed |
| test-vm | Medium | Record Events When Executables Are Run As Another User `audit_rules_suid_auid_privilege_function` | Warning | CIS 6.3.3.2: Failed |
| test-vm | Medium | Ensure auditd Collects System Administrator Actions `audit_rules_sysadmin_actions` | Warning | CIS 6.3.3.1: Failed |
| test-vm | Medium | Record Events that Modify User/Group Information - /etc/group `audit_rules_usergroup_modification_group` | Warning | CIS 6.3.3.8: Failed |
| test-vm | Medium | Record Events that Modify User/Group Information - /etc/gshadow `audit_rules_usergroup_modification_gshadow` | Warning | CIS 6.3.3.8: Failed |
| test-vm | Medium | Record Events that Modify User/Group Information - /etc/security/opasswd `audit_rules_usergroup_modification_opasswd` | Warning | CIS 6.3.3.8: Failed |
| test-vm | Medium | Record Events that Modify User/Group Information - /etc/passwd `audit_rules_usergroup_modification_passwd` | Warning | CIS 6.3.3.8: Failed |
| test-vm | Medium | Record Events that Modify User/Group Information - /etc/shadow `audit_rules_usergroup_modification_shadow` | Warning | CIS 6.3.3.8: Failed |
| test-vm | Medium | Record Attempts to perform maintenance activities `audit_sudo_log_events` | Warning | CIS 6.3.3.3: Failed |
| test-vm | Medium | Record Events that Modify the System's Discretionary Access Controls - chmod `audit_rules_dac_modification_chmod` | Warning | CIS 6.3.3.9: Failed |
| test-vm | Medium | Record Events that Modify the System's Discretionary Access Controls - chown `audit_rules_dac_modification_chown` | Warning | CIS 6.3.3.9: Failed |
| test-vm | Medium | Record Events that Modify the System's Discretionary Access Controls - fchmod `audit_rules_dac_modification_fchmod` | Warning | CIS 6.3.3.9: Failed |
| test-vm | Medium | Record Events that Modify the System's Discretionary Access Controls - fchmodat `audit_rules_dac_modification_fchmodat` | Warning | CIS 6.3.3.9: Failed |
| test-vm | Medium | Record Events that Modify the System's Discretionary Access Controls - fchown `audit_rules_dac_modification_fchown` | Warning | CIS 6.3.3.9: Failed |
| test-vm | Medium | Record Events that Modify the System's Discretionary Access Controls - fchownat `audit_rules_dac_modification_fchownat` | Warning | CIS 6.3.3.9: Failed |
| test-vm | Medium | Record Events that Modify the System's Discretionary Access Controls - fremovexattr `audit_rules_dac_modification_fremovexattr` | Warning | CIS 6.3.3.9: Failed |
| test-vm | Medium | Record Events that Modify the System's Discretionary Access Controls - fsetxattr `audit_rules_dac_modification_fsetxattr` | Warning | CIS 6.3.3.9: Failed |
| test-vm | Medium | Record Events that Modify the System's Discretionary Access Controls - lchown `audit_rules_dac_modification_lchown` | Warning | CIS 6.3.3.9: Failed |
| test-vm | Medium | Record Events that Modify the System's Discretionary Access Controls - lremovexattr `audit_rules_dac_modification_lremovexattr` | Warning | CIS 6.3.3.9: Failed |
| test-vm | Medium | Record Events that Modify the System's Discretionary Access Controls - lsetxattr `audit_rules_dac_modification_lsetxattr` | Warning | CIS 6.3.3.9: Failed |
| test-vm | Medium | Record Events that Modify the System's Discretionary Access Controls - removexattr `audit_rules_dac_modification_removexattr` | Warning | CIS 6.3.3.9: Failed |
| test-vm | Medium | Record Events that Modify the System's Discretionary Access Controls - setxattr `audit_rules_dac_modification_setxattr` | Warning | CIS 6.3.3.9: Failed |
| test-vm | Medium | Record Any Attempts to Run chacl `audit_rules_execution_chacl` | Warning | CIS 6.3.3.17: Failed |
| test-vm | Medium | Record Any Attempts to Run setfacl `audit_rules_execution_setfacl` | Warning | CIS 6.3.3.16: Failed |
| test-vm | Medium | Record Any Attempts to Run chcon `audit_rules_execution_chcon` | Warning | CIS 6.3.3.15: Failed |
| test-vm | Medium | Ensure auditd Collects File Deletion Events by User - rename `audit_rules_file_deletion_events_rename` | Warning | CIS 6.3.3.13: Failed |
| test-vm | Medium | Ensure auditd Collects File Deletion Events by User - renameat `audit_rules_file_deletion_events_renameat` | Warning | CIS 6.3.3.13: Failed |
| test-vm | Medium | Ensure auditd Collects File Deletion Events by User - unlink `audit_rules_file_deletion_events_unlink` | Warning | CIS 6.3.3.13: Failed |
| test-vm | Medium | Ensure auditd Collects File Deletion Events by User - unlinkat `audit_rules_file_deletion_events_unlinkat` | Warning | CIS 6.3.3.13: Failed |
| test-vm | Medium | Record Unsuccessful Access Attempts to Files - creat `audit_rules_unsuccessful_file_modification_creat` | Warning | CIS 6.3.3.7: Failed |
| test-vm | Medium | Record Unsuccessful Access Attempts to Files - ftruncate `audit_rules_unsuccessful_file_modification_ftruncate` | Warning | CIS 6.3.3.7: Failed |
| test-vm | Medium | Record Unsuccessful Access Attempts to Files - open `audit_rules_unsuccessful_file_modification_open` | Warning | CIS 6.3.3.7: Failed |
| test-vm | Medium | Record Unsuccessful Access Attempts to Files - openat `audit_rules_unsuccessful_file_modification_openat` | Warning | CIS 6.3.3.7: Failed |
| test-vm | Medium | Record Unsuccessful Access Attempts to Files - truncate `audit_rules_unsuccessful_file_modification_truncate` | Warning | CIS 6.3.3.7: Failed |
| test-vm | Medium | Ensure auditd Collects Information on Kernel Module Unloading - create_module `audit_rules_kernel_module_loading_create` | Warning | CIS 6.3.3.19: Failed |
| test-vm | Medium | Ensure auditd Collects Information on Kernel Module Unloading - delete_module `audit_rules_kernel_module_loading_delete` | Warning | CIS 6.3.3.19: Failed |
| test-vm | Medium | Ensure auditd Collects Information on Kernel Module Loading and Unloading - finit_module `audit_rules_kernel_module_loading_finit` | Warning | CIS 6.3.3.19: Failed |
| test-vm | Medium | Ensure auditd Collects Information on Kernel Module Loading - init_module `audit_rules_kernel_module_loading_init` | Warning | CIS 6.3.3.19: Failed |
| test-vm | Medium | Ensure auditd Collects Information on Kernel Module Loading and Unloading - query_module `audit_rules_kernel_module_loading_query` | Warning | CIS 6.3.3.19: Failed |
| test-vm | Medium | Record Attempts to Alter Logon and Logout Events - faillock `audit_rules_login_events_faillock` | Warning | CIS 6.3.3.12: Failed |
| test-vm | Medium | Record Attempts to Alter Logon and Logout Events - lastlog `audit_rules_login_events_lastlog` | Warning | CIS 6.3.3.12: Failed |
| test-vm | Medium | Ensure auditd Collects Information on the Use of Privileged Commands `audit_rules_privileged_commands` | Warning | CIS 6.3.3.6: Failed |
| test-vm | Medium | Ensure auditd Collects Information on the Use of Privileged Commands - kmod `audit_rules_privileged_commands_kmod` | Warning | CIS 6.3.3.19: Failed |
| test-vm | Medium | Ensure auditd Collects Information on the Use of Privileged Commands - usermod `audit_rules_privileged_commands_usermod` | Warning | CIS 6.3.3.18: Failed |
| test-vm | Medium | Record attempts to alter time through adjtimex `audit_rules_time_adjtimex` | Warning | CIS 6.3.3.4: Failed |
| test-vm | Medium | Record Attempts to Alter Time Through clock_settime `audit_rules_time_clock_settime` | Warning | CIS 6.3.3.4: Failed |
| test-vm | Medium | Record attempts to alter time through settimeofday `audit_rules_time_settimeofday` | Warning | CIS 6.3.3.4: Failed |
| test-vm | Medium | Record Attempts to Alter the localtime File `audit_rules_time_watch_localtime` | Warning | CIS 6.3.3.4: Failed |
| test-vm | Medium | Configure auditd Disk Error Action on Disk Error `auditd_data_disk_error_action` | Warning | CIS 6.3.2.3: Failed |
| test-vm | Medium | Configure auditd Disk Full Action when Disk Space Is Full `auditd_data_disk_full_action` | Warning | CIS 6.3.2.3: Failed |
| test-vm | Medium | Configure auditd admin_space_left Action on Low Disk Space `auditd_data_retention_admin_space_left_action` | Warning | CIS 6.3.2.4: Failed |
| test-vm | Medium | Configure auditd max_log_file_action Upon Reaching Maximum Log Size `auditd_data_retention_max_log_file_action` | Warning | CIS 6.3.2.2: Failed |
| test-vm | Medium | Configure auditd space_left Action on Low Disk Space `auditd_data_retention_space_left_action` | Warning | CIS 6.3.2.4: Failed |
| test-vm | Low | Disable RDS Support `kernel_module_rds_disabled` | Warning | CIS 3.2.3: Failed |
| test-vm | Low | Disable TIPC Support `kernel_module_tipc_disabled` | Warning | CIS 3.2.2: Failed |
| test-vm | Low | Enable Auditing for Processes Which Start Prior to the Audit Daemon `grub2_audit_argument` | Warning | CIS 6.3.1.2: Failed |
| test-vm | Low | Extend Audit Backlog Limit for the Audit Daemon `grub2_audit_backlog_limit_argument` | Warning | CIS 6.3.1.3: Failed |

## All results

### test-vm (gitlab-runner-rhel-9)

AlmaLinux 9.9 (x86_64), kernel 5.14.0-741.29.1.el9_9.x86_64.

#### CIS AlmaLinux OS 9 Benchmark for Level 1 - Server (OpenSCAP)

| Property | Value |
|---|---|
| content | SCAP Security Guide 0.1.82 |
| profile | cis_server_l1 |
| score | 89.7%, passed / (passed + failed) |

| Check | Severity | Outcome | Detail | Metrics |
|---|---|---|---|---|
| The image scores at least 85% against CIS AlmaLinux OS 9 Benchmark for Level 1 - Server `score` | Critical | Passed | 243 of 271 rules passed: 89.7%, counting rules with an exception as failed | rules_failed=28, rules_passed=243, score_percent=89.7 |
| Install AIDE `package_aide_installed` | Medium | Passed | CIS 6.1.1: Passed |  |
| Build and Test AIDE Database `aide_build_database` | Medium | Warning | CIS 6.1.1: Failed |  |
| Configure AIDE to Verify the Audit Tools `aide_check_audit_tools` | Medium | Warning | CIS 6.1.3: Failed |  |
| Configure Periodic Execution of AIDE `aide_periodic_cron_checking` | Medium | Passed | CIS 6.1.2: Passed |  |
| Implement Custom Crypto Policy Modules for CIS Benchmark `configure_custom_crypto_policy_cis` | Medium | Passed | CIS 1.6.1, 1.6.4, 1.6.5: Passed |  |
| Configure SSH to use System Crypto Policy `configure_ssh_crypto_policy` | Medium | Passed | CIS 1.6.2: Passed |  |
| Ensure /dev/shm is configured `partition_for_dev_shm` | Low | Passed | CIS 1.1.2.2.1: Passed |  |
| Ensure /tmp Located On Separate Partition `partition_for_tmp` | Low | Passed | CIS 1.1.2.1.1: Passed |  |
| Make sure that the dconf databases are up-to-date with regards to respective keyfiles `dconf_db_up_to_date` | High | Skipped | CIS reload_dconf_db: Not applicable to this system |  |
| Disable the GNOME3 Login User List `dconf_gnome_disable_user_list` | Medium | Skipped | CIS 1.8.3: Not applicable to this system |  |
| Disable XDMCP in GDM `gnome_gdm_disable_xdmcp` | High | Skipped | CIS 1.8.10: Not applicable to this system |  |
| Disable GNOME3 Automounting `dconf_gnome_disable_automount` | Medium | Skipped | CIS 1.8.6, 1.8.7: Not applicable to this system |  |
| Disable GNOME3 Automount Opening `dconf_gnome_disable_automount_open` | Medium | Skipped | CIS 1.8.6, 1.8.7: Not applicable to this system |  |
| Disable GNOME3 Automount running `dconf_gnome_disable_autorun` | Low | Skipped | CIS 1.8.8, 1.8.9: Not applicable to this system |  |
| Set GNOME3 Screensaver Inactivity Timeout `dconf_gnome_screensaver_idle_delay` | Medium | Skipped | CIS 1.8.4: Not applicable to this system |  |
| Set GNOME3 Screensaver Lock Delay After Activation Period `dconf_gnome_screensaver_lock_delay` | Medium | Skipped | CIS 1.8.4: Not applicable to this system |  |
| Ensure Users Cannot Change GNOME3 Screensaver Settings `dconf_gnome_screensaver_user_locks` | Medium | Skipped | CIS 1.8.5: Not applicable to this system |  |
| Ensure Users Cannot Change GNOME3 Session Idle Settings `dconf_gnome_session_idle_user_locks` | Medium | Skipped | CIS 1.8.5: Not applicable to this system |  |
| Install sudo Package `package_sudo_installed` | Medium | Passed | CIS 5.2.1: Passed |  |
| Ensure Only Users Logged In To Real tty Can Execute Sudo - sudo use_pty `sudo_add_use_pty` | Medium | Passed | CIS 5.2.2: Passed |  |
| Ensure Sudo Logfile Exists - sudo logfile `sudo_custom_logfile` | Low | Passed | CIS 5.2.3: Passed |  |
| Require Re-Authentication When Using the sudo Command `sudo_require_reauthentication` | Medium | Passed | CIS 5.2.5, 5.2.6: Passed |  |
| Ensure gpgcheck Enabled In Main dnf Configuration `ensure_gpgcheck_globally_activated` | High | Passed | CIS 1.2.1.2: Passed |  |
| Enable authselect `enable_authselect` | Medium | Passed | CIS enable_authselect: Passed |  |
| Ensure Local Login Warning Banner Is Configured Properly `banner_etc_issue_cis` | Medium | Passed | CIS 1.7.2: Passed |  |
| Ensure Remote Login Warning Banner Is Configured Properly `banner_etc_issue_net_cis` | Medium | Passed | CIS 1.7.3: Passed |  |
| Ensure Message Of The Day Is Configured Properly `banner_etc_motd_cis` | Medium | Passed | CIS 1.7.1: Passed |  |
| Verify Group Ownership of System Login Banner `file_groupowner_etc_issue` | Medium | Passed | CIS 1.7.5: Passed |  |
| Verify Group Ownership of System Login Banner for Remote Connections `file_groupowner_etc_issue_net` | Medium | Passed | CIS 1.7.6: Passed |  |
| Verify Group Ownership of Message of the Day Banner `file_groupowner_etc_motd` | Medium | Passed | CIS 1.7.4: Passed |  |
| Verify ownership of System Login Banner `file_owner_etc_issue` | Medium | Passed | CIS 1.7.5: Passed |  |
| Verify ownership of System Login Banner for Remote Connections `file_owner_etc_issue_net` | Medium | Passed | CIS 1.7.6: Passed |  |
| Verify ownership of Message of the Day Banner `file_owner_etc_motd` | Medium | Passed | CIS 1.7.4: Passed |  |
| Verify permissions on System Login Banner `file_permissions_etc_issue` | Medium | Passed | CIS 1.7.5: Passed |  |
| Verify permissions on System Login Banner for Remote Connections `file_permissions_etc_issue_net` | Medium | Passed | CIS 1.7.6: Passed |  |
| Verify permissions on Message of the Day Banner `file_permissions_etc_motd` | Medium | Passed | CIS 1.7.4: Passed |  |
| Enable GNOME3 Login Warning Banner `dconf_gnome_banner_enabled` | Medium | Skipped | CIS 1.8.2: Not applicable to this system |  |
| Set the GNOME3 Login Warning Banner Text `dconf_gnome_login_banner_text` | Medium | Skipped | CIS 1.8.2: Not applicable to this system |  |
| Install pam_pwquality Package `package_pam_pwquality_installed` | Medium | Passed | CIS 5.3.1.3: Passed |  |
| Configure the Use of the pam_faillock.so Module in the /etc/pam.d/password-auth File. `account_password_pam_faillock_password_auth` | Medium | Passed | CIS 5.3.2.2: Passed |  |
| Configure the Use of the pam_faillock.so Module in the /etc/pam.d/system-auth File. `account_password_pam_faillock_system_auth` | Medium | Passed | CIS 5.3.2.2: Passed |  |
| Limit Password Reuse: password-auth `accounts_password_pam_pwhistory_remember_password_auth` | Medium | Passed | CIS 5.3.3.3.1: Passed |  |
| Limit Password Reuse: system-auth `accounts_password_pam_pwhistory_remember_system_auth` | Medium | Passed | CIS 5.3.3.3.1: Passed |  |
| Lock Accounts After Failed Password Attempts `accounts_passwords_pam_faillock_deny` | Medium | Passed | CIS 5.3.3.1.1: Passed |  |
| Set Lockout Time for Failed Password Attempts `accounts_passwords_pam_faillock_unlock_time` | Medium | Passed | CIS 5.3.3.1.2: Passed |  |
| Ensure PAM Enforces Password Requirements - Prevent the Use of Dictionary Words `accounts_password_pam_dictcheck` | Medium | Warning | CIS 5.3.3.2.6: Failed |  |
| Ensure PAM Enforces Password Requirements - Minimum Different Characters `accounts_password_pam_difok` | Medium | Warning | CIS 5.3.3.2.1: Failed |  |
| Ensure PAM Enforces Password Requirements - Enforce for root User `accounts_password_pam_enforce_root` | Medium | Warning | CIS 5.3.3.2.7: Failed |  |
| Set Password Maximum Consecutive Repeating Characters `accounts_password_pam_maxrepeat` | Medium | Warning | CIS 5.3.3.2.4: Failed |  |
| Ensure PAM Enforces Password Requirements - Minimum Different Categories `accounts_password_pam_minclass` | Medium | Warning | CIS 5.3.3.2.3: Failed |  |
| Ensure PAM Enforces Password Requirements - Minimum Length `accounts_password_pam_minlen` | Medium | Warning | CIS 5.3.3.2.2: Failed |  |
| Set Password Hashing Algorithm in /etc/libuser.conf `set_password_hashing_algorithm_libuserconf` | Medium | Passed | CIS 5.4.1.4: Passed |  |
| Set Password Hashing Algorithm in /etc/login.defs `set_password_hashing_algorithm_logindefs` | Medium | Passed | CIS 5.4.1.4: Passed |  |
| Set PAM Password Hashing Algorithm - password-auth `set_password_hashing_algorithm_passwordauth` | Medium | Passed | CIS 5.3.3.4.3: Passed |  |
| Set PAM Password Hashing Algorithm - system-auth `set_password_hashing_algorithm_systemauth` | Medium | Passed | CIS 5.3.3.4.3: Passed |  |
| Ensure All Accounts on the System Have Unique User IDs `account_unique_id` | Medium | Passed | CIS 7.2.4: Passed |  |
| Ensure All Groups on the System Have Unique Group ID `group_unique_id` | Medium | Passed | CIS 7.2.5: Passed |  |
| Set Account Expiration Following Inactivity `account_disable_post_pw_expiration` | Medium | Passed | CIS 5.4.1.5: Passed |  |
| Ensure All Accounts on the System Have Unique Names `account_unique_name` | Medium | Passed | CIS 7.2.6: Passed |  |
| Set Password Maximum Age `accounts_maximum_age_login_defs` | Medium | Passed | CIS 5.4.1.1: Passed |  |
| Set Existing Passwords Maximum Age `accounts_password_set_max_life_existing` | Medium | Passed | CIS 5.4.1.1: Passed |  |
| Set Existing Passwords Warning Age `accounts_password_set_warn_age_existing` | Medium | Passed | CIS 5.4.1.3: Passed |  |
| Set Password Warning Age `accounts_password_warn_age_login_defs` | Medium | Passed | CIS 5.4.1.3: Passed |  |
| Set existing passwords a period of inactivity before they been locked `accounts_set_post_pw_existing` | Medium | Passed | CIS 5.4.1.5: Passed |  |
| Verify All Account Password Hashes are Shadowed `accounts_password_all_shadowed` | Medium | Passed | CIS 7.2.1: Passed |  |
| Ensure all users last password change date is in the past `accounts_password_last_change_is_in_past` | Medium | Passed | CIS 5.4.1.6: Passed |  |
| All GIDs referenced in /etc/passwd must be defined in /etc/group `gid_passwd_group_same` | Low | Passed | CIS 7.2.3: Passed |  |
| Prevent Login to Accounts With Empty Password `no_empty_passwords` | High | Passed | CIS 5.3.3.4.1: Passed |  |
| Ensure There Are No Accounts With Blank or Null Passwords `no_empty_passwords_etc_shadow` | High | Passed | CIS 7.2.2: Passed |  |
| Verify No .forward Files Exist `no_forward_files` | Medium | Passed | CIS 7.2.9: Passed |  |
| Verify No netrc Files Exist `no_netrc_files` | Medium | Passed | CIS 7.2.9: Passed |  |
| Verify Only Root Has UID 0 `accounts_no_uid_except_zero` | High | Passed | CIS 5.4.2.1: Passed |  |
| Verify Root Has A Primary GID 0 `accounts_root_gid_zero` | High | Passed | CIS 5.4.2.2: Passed |  |
| Ensure the Group Used by pam_wheel.so Module Exists on System and is Empty `ensure_pam_wheel_group_empty` | Medium | Passed | CIS 5.2.7: Passed |  |
| Ensure Authentication Required for Single User Mode `ensure_root_password_configured` | Medium | Warning | CIS 5.4.2.4: Failed |  |
| Ensure that System Accounts Are Locked `no_password_auth_for_systemaccounts` | Medium | Passed | CIS 5.4.2.7: Passed |  |
| Ensure that System Accounts Do Not Run a Shell Upon Login `no_shelllogin_for_systemaccounts` | Medium | Passed | CIS 5.4.2.7: Passed |  |
| Enforce Usage of pam_wheel with Group Parameter for su Authentication `use_pam_wheel_group_for_su` | Medium | Passed | CIS 5.2.7: Passed |  |
| Set Interactive Session Timeout `accounts_tmout` | Medium | Warning | CIS 5.4.3.2: Failed |  |
| User Initialization Files Must Be Group-Owned By The Primary Group `accounts_user_dot_group_ownership` | Medium | Passed | CIS 7.2.9: Passed |  |
| User Initialization Files Must Not Run World-Writable Programs `accounts_user_dot_no_world_writable_programs` | Medium | Passed | CIS 7.2.9: Passed |  |
| User Initialization Files Must Be Owned By the Primary User `accounts_user_dot_user_ownership` | Medium | Passed | CIS 7.2.9: Passed |  |
| All Interactive Users Home Directories Must Exist `accounts_user_interactive_home_directory_exists` | Medium | Passed | CIS 7.2.8: Passed |  |
| Ensure All User Initialization Files Have Mode 0740 Or Less Permissive `file_permission_user_init_files` | Medium | Warning | CIS 7.2.9: Failed |  |
| All Interactive User Home Directories Must Have mode 0750 Or Less Permissive `file_permissions_home_directories` | Medium | Passed | CIS 7.2.8: Passed |  |
| Ensure that Root's Path Does Not Include World or Group-Writable Directories `accounts_root_path_dirs_no_write` | Medium | Passed | CIS 5.4.2.5: Passed |  |
| Ensure that Root's Path Does Not Include Relative Paths or Null Directories `root_path_no_dot` | Info | Passed | CIS 5.4.2.5: Passed |  |
| Ensure the Default Bash Umask is Set Correctly `accounts_umask_etc_bashrc` | Medium | Warning | CIS 5.4.3.3: Failed |  |
| Ensure the Default Umask is Set Correctly in login.defs `accounts_umask_etc_login_defs` | Medium | Warning | CIS 5.4.3.3: Failed |  |
| Ensure the Default Umask is Set Correctly in /etc/profile `accounts_umask_etc_profile` | Medium | Warning | CIS 5.4.3.3: Failed |  |
| Verify /boot/grub2/grub.cfg Group Ownership `file_groupowner_grub2_cfg` | Medium | Passed | CIS 1.4.2: Passed |  |
| Verify /boot/grub2/user.cfg Group Ownership `file_groupowner_user_cfg` | Medium | Passed | CIS 1.4.2: Passed |  |
| Verify /boot/grub2/grub.cfg User Ownership `file_owner_grub2_cfg` | Medium | Passed | CIS 1.4.2: Passed |  |
| Verify /boot/grub2/user.cfg User Ownership `file_owner_user_cfg` | Medium | Passed | CIS 1.4.2: Passed |  |
| Verify /boot/grub2/grub.cfg Permissions `file_permissions_grub2_cfg` | Medium | Passed | CIS 1.4.2: Passed |  |
| Verify /boot/grub2/user.cfg Permissions `file_permissions_user_cfg` | Medium | Passed | CIS 1.4.2: Passed |  |
| Set Boot Loader Password in grub2 `grub2_password` | High | Warning | CIS 1.4.1: Failed |  |
| Ensure Log Files Are Owned By Appropriate Group `rsyslog_files_groupownership` | Medium | Passed | CIS 6.2.4.1: Passed |  |
| Ensure Log Files Are Owned By Appropriate User `rsyslog_files_ownership` | Medium | Passed | CIS 6.2.4.1: Passed |  |
| Ensure System Log Files Have Correct Permissions `rsyslog_files_permissions` | Medium | Passed | CIS 6.2.4.1: Passed |  |
| Install systemd-journal-remote Package `package_systemd-journal-remote_installed` | Medium | Passed | CIS 6.2.2.1.1: Passed |  |
| Enable systemd-journald Service `service_systemd-journald_enabled` | Medium | Passed | CIS 6.2.1.1: Passed |  |
| Ensure journald is configured to compress large log files `journald_compress` | Medium | Warning | CIS 6.2.2.3: Failed |  |
| Ensure journald is configured to write log files to persistent disk `journald_storage` | Medium | Warning | CIS 6.2.2.4: Failed |  |
| Disable systemd-journal-remote Socket `socket_systemd-journal-remote_disabled` | Medium | Passed | CIS 6.2.2.1.4: Passed |  |
| Install firewalld Package `package_firewalld_installed` | Medium | Passed | CIS 4.1.2: Passed |  |
| Verify firewalld Enabled `service_firewalld_enabled` | Medium | Passed | CIS 4.1.2: Passed |  |
| Configure Firewalld to Restrict Loopback Traffic `firewalld_loopback_traffic_restricted` | Medium | Warning | CIS 4.2.2: Failed |  |
| Configure Firewalld to Trust Loopback Traffic `firewalld_loopback_traffic_trusted` | Medium | Warning | CIS 4.2.2: Failed |  |
| Configure Accepting Router Advertisements on All IPv6 Interfaces `sysctl_net_ipv6_conf_all_accept_ra` | Medium | Passed | CIS 3.3.11: Passed |  |
| Disable Accepting ICMP Redirects for All IPv6 Interfaces `sysctl_net_ipv6_conf_all_accept_redirects` | Medium | Passed | CIS 3.3.5: Passed |  |
| Disable Kernel Parameter for Accepting Source-Routed Packets on all IPv6 Interfaces `sysctl_net_ipv6_conf_all_accept_source_route` | Medium | Passed | CIS 3.3.8: Passed |  |
| Disable Kernel Parameter for IPv6 Forwarding `sysctl_net_ipv6_conf_all_forwarding` | Medium | Passed | CIS 3.3.1: Passed |  |
| Disable Accepting Router Advertisements on all IPv6 Interfaces by Default `sysctl_net_ipv6_conf_default_accept_ra` | Medium | Passed | CIS 3.3.11: Passed |  |
| Disable Kernel Parameter for Accepting ICMP Redirects by Default on IPv6 Interfaces `sysctl_net_ipv6_conf_default_accept_redirects` | Medium | Passed | CIS 3.3.5: Passed |  |
| Disable Kernel Parameter for Accepting Source-Routed Packets on IPv6 Interfaces by Default `sysctl_net_ipv6_conf_default_accept_source_route` | Medium | Passed | CIS 3.3.8: Passed |  |
| Disable Accepting ICMP Redirects for All IPv4 Interfaces `sysctl_net_ipv4_conf_all_accept_redirects` | Medium | Passed | CIS 3.3.5: Passed |  |
| Disable Kernel Parameter for Accepting Source-Routed Packets on all IPv4 Interfaces `sysctl_net_ipv4_conf_all_accept_source_route` | Medium | Passed | CIS 3.3.8: Passed |  |
| Enable Kernel Parameter to Log Martian Packets on all IPv4 Interfaces `sysctl_net_ipv4_conf_all_log_martians` | Info | Passed | CIS 3.3.9: Passed |  |
| Enable Kernel Parameter to Use Reverse Path Filtering on all IPv4 Interfaces `sysctl_net_ipv4_conf_all_rp_filter` | Medium | Passed | CIS 3.3.7: Passed |  |
| Disable Kernel Parameter for Accepting Secure ICMP Redirects on all IPv4 Interfaces `sysctl_net_ipv4_conf_all_secure_redirects` | Medium | Passed | CIS 3.3.6: Passed |  |
| Disable Kernel Parameter for Accepting ICMP Redirects by Default on IPv4 Interfaces `sysctl_net_ipv4_conf_default_accept_redirects` | Medium | Passed | CIS 3.3.5: Passed |  |
| Disable Kernel Parameter for Accepting Source-Routed Packets on IPv4 Interfaces by Default `sysctl_net_ipv4_conf_default_accept_source_route` | Medium | Passed | CIS 3.3.8: Passed |  |
| Enable Kernel Parameter to Log Martian Packets on all IPv4 Interfaces by Default `sysctl_net_ipv4_conf_default_log_martians` | Info | Passed | CIS 3.3.9: Passed |  |
| Enable Kernel Parameter to Use Reverse Path Filtering on all IPv4 Interfaces by Default `sysctl_net_ipv4_conf_default_rp_filter` | Medium | Passed | CIS 3.3.7: Passed |  |
| Configure Kernel Parameter for Accepting Secure Redirects By Default `sysctl_net_ipv4_conf_default_secure_redirects` | Medium | Passed | CIS 3.3.6: Passed |  |
| Enable Kernel Parameter to Ignore ICMP Broadcast Echo Requests on IPv4 Interfaces `sysctl_net_ipv4_icmp_echo_ignore_broadcasts` | Medium | Passed | CIS 3.3.4: Passed |  |
| Enable Kernel Parameter to Ignore Bogus ICMP Error Responses on IPv4 Interfaces `sysctl_net_ipv4_icmp_ignore_bogus_error_responses` | Info | Passed | CIS 3.3.3: Passed |  |
| Enable Kernel Parameter to Use TCP Syncookies on Network Interfaces `sysctl_net_ipv4_tcp_syncookies` | Medium | Passed | CIS 3.3.10: Passed |  |
| Disable Kernel Parameter for Sending ICMP Redirects on all IPv4 Interfaces `sysctl_net_ipv4_conf_all_send_redirects` | Medium | Passed | CIS 3.3.2: Passed |  |
| Disable Kernel Parameter for Sending ICMP Redirects on all IPv4 Interfaces by Default `sysctl_net_ipv4_conf_default_send_redirects` | Medium | Passed | CIS 3.3.2: Passed |  |
| Disable Kernel Parameter for IP Forwarding on IPv4 Interfaces `sysctl_net_ipv4_ip_forward` | Medium | Passed | CIS 3.3.1: Passed |  |
| Install nftables Package `package_nftables_installed` | Medium | Passed | CIS 4.1.1: Passed |  |
| Verify nftables Service is Disabled `service_nftables_disabled` | Medium | Passed | CIS 4.1.2: Passed |  |
| Disable Bluetooth Service `service_bluetooth_disabled` | Medium | Passed | CIS 3.1.3: Passed |  |
| Deactivate Wireless Network Interfaces `wireless_disable_interfaces` | Medium | Skipped | CIS 3.1.2: Not applicable to this system |  |
| Verify that All World-Writable Directories Have Sticky Bits Set `dir_perms_world_writable_sticky_bits` | Medium | Passed | CIS 7.1.11: Passed |  |
| Ensure No World-Writable Files Exist `file_permissions_unauthorized_world_writable` | Medium | Warning | CIS 7.1.11: Failed |  |
| Ensure All Files Are Owned by a Group `file_permissions_ungroupowned` | Medium | Passed | CIS 7.1.12: Passed |  |
| Ensure All Files Are Owned by a User `no_files_unowned_by_user` | Medium | Passed | CIS 7.1.12: Passed |  |
| Verify Permissions and Ownership of Old Passwords File `file_etc_security_opasswd` | Medium | Passed | CIS 7.1.10: Passed |  |
| Verify Group Who Owns Backup group File `file_groupowner_backup_etc_group` | Medium | Passed | CIS 7.1.4: Passed |  |
| Verify Group Who Owns Backup gshadow File `file_groupowner_backup_etc_gshadow` | Medium | Passed | CIS 7.1.8: Passed |  |
| Verify Group Who Owns Backup passwd File `file_groupowner_backup_etc_passwd` | Medium | Passed | CIS 7.1.2: Passed |  |
| Verify User Who Owns Backup shadow File `file_groupowner_backup_etc_shadow` | Medium | Passed | CIS 7.1.6: Passed |  |
| Verify Group Who Owns group File `file_groupowner_etc_group` | Medium | Passed | CIS 7.1.3: Passed |  |
| Verify Group Who Owns gshadow File `file_groupowner_etc_gshadow` | Medium | Passed | CIS 7.1.7: Passed |  |
| Verify Group Who Owns passwd File `file_groupowner_etc_passwd` | Medium | Passed | CIS 7.1.1: Passed |  |
| Verify Group Who Owns shadow File `file_groupowner_etc_shadow` | Medium | Passed | CIS 7.1.5: Passed |  |
| Verify Group Who Owns /etc/shells File `file_groupowner_etc_shells` | Medium | Passed | CIS 7.1.9: Passed |  |
| Verify User Who Owns Backup group File `file_owner_backup_etc_group` | Medium | Passed | CIS 7.1.4: Passed |  |
| Verify User Who Owns Backup gshadow File `file_owner_backup_etc_gshadow` | Medium | Passed | CIS 7.1.8: Passed |  |
| Verify User Who Owns Backup passwd File `file_owner_backup_etc_passwd` | Medium | Passed | CIS 7.1.2: Passed |  |
| Verify Group Who Owns Backup shadow File `file_owner_backup_etc_shadow` | Medium | Passed | CIS 7.1.6: Passed |  |
| Verify User Who Owns group File `file_owner_etc_group` | Medium | Passed | CIS 7.1.3: Passed |  |
| Verify User Who Owns gshadow File `file_owner_etc_gshadow` | Medium | Passed | CIS 7.1.7: Passed |  |
| Verify User Who Owns passwd File `file_owner_etc_passwd` | Medium | Passed | CIS 7.1.1: Passed |  |
| Verify User Who Owns shadow File `file_owner_etc_shadow` | Medium | Passed | CIS 7.1.5: Passed |  |
| Verify Who Owns /etc/shells File `file_owner_etc_shells` | Medium | Passed | CIS 7.1.9: Passed |  |
| Verify Permissions on Backup group File `file_permissions_backup_etc_group` | Medium | Passed | CIS 7.1.4: Passed |  |
| Verify Permissions on Backup gshadow File `file_permissions_backup_etc_gshadow` | Medium | Passed | CIS 7.1.8: Passed |  |
| Verify Permissions on Backup passwd File `file_permissions_backup_etc_passwd` | Medium | Passed | CIS 7.1.2: Passed |  |
| Verify Permissions on Backup shadow File `file_permissions_backup_etc_shadow` | Medium | Passed | CIS 7.1.6: Passed |  |
| Verify Permissions on group File `file_permissions_etc_group` | Medium | Passed | CIS 7.1.3: Passed |  |
| Verify Permissions on gshadow File `file_permissions_etc_gshadow` | Medium | Passed | CIS 7.1.7: Passed |  |
| Verify Permissions on passwd File `file_permissions_etc_passwd` | Medium | Passed | CIS 7.1.1: Passed |  |
| Verify Permissions on shadow File `file_permissions_etc_shadow` | Medium | Passed | CIS 7.1.5: Passed |  |
| Verify Permissions on /etc/shells File `file_permissions_etc_shells` | Medium | Passed | CIS 7.1.9: Passed |  |
| Disable the Automounter `service_autofs_disabled` | Medium | Skipped | CIS 2.1.1: Not applicable to this system |  |
| Disable Mounting of cramfs `kernel_module_cramfs_disabled` | Low | Passed | CIS 1.1.1.1: Passed |  |
| Disable Mounting of freevxfs `kernel_module_freevxfs_disabled` | Low | Passed | CIS 1.1.1.2: Passed |  |
| Disable Mounting of hfs `kernel_module_hfs_disabled` | Low | Passed | CIS 1.1.1.3: Passed |  |
| Disable Mounting of hfsplus `kernel_module_hfsplus_disabled` | Low | Passed | CIS 1.1.1.4: Passed |  |
| Disable Mounting of jffs2 `kernel_module_jffs2_disabled` | Low | Passed | CIS 1.1.1.5: Passed |  |
| Disable Modprobe Loading of USB Storage Driver `kernel_module_usb-storage_disabled` | Medium | Passed | CIS 1.1.1.8: Passed |  |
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
| Disable core dump backtraces `coredump_disable_backtraces` | Medium | Passed | CIS 1.5.3: Passed |  |
| Disable storing core dump `coredump_disable_storage` | Medium | Passed | CIS 1.5.4: Passed |  |
| Enable Randomized Layout of Virtual Address Space `sysctl_kernel_randomize_va_space` | Medium | Passed | CIS 1.5.1: Passed |  |
| Install libselinux Package `package_libselinux_installed` | High | Passed | CIS 1.3.1.1: Passed |  |
| Uninstall mcstrans Package `package_mcstrans_removed` | Low | Passed | CIS 1.3.1.7: Passed |  |
| Uninstall setroubleshoot Package `package_setroubleshoot_removed` | Low | Passed | CIS 1.3.1.8: Passed |  |
| Ensure SELinux Not Disabled in /etc/default/grub `grub2_enable_selinux` | Medium | Passed | CIS 1.3.1.2: Passed |  |
| Ensure SELinux is Not Disabled `selinux_not_disabled` | High | Passed | CIS 1.3.1.4: Passed |  |
| Configure SELinux Policy `selinux_policytype` | Medium | Passed | CIS 1.3.1.3: Passed |  |
| Disable Avahi Server Software `service_avahi-daemon_disabled` | Medium | Skipped | CIS 2.1.2: Not applicable to this system |  |
| Install the cron service `package_cron_installed` | Medium | Warning | CIS 2.4.1.1: Failed |  |
| Enable cron Service `service_crond_enabled` | Medium | Passed | CIS 2.4.1.1: Passed |  |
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
| Ensure that /etc/at.deny does not exist `file_at_deny_not_exist` | Medium | Passed | CIS 2.4.2.1: Passed |  |
| Ensure that /etc/cron.allow exists `file_cron_allow_exists` | Medium | Passed | CIS 2.4.1.8: Passed |  |
| Ensure that /etc/cron.deny does not exist `file_cron_deny_not_exist` | Medium | Passed | CIS 2.4.1.8: Passed |  |
| Verify Group Who Owns /etc/at.allow file `file_groupowner_at_allow` | Medium | Passed | CIS 2.4.2.1: Passed |  |
| Verify Group Who Owns /etc/cron.allow file `file_groupowner_cron_allow` | Medium | Passed | CIS 2.4.1.8: Passed |  |
| Verify User Who Owns /etc/cron.allow file `file_owner_cron_allow` | Medium | Passed | CIS 2.4.1.8: Passed |  |
| Verify Permissions on /etc/at.allow file `file_permissions_at_allow` | Medium | Passed | CIS 2.4.2.1: Passed |  |
| Verify Permissions on /etc/cron.allow file `file_permissions_cron_allow` | Medium | Passed | CIS 2.4.1.8: Passed |  |
| Uninstall DHCP Server Package `package_dhcp_removed` | Medium | Passed | CIS 2.1.3: Passed |  |
| Uninstall dnsmasq Package `package_dnsmasq_removed` | Low | Passed | CIS 2.1.5: Passed |  |
| Uninstall bind Package `package_bind_removed` | Low | Passed | CIS 2.1.4: Passed |  |
| Remove ftp Package `package_ftp_removed` | Low | Passed | CIS 2.2.1: Passed |  |
| Uninstall vsftpd Package `package_vsftpd_removed` | High | Passed | CIS 2.1.7: Passed |  |
| Uninstall httpd Package `package_httpd_removed` | Info | Passed | CIS 2.1.18: Passed |  |
| Uninstall nginx Package `package_nginx_removed` | Info | Passed | CIS 2.1.18: Passed |  |
| Uninstall cyrus-imapd Package `package_cyrus-imapd_removed` | Info | Passed | CIS 2.1.8: Passed |  |
| Uninstall dovecot Package `package_dovecot_removed` | Info | Passed | CIS 2.1.8: Passed |  |
| Ensure Mail Transfer Agent is not Listening on any non-loopback Address `has_nonlocal_mta` | Medium | Passed | CIS 2.1.21: Passed |  |
| Disable Postfix Network Listening `postfix_network_listening_disabled` | Medium | Skipped | CIS 2.1.21: Not applicable to this system |  |
| Disable rpcbind Service `service_rpcbind_disabled` | Low | Passed | CIS 2.1.12: Passed |  |
| Disable Network File System (nfs) `service_nfs_disabled` | Info | Passed | CIS 2.1.9: Passed |  |
| The Chrony package is installed `package_chrony_installed` | Medium | Passed | CIS 2.3.1: Passed |  |
| A remote time server for Chrony is configured `chronyd_specify_remote_server` | Medium | Passed | CIS 2.3.2: Passed |  |
| Ensure that chronyd is running under chrony user account `chronyd_run_as_chrony_user` | Medium | Passed | CIS 2.3.3: Passed |  |
| Uninstall rsync Package `package_rsync_removed` | Medium | Passed | CIS 2.1.13: Passed |  |
| Uninstall xinetd package if not used by network services `package_xinetd_removed` | Low | Passed | CIS 2.1.19: Passed |  |
| Remove NIS Client `package_ypbind_removed` | Info | Passed | CIS 2.2.3: Passed |  |
| Uninstall ypserv Package `package_ypserv_removed` | High | Passed | CIS 2.1.10: Passed |  |
| Remove Rsh Trust Files `no_rsh_trust_files` | High | Skipped | CIS 7.2.9: Not applicable to this system |  |
| Uninstall telnet-server Package `package_telnet-server_removed` | High | Passed | CIS 2.1.15: Passed |  |
| Remove telnet Clients `package_telnet_removed` | Low | Passed | CIS 2.2.4: Passed |  |
| Uninstall tftp-server Package `package_tftp-server_removed` | High | Passed | CIS 2.1.16: Passed |  |
| Remove tftp Daemon `package_tftp_removed` | Low | Passed | CIS 2.2.5: Passed |  |
| Disable the CUPS Service `service_cups_disabled` | Info | Passed | CIS 2.1.11: Passed |  |
| Uninstall squid Package `package_squid_removed` | Info | Passed | CIS 2.1.17: Passed |  |
| Uninstall Samba Package `package_samba_removed` | Info | Passed | CIS 2.1.6: Passed |  |
| Uninstall net-snmp Package `package_net-snmp_removed` | Info | Passed | CIS 2.1.14: Passed |  |
| Verify Group Who Owns SSH Server config file `file_groupowner_sshd_config` | Medium | Passed | CIS 5.1.1: Passed |  |
| Verify Group Ownership on SSH Server Private *_key Key Files `file_groupownership_sshd_private_key` | Medium | Warning | CIS 5.1.2: Failed |  |
| Verify Group Ownership on SSH Server Public *.pub Key Files `file_groupownership_sshd_pub_key` | Medium | Passed | CIS 5.1.3: Passed |  |
| Verify Owner on SSH Server config file `file_owner_sshd_config` | Medium | Passed | CIS 5.1.1: Passed |  |
| Verify Ownership on SSH Server Private *_key Key Files `file_ownership_sshd_private_key` | Medium | Passed | CIS 5.1.2: Passed |  |
| Verify Ownership on SSH Server Public *.pub Key Files `file_ownership_sshd_pub_key` | Medium | Passed | CIS 5.1.3: Passed |  |
| Verify Permissions on SSH Server config file `file_permissions_sshd_config` | Medium | Passed | CIS 5.1.1: Passed |  |
| Verify Permissions on SSH Server Private *_key Key Files `file_permissions_sshd_private_key` | Medium | Warning | CIS 5.1.2: Failed |  |
| Verify Permissions on SSH Server Public *.pub Key Files `file_permissions_sshd_pub_key` | Medium | Passed | CIS 5.1.3: Passed |  |
| Set SSH Client Alive Count Max `sshd_set_keepalive` | Medium | Warning | CIS 5.1.9: Failed |  |
| Set SSH Client Alive Interval `sshd_set_idle_timeout` | Medium | Warning | CIS 5.1.9: Failed |  |
| Disable Host-Based Authentication `disable_host_auth` | Medium | Passed | CIS 5.1.12: Passed |  |
| Disable SSH Access via Empty Passwords `sshd_disable_empty_passwords` | High | Passed | CIS 5.1.19: Passed |  |
| Disable SSH Support for .rhosts Files `sshd_disable_rhosts` | Medium | Passed | CIS 5.1.13: Passed |  |
| Disable SSH Root Login `sshd_disable_root_login` | Medium | Passed | CIS 5.1.20: Passed |  |
| Do Not Allow SSH Environment Options `sshd_do_not_permit_user_env` | Medium | Passed | CIS 5.1.21: Passed |  |
| Enable PAM `sshd_enable_pam` | Medium | Passed | CIS 5.1.22: Passed |  |
| Enable SSH Warning Banner `sshd_enable_warning_banner_net` | Medium | Passed | CIS 5.1.8: Passed |  |
| Limit Users' SSH Access `sshd_limit_user_access` | Info | Passed | CIS 5.1.7: Passed |  |
| Ensure SSH LoginGraceTime is configured `sshd_set_login_grace_time` | Medium | Passed | CIS 5.1.14: Passed |  |
| Set SSH Daemon LogLevel to VERBOSE `sshd_set_loglevel_verbose` | Medium | Warning | CIS 5.1.15: Failed |  |
| Set SSH authentication attempt limit `sshd_set_max_auth_tries` | Medium | Passed | CIS 5.1.16: Passed |  |
| Set SSH MaxSessions limit `sshd_set_max_sessions` | Medium | Passed | CIS 5.1.18: Passed |  |
| Ensure SSH MaxStartups is configured `sshd_set_maxstartups` | Medium | Passed | CIS 5.1.17: Passed |  |
| Use Only Strong Key Exchange algorithms `sshd_use_strong_kex` | Medium | Warning | CIS 5.1.5: Failed |  |
| Use Only Strong MACs `sshd_use_strong_macs` | Medium | Warning | CIS 5.1.6: Failed |  |

#### CIS AlmaLinux OS 9 Benchmark for Level 2 - Server (OpenSCAP)

| Property | Value |
|---|---|
| content | SCAP Security Guide 0.1.82 |
| profile | cis |
| rules listed | those the other profile's suite does not list with the same result; the score counts every rule |
| score | 73.6%, passed / (passed + failed) |

| Check | Severity | Outcome | Detail | Metrics |
|---|---|---|---|---|
| The image's score against CIS AlmaLinux OS 9 Benchmark for Level 2 - Server, reported and not gated `score` | Info | Passed | 270 of 367 rules passed: 73.6%, counting rules with an exception as failed | rules_failed=97, rules_passed=270, score_percent=73.6 |
| Ensure /home Located On Separate Partition `partition_for_home` | Low | Passed | CIS 1.1.2.3.1: Passed |  |
| Ensure /var Located On Separate Partition `partition_for_var` | Low | Passed | CIS 1.1.2.4.1: Passed |  |
| Ensure /var/log Located On Separate Partition `partition_for_var_log` | Low | Passed | CIS 1.1.2.6.1: Passed |  |
| Ensure /var/log/audit Located On Separate Partition `partition_for_var_log_audit` | Low | Passed | CIS 1.1.2.7.1: Passed |  |
| Ensure /var/tmp Located On Separate Partition `partition_for_var_tmp` | Medium | Passed | CIS 1.1.2.5.1: Passed |  |
| Remove the GDM Package Group `package_gdm_removed` | Medium | Skipped | CIS 1.8.1: Not applicable to this system |  |
| Ensure Users Re-Authenticate for Privilege Escalation - sudo `sudo_require_authentication` | Medium | Passed | CIS 5.2.4: Passed |  |
| Configure the root Account for Failed Password Attempts `accounts_passwords_pam_faillock_deny_root` | Medium | Warning | CIS 5.3.3.1.3: Failed |  |
| Set Password Minimum Age `accounts_minimum_age_login_defs` | Medium | Warning | CIS 5.4.1.2: Failed |  |
| Set Existing Passwords Minimum Age `accounts_password_set_min_life_existing` | Medium | Warning | CIS 5.4.1.2: Failed |  |
| Disable DCCP Support `kernel_module_dccp_disabled` | Medium | Warning | CIS 3.2.1: Failed |  |
| Disable RDS Support `kernel_module_rds_disabled` | Low | Warning | CIS 3.2.3: Failed |  |
| Disable SCTP Support `kernel_module_sctp_disabled` | Medium | Warning | CIS 3.2.4: Failed |  |
| Disable TIPC Support `kernel_module_tipc_disabled` | Low | Warning | CIS 3.2.2: Failed |  |
| Disable Mounting of squashfs `kernel_module_squashfs_disabled` | Low | Passed | CIS 1.1.1.6: Passed |  |
| Disable Mounting of udf `kernel_module_udf_disabled` | Low | Passed | CIS 1.1.1.7: Passed |  |
| Ensure SELinux State is Enforcing `selinux_state` | High | Passed | CIS 1.3.1.5: Passed |  |
| Ensure LDAP client is not installed `package_openldap-clients_removed` | Low | Passed | CIS 2.2.2: Passed |  |
| Disable GSSAPI Authentication `sshd_disable_gssapi_auth` | Medium | Warning | CIS 5.1.11: Failed |  |
| Remove the X Windows Package Group `package_xorg-x11-server-common_removed` | Medium | Passed | CIS 2.1.20: Passed |  |
| Disable Graphical Environment Startup By Setting Default Target `xwindows_runlevel_target` | Medium | Passed | CIS 2.1.20: Passed |  |
| Ensure the audit-libs package as a part of audit Subsystem is Installed `package_audit-libs_installed` | Medium | Passed | CIS 6.3.1.1: Passed |  |
| Ensure the audit Subsystem is Installed `package_audit_installed` | Medium | Passed | CIS 6.3.1.1: Passed |  |
| Enable auditd Service `service_auditd_enabled` | Medium | Passed | CIS 6.3.1.4: Passed |  |
| Enable Auditing for Processes Which Start Prior to the Audit Daemon `grub2_audit_argument` | Low | Warning | CIS 6.3.1.2: Failed |  |
| Extend Audit Backlog Limit for the Audit Daemon `grub2_audit_backlog_limit_argument` | Low | Warning | CIS 6.3.1.3: Failed |  |
| Make the auditd Configuration Immutable `audit_rules_immutable` | Medium | Warning | CIS 6.3.3.20: Failed |  |
| Record Events that Modify the System's Mandatory Access Controls `audit_rules_mac_modification` | Medium | Warning | CIS 6.3.3.14: Failed |  |
| Record Events that Modify the System's Mandatory Access Controls in usr/share `audit_rules_mac_modification_usr_share` | Medium | Warning | CIS 6.3.3.14: Failed |  |
| Ensure auditd Collects Information on Exporting to Media (successful) `audit_rules_media_export` | Medium | Warning | CIS 6.3.3.10: Failed |  |
| Record Events that Modify the System's Network Environment `audit_rules_networkconfig_modification` | Medium | Warning | CIS 6.3.3.5: Failed |  |
| Record Events that Modify the System's Network Environment - /etc/sysconfig/network-scripts `audit_rules_networkconfig_modification_network_scripts` | Medium | Warning | CIS 6.3.3.5: Failed |  |
| Record Attempts to Alter Process and Session Initiation Information `audit_rules_session_events` | Medium | Warning | CIS 6.3.3.11: Failed |  |
| Record Events When Executables Are Run As Another User `audit_rules_suid_auid_privilege_function` | Medium | Warning | CIS 6.3.3.2: Failed |  |
| Ensure auditd Collects System Administrator Actions `audit_rules_sysadmin_actions` | Medium | Warning | CIS 6.3.3.1: Failed |  |
| Record Events that Modify User/Group Information - /etc/group `audit_rules_usergroup_modification_group` | Medium | Warning | CIS 6.3.3.8: Failed |  |
| Record Events that Modify User/Group Information - /etc/gshadow `audit_rules_usergroup_modification_gshadow` | Medium | Warning | CIS 6.3.3.8: Failed |  |
| Record Events that Modify User/Group Information - /etc/security/opasswd `audit_rules_usergroup_modification_opasswd` | Medium | Warning | CIS 6.3.3.8: Failed |  |
| Record Events that Modify User/Group Information - /etc/passwd `audit_rules_usergroup_modification_passwd` | Medium | Warning | CIS 6.3.3.8: Failed |  |
| Record Events that Modify User/Group Information - /etc/shadow `audit_rules_usergroup_modification_shadow` | Medium | Warning | CIS 6.3.3.8: Failed |  |
| Record Attempts to perform maintenance activities `audit_sudo_log_events` | Medium | Warning | CIS 6.3.3.3: Failed |  |
| System Audit Logs Must Have Mode 0750 or Less Permissive `directory_permissions_var_log_audit` | Medium | Passed | CIS 6.3.4.1: Passed |  |
| System Audit Logs Must Be Group Owned By Root `file_group_ownership_var_log_audit` | Medium | Passed | CIS 6.3.4.4: Passed |  |
| Audit Configuration Files Must Be Owned By Group root `file_groupownership_audit_configuration` | Medium | Passed | CIS 6.3.4.7: Passed |  |
| Audit Configuration Files Must Be Owned By Root `file_ownership_audit_configuration` | Medium | Passed | CIS 6.3.4.6: Passed |  |
| System Audit Logs Must Be Owned By Root `file_ownership_var_log_audit_stig` | Medium | Passed | CIS 6.3.4.3: Passed |  |
| Audit Configuration Files Permissions are 640 or More Restrictive `file_permissions_audit_configuration` | Medium | Passed | CIS 6.3.4.5: Passed |  |
| System Audit Logs Must Have Mode 0640 or Less Permissive `file_permissions_var_log_audit` | Medium | Passed | CIS 6.3.4.2: Passed |  |
| Record Events that Modify the System's Discretionary Access Controls - chmod `audit_rules_dac_modification_chmod` | Medium | Warning | CIS 6.3.3.9: Failed |  |
| Record Events that Modify the System's Discretionary Access Controls - chown `audit_rules_dac_modification_chown` | Medium | Warning | CIS 6.3.3.9: Failed |  |
| Record Events that Modify the System's Discretionary Access Controls - fchmod `audit_rules_dac_modification_fchmod` | Medium | Warning | CIS 6.3.3.9: Failed |  |
| Record Events that Modify the System's Discretionary Access Controls - fchmodat `audit_rules_dac_modification_fchmodat` | Medium | Warning | CIS 6.3.3.9: Failed |  |
| Record Events that Modify the System's Discretionary Access Controls - fchown `audit_rules_dac_modification_fchown` | Medium | Warning | CIS 6.3.3.9: Failed |  |
| Record Events that Modify the System's Discretionary Access Controls - fchownat `audit_rules_dac_modification_fchownat` | Medium | Warning | CIS 6.3.3.9: Failed |  |
| Record Events that Modify the System's Discretionary Access Controls - fremovexattr `audit_rules_dac_modification_fremovexattr` | Medium | Warning | CIS 6.3.3.9: Failed |  |
| Record Events that Modify the System's Discretionary Access Controls - fsetxattr `audit_rules_dac_modification_fsetxattr` | Medium | Warning | CIS 6.3.3.9: Failed |  |
| Record Events that Modify the System's Discretionary Access Controls - lchown `audit_rules_dac_modification_lchown` | Medium | Warning | CIS 6.3.3.9: Failed |  |
| Record Events that Modify the System's Discretionary Access Controls - lremovexattr `audit_rules_dac_modification_lremovexattr` | Medium | Warning | CIS 6.3.3.9: Failed |  |
| Record Events that Modify the System's Discretionary Access Controls - lsetxattr `audit_rules_dac_modification_lsetxattr` | Medium | Warning | CIS 6.3.3.9: Failed |  |
| Record Events that Modify the System's Discretionary Access Controls - removexattr `audit_rules_dac_modification_removexattr` | Medium | Warning | CIS 6.3.3.9: Failed |  |
| Record Events that Modify the System's Discretionary Access Controls - setxattr `audit_rules_dac_modification_setxattr` | Medium | Warning | CIS 6.3.3.9: Failed |  |
| Record Any Attempts to Run chacl `audit_rules_execution_chacl` | Medium | Warning | CIS 6.3.3.17: Failed |  |
| Record Any Attempts to Run setfacl `audit_rules_execution_setfacl` | Medium | Warning | CIS 6.3.3.16: Failed |  |
| Record Any Attempts to Run chcon `audit_rules_execution_chcon` | Medium | Warning | CIS 6.3.3.15: Failed |  |
| Ensure auditd Collects File Deletion Events by User - rename `audit_rules_file_deletion_events_rename` | Medium | Warning | CIS 6.3.3.13: Failed |  |
| Ensure auditd Collects File Deletion Events by User - renameat `audit_rules_file_deletion_events_renameat` | Medium | Warning | CIS 6.3.3.13: Failed |  |
| Ensure auditd Collects File Deletion Events by User - unlink `audit_rules_file_deletion_events_unlink` | Medium | Warning | CIS 6.3.3.13: Failed |  |
| Ensure auditd Collects File Deletion Events by User - unlinkat `audit_rules_file_deletion_events_unlinkat` | Medium | Warning | CIS 6.3.3.13: Failed |  |
| Record Unsuccessful Access Attempts to Files - creat `audit_rules_unsuccessful_file_modification_creat` | Medium | Warning | CIS 6.3.3.7: Failed |  |
| Record Unsuccessful Access Attempts to Files - ftruncate `audit_rules_unsuccessful_file_modification_ftruncate` | Medium | Warning | CIS 6.3.3.7: Failed |  |
| Record Unsuccessful Access Attempts to Files - open `audit_rules_unsuccessful_file_modification_open` | Medium | Warning | CIS 6.3.3.7: Failed |  |
| Record Unsuccessful Access Attempts to Files - openat `audit_rules_unsuccessful_file_modification_openat` | Medium | Warning | CIS 6.3.3.7: Failed |  |
| Record Unsuccessful Access Attempts to Files - truncate `audit_rules_unsuccessful_file_modification_truncate` | Medium | Warning | CIS 6.3.3.7: Failed |  |
| Ensure auditd Collects Information on Kernel Module Unloading - create_module `audit_rules_kernel_module_loading_create` | Medium | Warning | CIS 6.3.3.19: Failed |  |
| Ensure auditd Collects Information on Kernel Module Unloading - delete_module `audit_rules_kernel_module_loading_delete` | Medium | Warning | CIS 6.3.3.19: Failed |  |
| Ensure auditd Collects Information on Kernel Module Loading and Unloading - finit_module `audit_rules_kernel_module_loading_finit` | Medium | Warning | CIS 6.3.3.19: Failed |  |
| Ensure auditd Collects Information on Kernel Module Loading - init_module `audit_rules_kernel_module_loading_init` | Medium | Warning | CIS 6.3.3.19: Failed |  |
| Ensure auditd Collects Information on Kernel Module Loading and Unloading - query_module `audit_rules_kernel_module_loading_query` | Medium | Warning | CIS 6.3.3.19: Failed |  |
| Record Attempts to Alter Logon and Logout Events - faillock `audit_rules_login_events_faillock` | Medium | Warning | CIS 6.3.3.12: Failed |  |
| Record Attempts to Alter Logon and Logout Events - lastlog `audit_rules_login_events_lastlog` | Medium | Warning | CIS 6.3.3.12: Failed |  |
| Ensure auditd Collects Information on the Use of Privileged Commands `audit_rules_privileged_commands` | Medium | Warning | CIS 6.3.3.6: Failed |  |
| Ensure auditd Collects Information on the Use of Privileged Commands - kmod `audit_rules_privileged_commands_kmod` | Medium | Warning | CIS 6.3.3.19: Failed |  |
| Ensure auditd Collects Information on the Use of Privileged Commands - usermod `audit_rules_privileged_commands_usermod` | Medium | Warning | CIS 6.3.3.18: Failed |  |
| Record attempts to alter time through adjtimex `audit_rules_time_adjtimex` | Medium | Warning | CIS 6.3.3.4: Failed |  |
| Record Attempts to Alter Time Through clock_settime `audit_rules_time_clock_settime` | Medium | Warning | CIS 6.3.3.4: Failed |  |
| Record attempts to alter time through settimeofday `audit_rules_time_settimeofday` | Medium | Warning | CIS 6.3.3.4: Failed |  |
| Record Attempts to Alter the localtime File `audit_rules_time_watch_localtime` | Medium | Warning | CIS 6.3.3.4: Failed |  |
| Configure auditd Disk Error Action on Disk Error `auditd_data_disk_error_action` | Medium | Warning | CIS 6.3.2.3: Failed |  |
| Configure auditd Disk Full Action when Disk Space Is Full `auditd_data_disk_full_action` | Medium | Warning | CIS 6.3.2.3: Failed |  |
| Configure auditd mail_acct Action on Low Disk Space `auditd_data_retention_action_mail_acct` | Medium | Passed | CIS 6.3.2.4: Passed |  |
| Configure auditd admin_space_left Action on Low Disk Space `auditd_data_retention_admin_space_left_action` | Medium | Warning | CIS 6.3.2.4: Failed |  |
| Configure auditd Max Log File Size `auditd_data_retention_max_log_file` | Medium | Passed | CIS 6.3.2.1: Passed |  |
| Configure auditd max_log_file_action Upon Reaching Maximum Log Size `auditd_data_retention_max_log_file_action` | Medium | Warning | CIS 6.3.2.2: Failed |  |
| Configure auditd space_left Action on Low Disk Space `auditd_data_retention_space_left_action` | Medium | Warning | CIS 6.3.2.4: Failed |  |
| Verify that audit tools are owned by group root `file_groupownership_audit_binaries` | Medium | Passed | CIS 6.3.4.10: Passed |  |
| Verify that audit tools are owned by root `file_ownership_audit_binaries` | Medium | Passed | CIS 6.3.4.9: Passed |  |
| Verify that audit tools Have Mode 0755 or less `file_permissions_audit_binaries` | Medium | Passed | CIS 6.3.4.8: Passed |  |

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
| image | gitlab-runner-rhel-9 |
| run | https://github.com/libre-devops/packer-images/actions/runs/47686192726 |
| target | qemu |

---

Generated 2026-12-06T19:02:35Z by libre_devops.test_results_report. Outcomes: **Failed** and **Error** count against the verdict; Warning is a failure below the severity threshold; Waived is a failure a waiver accepts; Skipped did not run. The JSON report has every field.
