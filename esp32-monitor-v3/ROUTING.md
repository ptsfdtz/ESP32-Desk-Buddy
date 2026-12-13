# V3 主板走线改版记录

2026-12-13，基于同一版原理图和 44 × 45 × 1.60 mm 四层板进行比较。J1、J2 和 J5 的安装面、坐标和朝向不变，BOM 与引脚分配不变。改动涉及走线、过孔、In2.Cu 分区，以及 C1、C2、C20、C23、C25、R9、R17 的位置或方向。装配请使用本目录的 [新坐标](Placement.csv) 和 [装配定位图](Assembly.svg)。

![时钟与数据线改版前后对照，图中所有铜层按同一坐标叠加](Routing.svg)

## 选取了哪些开源做法

| 可检查的 PCB 源文件 | 从源文件观察到的做法 | 在本板上的处理 |
|---|---|---|
| [Olimex ESP32-S3-DevKit-LiPo Rev B](https://github.com/OLIMEX/ESP32-S3-DevKit-LiPo/blob/main/HARDWARE/ESP32-S3-DevKit-LiPo_Rev_B/ESP32-S3-DevKit-LiPo_Rev_B.kicad_pcb#L1761-L1829) | 同系列 WROOM 模组，U4.2 至 C7 的 100 nF 供电端约 2.05 mm，至 C6 的 22 µF 供电端约 2.31 mm | C2 靠近 U1，保留原 10 µF 的 C1 在上游。U1.2 附近配两颗 3.3 V 通孔 |
| [Adafruit ESP32-S3 TFT Feather](https://github.com/adafruit/Adafruit-ESP32-S3-TFT-Feather-PCB/blob/main/Adafruit%20ESP32-S3%20TFT%20Feather.brd#L3124-L3186) | 单个原生 USB-C，D+ 和 D− 各换层一次 | J2 的两线均走背面，通往 J5 的分支各换层一次，保留邻近地过孔 |
| [Raiden S0-1 四层 KiCad 板](https://github.com/RaidenTechnology/raiden-s01/blob/main/hardware/Raiden%20S0-1.kicad_pcb#L25871-L25882) | In1 使用连续地层，In2 主要分配 3.3 V，外层铺地 | 保持 In1 整面地，In2 为背面的 USB 和屏幕信号留出连续接地铜区，同时维持 VSYS 和 3.3 V 连通 |

以上距离和换层次数按公开板文件的几何信息计算。不同设计的层叠、接口和负载有差异。具体布线以[乐鑫的 ESP32-S3 布局建议](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/pcb-layout-design.html#usb)、[TI TPS6302x 第 10.1 节](https://www.ti.com/lit/ds/symlink/tps63021.pdf#page=23)和 [BQ24074 第 12.1 节](https://www.ti.com/lit/ds/symlink/bq24074.pdf#page=40)为参考。

## 屏幕与电源

| 网络或指标 | 原 V3 | 优化后 |
|---|---:|---:|
| SCK | 25.892 mm，3 孔 | 23.088 mm，1 孔 |
| D0 | 22.528 mm，3 孔 | 22.524 mm，1 孔 |
| D1 | 35.796 mm，3 孔 | 34.841 mm，1 孔 |
| D2 | 32.718 mm，2 孔 | 28.109 mm，1 孔 |
| D3 | 34.236 mm，3 孔 | 29.452 mm，1 孔 |
| 以上五线合计 | 151.170 mm，14 孔 | 138.014 mm，5 孔 |
| CS | 26.503 mm，4 孔 | 25.183 mm，2 孔 |
| U1.2 至 C2.1 中心距 | 4.161 mm | 2.095 mm |
| J1.10 至 C23.1 中心距 | 6.770 mm | 1.975 mm |
| U2 电流设置线 ILIM | 9.108 mm | 2.933 mm |
| In2 线段总长，未计铜区 | 203.388 mm | 138.742 mm |
| 全板过孔 | 260 | 236 |

- 时钟与 D0–D3 在模组附近转到 F.Cu，之后直接走向 J1。D1、D3 接排线座另一排触点，仍需绕到连接器右端。四根数据线最大长度差约 12.32 mm。未加蛇形线，首板应在目标时钟下连续刷新高对比图案，同时检查触摸误报。
- 交换了两个去耦电容在供电路径上的先后顺序。C1 至 U1.2 中心距由 2.435 mm 增至 4.120 mm，U1.2 通往 C2 的线宽为 0.65 mm，通往内层的两颗过孔用 0.64 mm 走线相连。U11 两侧开关节点保留 0.72 mm 主段，原 0.30 mm 窄段分为 0.38 和 0.60 mm 两段，焊盘处短引线仍为 0.25 mm。测纹波时在去耦电容两端用短地弹簧取样。
- 优先保证屏幕信号参考地后，部分线路变长。I²C SDA 总长约 83.5 → 92.9 mm，扬声器 DIN 约 30.7 → 42.6 mm，测距关断线约 38.9 → 54.0 mm。首板要检查 I²C 上升时间、音频底噪和 GPIO3 复位采样。模组天线禁布区未缩小，整机仍需装入屏幕、磁铁和电池后测试无线连接。

## USB 与工艺

| 从 U1 出发的铜线平面长度 | 原 D± 差 | 新 D+ | 新 D− | 新 D± 差 |
|---|---:|---:|---:|---:|
| J2 A6 / A7 | 0.909 mm | 17.308 mm | 17.141 mm | 0.167 mm |
| J2 B6 / B7 | 0.263 mm | 14.970 mm | 15.181 mm | 0.211 mm |
| J5 3 / 4 | 0.379 mm | 22.471 mm | 22.471 mm | <0.001 mm |

USB 数据仍为共用分支，两个口只能轮流接主机。即使只插一个口，另一个口的空支路仍存在。原生单口开源板不能验证这段支路。本次没有增加切换芯片或端接电阻。免费打样选普通叠层，未做厂控阻抗或眼图测试。首板分别测试 USB-C 正反插和装上底座后的枚举、反复下载与长时间数据传输。

[制板报告](Fabrication.rpt) 记录了板文件和 Gerber ZIP 的 SHA-256。236 个贯穿过孔、8 个金属化机械孔槽、3 个非金属化孔合计 247 个。按净板面积折算约 129,172 个/m²。见 [打样参数及限制](README.md#嘉立创四层主板打样)。

## 如何复查

查看 [优化前报告](Routing-before.rpt) 和 [优化后报告](Routing.rpt)。在本目录中用 KiCad 10 自带 Python 运行 `check_routing.py`。若要量旧版，传入旧 PCB 文件路径并加 `--measure`。改版前 PCB 的 SHA-256 为 `28a807b7bd8d2668aaaa0ed7b76d4821ebf16a5a7134c6eb88b4312a150c7d64`。

检查脚本在内存中重铺铜，走线按中心线计长，不计通孔垂直长度、器件内部、连接线和底座。对 USB D±、SCK 和 D0–D3，沿外层中心线每隔不超过 0.02 mm 采样，检查 F.Cu 对 In1.Cu、B.Cu 对 In2.Cu 的接地覆盖。排除同网过孔中心 0.46 mm 和同网 J5 孔中心 0.88 mm 半径内的正常避让。优化后这七根线在上述采样范围均有相邻地铜。此检查仅验证几何覆盖，不能代替阻抗、时序、串扰、EMI 或热测试。
