# v1.0.0 · QHD 120 Hz 固件补丁

发布包包含 E03B 基线和可选 E04C 实验补丁。版本号用于标识工具与补丁集合。发布包只对本地文件进行处理，不含整片镜像、编程器程序或厂商 SDK。

## 输出校验

每份输出应为 1,048,576 字节。烧录后请独立读回并对照 SHA-256。

| 目标 | SHA-256 |
|---|---|
| E03B · 120 Hz | `52b080196aa2e8aa0d081468b229572debf66b791de0e092559827658b617265` |
| E04C · 144 Hz 实验 | `1f7fb8f510b7328ba59f2574223ab15fbf842ce9795c837923e630b0b0f6485d` |

[构建命令](../README.md#离线生成固件) · [全部版本哈希](../patches/manifest.json) · [测试矩阵](testing.md)

## 离线测试

在项目根目录运行。未设置 JXG_STOCK 时跳过需要真实固件的用例。提供原始镜像后可验证各版哈希、EDID 校验和、分支限制及局部 8051 比较逻辑。

```powershell
python -m unittest discover -s tests -v
$env:JXG_STOCK = (Resolve-Path ../stock.bin).Path
python -m unittest discover -s tests -v
```

六个版本均从指定原始镜像重建，并与留存实验镜像逐字节比对一致。文件一致性不代表硬件稳定性。E04C 的长期运行、冷启动和跨接口测试仍待补充。
