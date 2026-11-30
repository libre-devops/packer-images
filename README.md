# Test results

The latest results of each image's pipeline on `main`, which CI commits here with [`scripts/publish.sh`](https://github.com/libre-devops/packer-images/blob/main/scripts/publish.sh) after every run that gets as far as the CIS score. Nothing here is edited by hand. Each image's page has its reports, and each run's artifact keeps the HTML pages, JSON and JUnit for 90 days.

| Image | Target | CIS Level 1 Server | CIS Level 2 Server | CIS audit gate | Tools' tests | Measured | Commit |
|---|---|---:|---:|---|---|---|---|
| [azdo-agent-rhel-9](azdo-agent-rhel-9/qemu) | qemu | 89.7% | 73.6% | Passed |  | 30 November 2026 | [`0fd24d0002d5`](https://github.com/libre-devops/packer-images/commit/0fd24d0002d5) |
| [azdo-agent-ubuntu-24.04](azdo-agent-ubuntu-24.04/qemu) | qemu | 88.7% | 85.5% | Passed |  | 30 November 2026 | [`0fd24d0002d5`](https://github.com/libre-devops/packer-images/commit/0fd24d0002d5) |
| [gh-runner-rhel-9](gh-runner-rhel-9/qemu) | qemu | 89.7% | 73.6% | Passed |  | 30 November 2026 | [`0fd24d0002d5`](https://github.com/libre-devops/packer-images/commit/0fd24d0002d5) |
| [gh-runner-ubuntu-24.04](gh-runner-ubuntu-24.04/qemu) | qemu | 88.7% | 85.5% | Passed |  | 30 November 2026 | [`0fd24d0002d5`](https://github.com/libre-devops/packer-images/commit/0fd24d0002d5) |
| [gitlab-runner-rhel-9](gitlab-runner-rhel-9/qemu) | qemu | 89.7% | 73.6% | Passed |  | 30 November 2026 | [`0fd24d0002d5`](https://github.com/libre-devops/packer-images/commit/0fd24d0002d5) |
| [gitlab-runner-ubuntu-24.04](gitlab-runner-ubuntu-24.04/qemu) | qemu | 88.7% | 85.5% | Passed |  | 30 November 2026 | [`0fd24d0002d5`](https://github.com/libre-devops/packer-images/commit/0fd24d0002d5) |
| [openvox-rhel-9](openvox-rhel-9/qemu) | qemu | 89.7% | 73.6% | Passed | Failed | 30 November 2026 | [`0fd24d0002d5`](https://github.com/libre-devops/packer-images/commit/0fd24d0002d5) |
| [openvox-ubuntu-24.04](openvox-ubuntu-24.04/qemu) | qemu | 88.7% | 85.5% | Passed | Passed | 30 November 2026 | [`0fd24d0002d5`](https://github.com/libre-devops/packer-images/commit/0fd24d0002d5) |
| [rhel-9](rhel-9/qemu) | qemu | 90.0% | 73.8% | Passed |  | 30 November 2026 | [`0fd24d0002d5`](https://github.com/libre-devops/packer-images/commit/0fd24d0002d5) |
| [ubuntu-24.04](ubuntu-24.04/qemu) | qemu | 88.7% | 85.5% | Passed |  | 30 November 2026 | [`0fd24d0002d5`](https://github.com/libre-devops/packer-images/commit/0fd24d0002d5) |
