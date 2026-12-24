# Tests of the tools in openvox-ubuntu-24.04 (qemu)

**Passed.** 1 of 1 host passed. 42 checks ran: 42 passed; 13 skipped.

## Hosts

| Host | Label | Platform | Verdict | Passed | Failed | Errors | Warnings | Waived | Skipped | Pass rate |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| test-vm | openvox-ubuntu-24.04 | Ubuntu 24.04 (x86_64) | Passed | 42 | 0 | 0 | 0 | 0 | 13 | 100% |

## All results

### test-vm (openvox-ubuntu-24.04)

Ubuntu 24.04 (x86_64), kernel 6.8.0-163-generic.

#### Microsoft Defender for Endpoint on Linux

| Property | Value |
|---|---|
| app_version | 101.26102.0001 |
| definitions_version | 1.467.144.0 |
| enforcement_level | real_time |
| engine_version | 1.1.27010.1000 |
| fips_enabled | false |
| kernel | 6.8.0-163-generic |
| onboarded | false |
| online | true |
| package | 101.26102.0001-.amd64 |
| profile | release |
| release_ring | Production |
| selinux | disabled |
| supplementary_events_subsystem | ebpf |

| Check | Severity | Outcome | Detail | Metrics |
|---|---|---|---|---|
| Microsoft supports this distribution, version and architecture `supported_platform` | High | Passed | Ubuntu 24.04.5 LTS on x86_64 is supported. |  |
| The kernel is new enough `kernel_supported` | Critical | Passed | Kernel 6.8.0-163-generic. |  |
| systemd manages the host `systemd_present` | Critical | Passed | systemd is PID 1. |  |
| The host meets Microsoft's minimum requirements `system_requirements` | High | Passed | 2 CPUs, 1961 MiB of memory. | cpus=2, memory_total_mib=1960.7 |
| There is room for the next update `disk_space_for_updates` | High | Passed | /opt 8538 MiB free (the install is 385 MiB), /var 4992 MiB free (Defender's data is 207 MiB). | data_mib=207.4, free_opt_mib=8537.8, free_var_mib=4992.0, install_mib=385.1 |
| Real-time protection supports the host's file systems `filesystems_supported` | Medium | Passed | / ext4, /home ext4, /opt ext4, /tmp ext4, /var ext4. |  |
| The clock is synchronised `time_synchronised` | Medium | Passed | NTP synchronised. |  |
| Defender's directories allow programs to run `mounts_allow_exec` | Critical | Passed | /opt and /var are mounted without noexec. |  |
| The kernel supports fanotify with permission events `fanotify_supported` | High | Passed | CONFIG_FANOTIFY and CONFIG_FANOTIFY_ACCESS_PERMISSIONS are on. |  |
| The kernel supports the eBPF event provider `ebpf_supported` | Medium | Passed | Kernel 6.8.0-163-generic meets Microsoft's minimum for the eBPF provider on Ubuntu 24.04, 4.15.0. |  |
| No other product uses fanotify in blocking mode `fanotify_conflicts` | High | Passed | None. |  |
| iptables is installed `iptables_present` | Low | Passed | iptables is installed. |  |
| The mdatp package is installed `agent_installed` | Critical | Passed | mdatp 101.26102.0001- (amd64). |  |
| The expected version of mdatp is installed `agent_version` | Critical | Skipped | No expected version given (mde_linux_checks_expected_version). |  |
| The package is signed with a Microsoft key `package_signature` | High | Skipped | Debian packages keep no signature once installed: check the file's checksum before installing it. |  |
| The package's dependencies are installed `package_dependencies` | High | Passed | Every dependency is installed. |  |
| The package's files are as installed `package_files_intact` | Medium | Passed | No file differs from the package. |  |
| mdatp health answers `health_readable` | Critical | Passed | 39 fields in 26 ms. | health_fields=39, health_seconds=0.026 |
| The mdatp service is running `service_running` | Critical | Passed | mdatp is active (running). |  |
| The mdatp service starts at boot `service_enabled` | Critical | Passed | The unit is enabled. |  |
| The service has not been restarting `no_service_restarts` | High | Passed | No automatic restarts since it was last started, and the same main process throughout. | restarts=0 |
| No Defender process has crashed recently `no_crashes` | High | Passed | No core dumps or crash files in the last 24 h. | crashes=0 |
| The host did not reboot on its own during the checks `no_unexpected_reboot` | Critical | Passed | Same boot throughout. |  |
| The antivirus engine is loaded `engine_loaded` | Critical | Passed | Engine load succeeded (already loaded when the checks started). | seconds_to_load=0.1 |
| Defender has logged no fatal errors recently `error_log` | Info | Passed | 0 fatal or critical entries, 25 errors, 29 warnings logged in the last 24 h. | errors=25, fatal=0, warnings=29 |
| The mdatp service has logged no errors to the journal recently `journal_errors` | Low | Passed | No error entries in the last 24 h. | entries=0 |
| The antivirus runs at the expected enforcement level `enforcement_level` | High | Passed | real_time [managed]. |  |
| Real-time protection is enabled and working `real_time_protection` | Critical | Passed | Enabled: true, available: true, subsystem: fanotify. |  |
| Real-time protection has a working subsystem `real_time_subsystem` | Medium | Passed | Served by fanotify. |  |
| EDR events come from the eBPF provider `supplementary_events` | High | Passed | eBPF. |  |
| No conflicting security software is running `conflicting_applications` | High | Passed | None. |  |
| Cloud-delivered protection is off on a host that cannot reach the cloud `offline_cloud_protection` | High | Skipped | The host is online (mde_linux_checks_online is true). |  |
| The engine's signature is verified before it loads `engine_signature_verification` | Medium | Passed | engine_signature_verification: enabled. |  |
| Defender's folders have the permissions it needs `folder_permissions` | High | Passed | No permission issues in definitions_folder, logs_folder, tmp_folder. |  |
| The antivirus detects the EICAR test file `eicar_detection` | Critical | Passed | Detected as Virus:DOS/EICAR_Test_File and removed in 0.68 s. | detection_seconds=0.676 |
| A quick scan completes `quick_scan` | High | Skipped | mdatp runs on-demand scans only on an onboarded device (it answers "No scan is running"). |  |
| Security intelligence updates from Microsoft `definitions_update` | High | Passed | Already up to date at 1.467.144.0. | duration_seconds=0.49 |
| Security intelligence is up to date `definitions_current` | High | Passed | Status up_to_date, version 1.467.144.0, updated 0.1 h ago. | age_hours=0.12 |
| This version is supported for long enough `product_expiry` | High | Skipped | mdatp reports product_expiration only once the device is onboarded. |  |
| mdatp_managed.json is valid JSON `managed_config_valid` | High | Passed | Valid, with antivirusEngine. |  |
| The agent applies mdatp_managed.json `managed_config_applied` | High | Passed | mdatp shows antivirus_enforcement_level, passive_mode_enabled, real_time_protection_enabled as managed. |  |
| The device is onboarded to Defender for Endpoint `onboarded` | Critical | Skipped | Not expected to be onboarded: no onboarding package on the host and mde_linux_checks_onboarded is false. |  |
| The device is onboarded to the expected organisation `organisation` | Critical | Skipped | No expected organisation given (mde_linux_checks_expected_org_id). |  |
| Defender reports itself healthy `healthy` | Critical | Skipped | A device that is not onboarded never reports healthy. |  |
| Defender reports no health issues `health_issues` | High | Passed | Only "missing license", as expected on a device that is not onboarded. |  |
| The device has an EDR identity `edr_identity` | High | Passed | edr_machine_id 927b7b80639a5503b96c1a934440ab8226c33025. |  |
| No other host in the run shares this device's identity `unique_identity` | Critical | Skipped | Only one host in this run, so there is nothing to compare. |  |
| Defender's cloud services are reachable `cloud_connectivity` | High | Passed | 56 URLs reachable in 30 s, proxy detected: no. | duration_seconds=30.433, urls_failed=0, urls_tested=56 |
| Defender's SELinux policy is loaded `selinux_policy` | Medium | Skipped | SELinux is disabled or absent. |  |
| SELinux has denied Defender nothing recently `selinux_denials` | High | Skipped | SELinux is disabled or absent. |  |
| The SELinux mode did not change `selinux_mode_unchanged` | High | Skipped | SELinux is disabled or absent. |  |
| Defender's memory and CPU use was measured `resource_usage` | Medium | Passed | 3 processes (edr, main, unprivileged): 409 MiB resident, 1.1% CPU over 30 s. | cpu_percent=1.07, memory_mib=409.0, processes=3 |
| Defender's disk use was measured `disk_usage` | Info | Passed | Install 385 MiB, data 207 MiB, logs 1 MiB. | data_mib=207.4, install_mib=385.1, logs_mib=0.9 |
| Defender comes back after a reboot `service_survives_reboot` | Critical | Passed | Back in 15 s: running, enabled, engine loaded, real-time protection available. | seconds_to_load_after_reboot=3.2, seconds_to_protect_after_reboot=12.4, seconds_until_reachable=15.3 |
| The host was compared with its snapshot from before the upgrade `upgrade_compared` | High | Skipped | No snapshot from before an upgrade (mde_linux_checks_compare_to), so there is nothing to compare. |  |

## How it was judged

| Setting | Value |
|---|---|
| Failures that count | Low severity and above (lower ones are warnings) |
| Failures allowed per host | 0 |
| Minimum pass rate per host | None |
| Minimum checks run per host | 1 |
| Failed hosts allowed | 0 |
| Expected checks | None |

## About this run

| Property | Value |
|---|---|
| commit | 207185b96644 |
| image | openvox-ubuntu-24.04 |
| run | https://github.com/libre-devops/packer-images/actions/runs/51482115615 |
| target | qemu |

---

Generated 2026-12-24T01:53:39Z by libre_devops.test_results_report. Outcomes: **Failed** and **Error** count against the verdict; Warning is a failure below the severity threshold; Waived is a failure a waiver accepts; Skipped did not run. The JSON report has every field.
