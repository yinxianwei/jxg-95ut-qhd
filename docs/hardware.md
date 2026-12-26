# 部件与连接

| 部件 | 样机配置 | 复现时核对 |
|---|---|---|
| 驱动板 ×1 | 聚显光电子 JXG-95UT-UHD，Rev1.2，PCB 202006 | 正面主控下方和背面右上均有板号。商品 A 款标注 RTD2795UT、eDP HBR2 四通道，实物主控字样不可辨 |
| 原面板 ×1 | 京东方 NE156QUM-N66，3840 × 2160 | 保留作原始配置恢复 |
| 替换面板 ×1 | 京东方 NE156QHM-NY4，15.6 英寸，2560 × 1440 | 核对背标及修订。标称 165 Hz 不代表板端能驱动到该频率 |
| 屏线、按键与电源 | 原套件 40 针 eDP 同轴线、按键板、匹配供电 | 对照两端定义、方向、间距、面板电压和背光，禁止按针数直接推断兼容 |
| SPI NOR | 原片封存，另备两颗 GD25Q80 系列，8 Mbit 即 1 MiB | 对照实物丝印、封装、引脚方向和电压。GD25Q80CSIG 为 SOP-8 208 mil，CTIG 为 150 mil，CEIG 为 USON-8 |
| 编程器 | XTW100 / XTW100 Pro 软件，离板座或适配器 | 核对 3.3 V 档、器件支持和接触稳定性。原位夹读曾降至约 1.34 V，ID 漂移 |
| 信号源 | Windows、Radeon RX 6600 XT、Mini DP 线 | 另试过 Mini HDMI 与 USB-C，按端口分别记录 |
| 测试与返修 | 手动曝光相机、万用表、焊接工具、防静电工作面 | 上电前检查桥连、虚焊和 Pin 1 |

## 正面定位示意

以视频输入朝下、屏线接口朝上。示意只用于找部件，不表示电气连接或针脚顺序。

```text
┌────────────────────────────────────────────────────────┐
│  Power / BL       Touch           eDP 40-pin           │
│                                                        │
│                      SPI NOR     ┌────────────┐  Keys  │
│                       8-pin      │   Scaler   │        │
│                                  └────────────┘  Audio │
│                                                        │
│ USB-C PD   USB-C IN    Mini HDMI    Mini DP   3.5 mm   │
└────────────────────────────────────────────────────────┘
```

Flash 在大主控左侧、晶振上方。USB-C 输入附近另有两颗标 4407A 的八脚器件，不要当成 Flash。使用一线通时区分 PD 供电口与 UFP 信号口。

## 资料索引

- [NE156QHM-NY4 Rev.P0 规格书](https://www.panelook.com/upload/202302/NE156QHM-NY4_Rev.P0_20210319_202302031981.pdf) 第 20 页列出 2760 × 1560、典型 710.4 MHz 的参考时序。第 38 页示例 EDID 与正文存在出入，实屏 EDID 和 DPCD 尚待读取。
- [NE156QUM-N66 V3.0 规格书](https://www.fortec.uk/media/9b/2f/06/1728564648/NE156QUM-N66_V3.0_Datasheet.pdf) 用于旧屏对照。
- [GigaDevice GD25Q80C](https://www.gigadevice.com/product/flash/spi-nor-flash/gd25q80c) 用于核对封装与供电。[编程器软件下载页](https://www.yaojiedianzi.com/index.php?a=show&id=7&m=Download) 用于匹配具体设备。

资料链接来自项目排查记录。实物面板版本、链路速率和位深仍需独立核对。
