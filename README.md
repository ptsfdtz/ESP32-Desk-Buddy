# ESP32 Desk Buddy · 桌面小伴

一款基于 ESP32-S3 和 2.16 英寸 AMOLED 触摸屏的桌面小摆件。44 × 45 mm 的四层主板集成了时钟、温湿度、环境光、测距和音频电路，可通过 USB-C 或磁吸底座连接。

**当前主板是 [V3 走线整理版](esp32-monitor-v2-free/README.md)**。为兼容原有 KiCad 工程，目录和文件名保留了 `v2-free`。仓库仅包含硬件设计、机械结构、制造资料和检查工具。

## 从这里开始

| 用途 | 文件 |
| --- | --- |
| 编辑主板 | [KiCad 10 工程](esp32-monitor-v2-free/esp32-monitor-v2-free.kicad_pro) · [PCB](esp32-monitor-v2-free/esp32-monitor-v2-free.kicad_pcb) |
| 查阅电路 | [原理图 PDF](esp32-monitor-v2-free/Schematic.pdf) · [物料表](esp32-monitor-v2-free/BOM.csv) |
| 装配与复核 | [装配图](esp32-monitor-v2-free/Assembly.svg) · [元件坐标](esp32-monitor-v2-free/Placement.csv) · [走线说明](esp32-monitor-v2-free/ROUTING.md) |
| 主板打样 | [KiCad 原生 Gerber 与钻孔包](esp32-monitor-v2-free/esp32-monitor-v2-free-gerber.zip) · [制板检查报告](esp32-monitor-v2-free/Fabrication.rpt) |
| 查看转换版 | [嘉立创 EDA PCB](esp32-monitor-v2-free/out/esp32-monitor-v2-free.epro2) |

USB-C 与磁吸接口共用 USB 数据线，一次只接一路。首板 R22 留空，充电默认关闭。设计已通过软件检查，尚未完成实板验证。装配前请阅读[主板说明](esp32-monitor-v2-free/README.md)。

![主板装配定位图](esp32-monitor-v2-free/Assembly.svg)

## 其他设计

- [磁吸底座转接板](esp32-monitor-dock/)需要单独制板。先核对磁极方向、弹簧针和触点高度。
- [FreeCAD 外壳和底座](esp32-monitor-v2-enclosure/)对应旧版主板。新版板厚和部分安装尺寸已变化，打印前须重新核对[结构尺寸](esp32-monitor-v2-enclosure/尺寸核对.md)。
- [V3 上一轮走线快照](esp32-monitor-v3/)、[V2 主板](esp32-monitor-v2/)和 [V2 设计笔记](V2-notes.md)仅供回溯。当前打样文件请从上表获取。
