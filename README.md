# fedora-packages

Unofficial Fedora packaging, built on [COPR](https://copr.fedorainfracloud.org/coprs/rtk-rnjn/).
Not affiliated with or endorsed by the upstream projects or Fedora.

## Packages

| Package | Fedora | Arch | COPR | Upstream | Upstream license |
|---------|--------|------|------|----------|------------------|
| [scrcpy](#scrcpy) | 44, 45, Rawhide | x86_64, aarch64 | [rtk-rnjn/scrcpy](https://copr.fedorainfracloud.org/coprs/rtk-rnjn/scrcpy/) | [Genymobile/scrcpy](https://github.com/Genymobile/scrcpy) | Apache-2.0 |
| [lazygit](#lazygit) | 44, 45, Rawhide | x86_64, aarch64 | [rtk-rnjn/lazygit](https://copr.fedorainfracloud.org/coprs/rtk-rnjn/lazygit/) | [jesseduffield/lazygit](https://github.com/jesseduffield/lazygit) | MIT |
| [lazydocker](#lazydocker) | 44, 45, Rawhide | x86_64, aarch64 | [rtk-rnjn/lazydocker](https://copr.fedorainfracloud.org/coprs/rtk-rnjn/lazydocker/) | [jesseduffield/lazydocker](https://github.com/jesseduffield/lazydocker) | MIT |
| [xh](#xh) | 44, 45, Rawhide | x86_64, aarch64 | [rtk-rnjn/xh](https://copr.fedorainfracloud.org/coprs/rtk-rnjn/xh/) | [ducaale/xh](https://github.com/ducaale/xh) | MIT |
| [scc](#scc) | 44, 45, Rawhide | x86_64, aarch64 | [rtk-rnjn/scc](https://copr.fedorainfracloud.org/coprs/rtk-rnjn/scc/) | [boyter/scc](https://github.com/boyter/scc) | MIT |

## Install

### scrcpy

Display and control your Android device.

```bash
sudo dnf copr enable rtk-rnjn/scrcpy
sudo dnf install scrcpy
```

### lazygit

Terminal UI for git.

```bash
sudo dnf copr enable rtk-rnjn/lazygit
sudo dnf install lazygit
```

### lazydocker

Terminal UI for Docker. Needs access to a running Docker daemon.

```bash
sudo dnf copr enable rtk-rnjn/lazydocker
sudo dnf install lazydocker
```

### xh

Friendly and fast tool for sending HTTP requests.

```bash
sudo dnf copr enable rtk-rnjn/xh
sudo dnf install xh
```

### scc

Count lines of code and estimate complexity.

```bash
sudo dnf copr enable rtk-rnjn/scc
sudo dnf install scc
```

## Issues

Please report packaging problems [in this repo](../../issues), not upstream.

## License

The packaging files in this repo are MIT licensed. Packaged software keeps its own license.
