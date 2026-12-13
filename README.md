# ESP32 Desk Buddy · 桌面小伴

一款基于 ESP32-S3 和 2.16 英寸 AMOLED 触摸屏的桌面小摆件。44 × 45 mm 的四层主板集成了时钟、温湿度、环境光、测距和音频电路，可通过 USB-C 或磁吸底座连接。

**当前主板是 [V3 走线整理版](esp32-monitor-v2-free/README.md)**。为兼容原有 KiCad 工程，目录和文件名保留了 `v2-free`。仓库仅包含硬件设计、机械结构、制造资料和检查工具。

## V3 主板 3D 渲染与 PCB 布线

| 正面 · 屏幕侧 | 背面 · 主控与接口侧 |
| :---: | :---: |
| [![V3 正面 3D 渲染，屏幕排线焊盘与时钟电路](docs/images/v3-top-3d.png)](docs/images/v3-top-3d.png) | [![V3 背面 3D 渲染，ESP32-S3、USB-C 与侧键](docs/images/v3-bottom-3d.png)](docs/images/v3-bottom-3d.png) |
| [![正面 PCB，红色为 F.Cu 走线](docs/images/v3-top-pcb.png)](docs/images/v3-top-pcb.png) | [![背面 PCB，蓝色为 B.Cu 走线](docs/images/v3-bottom-pcb.png)](docs/images/v3-bottom-pcb.png) |

点击图片查看大图。上排为 KiCad 3D 渲染。正面可见 31 针屏幕排线座，背面左侧为 USB-C，下方为四触点磁吸座。排线座、磁吸座等 9 个器件使用[按封装尺寸绘制的 STEP 模型](esp32-monitor-v2-free/Monitor.3dshapes/README.md)。扬声器和温度探头直接焊线，位置见[装配定位图](esp32-monitor-v2-free/Assembly.svg)。

下排为外层布线图，金色表示阻焊开窗，白色表示丝印。为便于辨认走线，图中隐藏了铺铜。背面按翻板后的视角显示，USB-C 在左侧。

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
