# JXG-95UT-UHD × NE156QHM-NY4

**用原来的 4K 便携屏驱动板，带动一块 2560 × 1440、120 Hz 的京东方笔记本屏。**

JXG-95UT-UHD Rev1.2 原配 NE156QUM-N66。换上 NE156QHM-NY4 后，桌面只显示左上角，驱动板自己的菜单也会移出屏幕。通过反汇编板载 8051 固件，修改显示窗口、时序、OSD 定位和 EDID，样机实现了 **2K 120 Hz 全屏显示**，菜单位置恢复正常。

[下载补丁及生成工具](https://github.com/yinxianwei/jxg-95ut-qhd/releases/latest) · [核对硬件](docs/hardware.md) · [烧录与恢复](docs/testing.md) · [逆向笔记](docs/research.md)

## 选择固件

| 版本 | 目标 | 选择建议 |
|---|---|---|
| **E03B** | **2560 × 1440 @ 120 Hz** | 首选。样机实测通过，保留此版本作为回退 |
| E04C | 2560 × 1440 @ 144 Hz | 实验版。Mini DP 样机已点亮，长期稳定性及其他接口待验证 |

> 仅针对上述板卡、面板与指定源镜像。请保留原芯片，使用备用片验证。E04C 放宽了固件内部限制，尚未确认硬件余量。请先阅读[测试结果与风险说明](docs/testing.md)。

## 离线生成固件

1. 核对[部件、接口和资料](docs/hardware.md)，阅读[实测与恢复流程](docs/testing.md)。
2. 使用本人有权使用的 1 MiB 原板备份。项目不提供整片固件。原版 SHA-256 为 `4a706b9aaa51a93d264ce934e3c3aab8d2f36aa2824ac27ad48ac9adbd59cdd1`。
3. 在项目根目录运行以下命令。仅需 Python 3.9+ 标准库，输入放在项目外。

```sh
python build.py ../stock.bin E03B ../qhd120.bin
python build.py ../stock.bin E04C ../qhd144.bin
```

工具检查来源、每个中间版本及输出文件，拒绝未知哈希、错误分支和已存在的输出路径。也可从已知 E03B 构建 E04C。只做文件处理，不连接编程器。生成前后均请核对[版本清单](patches/manifest.json)。

**E04C 仍显示 JXG QHD 120**。它沿用 E03B 的 EDID，首选详细时序为 QHD 120 Hz。系统实际默认值可能不同，144 Hz 需单独选择并核对活动信号。暂不以 165 Hz 为目标。

## 更多资料

| 文档 | 内容 |
|---|---|
| [部件与接口](docs/hardware.md) | 板号、屏线、Flash、编程器和规格书 |
| [研究过程](docs/research.md) | 从画面裁切到 128/129 Hz 分界，E04C 三字节改动 |
| [测试与恢复](docs/testing.md) | 各设备实测、跳帧判读、回退和反馈模板 |
| [发布说明](docs/release.md) | 输出哈希、版本边界与离线验证 |

本项目为个人硬件改造记录，与设备厂商无隶属关系。反馈时请勿上传完整固件、设备序列号或含个人信息的照片。
