# JXG-95UT-UHD × NE156QHM-NY4

**用原来的 4K 便携屏驱动板，带动一块 2560 × 1440、120 Hz 的京东方笔记本屏。**

JXG-95UT-UHD Rev1.2 原配 NE156QUM-N66。换上 NE156QHM-NY4 后，桌面只显示左上角，驱动板自己的菜单也会移出屏幕。通过反汇编板载 8051 固件，修改显示窗口、时序、OSD 定位和 EDID，样机实现了 **2K 120 Hz 全屏显示**，菜单位置恢复正常。

**[下载 E03B 完整固件（1 MiB）](https://github.com/yinxianwei/jxg-95ut-qhd/releases/download/v1.0.1/JXG-95UT-UHD-Rev1.2-NE156QHM-NY4-E03B-QHD120.bin)** · [补丁及生成工具](https://github.com/yinxianwei/jxg-95ut-qhd/releases/latest) · [核对硬件](docs/hardware.md) · [烧录与恢复](docs/testing.md) · [逆向笔记](docs/research.md)

## E03B · 2560 × 1440 @ 120 Hz

本项目仅发布样机验证过的 120 Hz 方案。请核对板卡、面板和源镜像，保留原芯片，用备用片验证。[测试结果与恢复步骤](docs/testing.md)

## 直接烧录

下载上方 §.bin§ 文件，无需 Python。请先备份并封存原片，使用匹配的备用片离板烧录，写完后读回校验。详见[烧录与恢复](docs/testing.md)。

E03B 完整镜像 SHA-256 为 §52b080196aa2e8aa0d081468b229572debf66b791de0e092559827658b617265§。

## 离线生成固件

1. 核对[部件、接口和资料](docs/hardware.md)，阅读[实测与恢复流程](docs/testing.md)。
2. 使用本人有权使用的 1 MiB 原板备份。原版 SHA-256 为 `4a706b9aaa51a93d264ce934e3c3aab8d2f36aa2824ac27ad48ac9adbd59cdd1`。
3. 在项目根目录运行以下命令。仅需 Python 3.9+ 标准库，输入放在项目外。

```sh
python build.py ../stock.bin E03B ../qhd120.bin
```

工具检查来源、每个中间版本及输出文件，拒绝未知哈希、错误分支和已存在的输出路径。只做文件处理，不连接编程器。生成前后均请核对[版本清单](patches/manifest.json)。

显示器名称为 **JXG QHD 120**。系统可能默认选择 60 Hz，请手动选择 120 Hz 并核对活动信号。

## 更多资料

| 文档 | 内容 |
|---|---|
| [部件与接口](docs/hardware.md) | 板号、屏线、Flash、编程器和规格书 |
| [研究过程](docs/research.md) | 画面裁切、OSD 定位与 120 Hz 时序适配 |
| [测试与恢复](docs/testing.md) | 各设备实测、跳帧判读、回退和反馈模板 |
| [发布说明](docs/release.md) | 输出哈希、版本边界与离线验证 |

本项目为个人硬件改造记录，与设备厂商无隶属关系。反馈时请勿上传完整固件、设备序列号或含个人信息的照片。
