# ESP32 硬件监视器 V3 · 44 × 45 mm

主板沿用原工程名 esp32-monitor-v2-free，当前内容为 V3 走线优化版。使用 KiCad 10 打开主板工程。本版保留 V2-free 的板框和三个接口安装基准。**USB-C 与磁吸座都装在背面，从屏幕面看 USB-C 朝右。两路都支持供电和 USB 数据，每次只接一路。** 首板保持 R22 空焊，充电关闭。

[KiCad 工程](esp32-monitor-v2-free.kicad_pro) · [原理图 PDF](review/Schematic.pdf) · [装配定位图](review/Assembly.svg) · [完整物料表](review/BOM.csv) · [元件中心坐标](review/Placement.csv) · [主板打样包](review/esp32-monitor-v2-free-gerber.zip)

[本轮走线局部对照](review/Routing-detail.svg) · [走线改版说明与开源参考](ROUTING.md) · [屏幕总线改前改后](review/Routing.svg) · [走线几何数据](review/Routing.rpt)

生产打样请用上方的主板打样包，和 [out 下单包](review/out/esp32-monitor-v2-free-order.zip) 内容相同。[嘉立创 EDA 工程](review/out/esp32-monitor-v2-free_eprj3/esp32-monitor-v2-free.eprj3) 和 [.epro2](review/out/esp32-monitor-v2-free.epro2) 仅转换 PCB，原理图与 KiCad 专用规则保留在主工程中。嘉立创 EDA 导出的压缩包仅供[对照](review/out/gerber-comparison.json)，其中单列的 233 个过孔已包含在主镀通孔文件中。两种导出的丝印局部有差异，板框绘图线宽不同，按中心线测量的外形均为 44 × 45 mm。

## 装配与接口

以下为 KiCad 顶视坐标，单位 mm，板框左上基准 (100, 100)。元件坐标 CSV 采用导出器的 Y 轴符号。翻看背面时保持天线在上方，左右对调。

| 接口 | 焊接面 | X | Y | 角度 | 实装要求 |
|---|---|---:|---:|---:|---|
| J1 屏幕 | F.Cu | 130.500 | 111.700 | 0° | 31 针、0.30 mm 下接触，排线从 −Y 侧插入 |
| J2 USB-C | B.Cu | 140.325 | 122.500 | −90° | USB4105-GF-A-120，右侧板边，16 针，外壳脚长 1.20 mm |
| J5 磁吸母座 | B.Cu | 122.000 | 141.150 | 180° | PR5L2820-NP-C-F，4 针、2.54 mm、无定位柱，核对 Ø0.70 mm 引脚 |

- 直视主板背面，J5 从左到右为 **1 号 5 V、2 号 GND、3 号 D+、4 号 D−**，依次对接旧底座 J2 的 4、3、2、1 脚。先断电核对磁极、凸台、配对行程和导通关系。J5 焊脚在屏幕一侧剪平、去毛刺并绝缘。
- 先离开底座再插线，先拔线再放回底座。即使底座没供电也应分离。两路 VBUS 由 U13/U14 按 [LM66100 双路接法](https://www.ti.com/lit/ds/symlink/lm66100.pdf) 隔离反灌，两路 D± 直接共用，未设数据开关。双电源接近等压时可能同时关断，不支持同时接入或无缝切换。
- 试装 H0216F002AMT003A V2 后再粘屏。检查侧边 J2 焊点、J5 焊脚、排线折弯和屏背元件。旧方案泡棉厚 1.50 mm，排线元件约 1.45 mm，屏下板载元件按 1.20 mm 限高，不能让两处突起相叠。U6 的 Ø0.90 mm 声孔位于 (107.50, 133.61)，须留声道。U5 隔热槽和通气口、U9 光窗、U10 收发光路、U1 天线区需留空。
- **不要直接套用旧外壳文件。** 旧外壳尺寸 基于 44 × 43.50 × 1.20 mm。以同一左上基准计算，V3 的 J2 和侧键中心向下 0.75 mm，J5 向下 1.50 mm，板厚增加 0.40 mm。还需重核灯窗、传感器、底座与电池仓。定位图中的磁极按原配对图示意，以实物为准。

## 嘉立创四层主板打样

| 选项 | 建议设置 |
|---|---|
| 订单 | FR-4，44.00 × 45.00 mm，厚 1.60 mm，5 片，单片出货，不拼板，普通交期 |
| 工艺 | 绿油、白字、普通 OSP，常规叠层，不选阻抗控制、填孔、电镀盖帽或其他特殊工艺 |
| 叠层 | F.Cu / In1.Cu 连续地 / In2.Cu 电源分区、USB 地参考及局部走线 / B.Cu。设计外铜 35 µm，内铜 15.2 µm |
| 线与孔 | 最窄线 0.16 mm，铜间距规则 0.15 mm，铜到板边 0.30 mm，内层异网铜到孔壁 0.30 mm |
| 过孔 | 233 个 Ø0.45 / 0.30 mm 普通贯穿孔，双面盖油，最小过孔孔壁间距 0.270 mm。散热焊盘通过外部过孔接地 |
| 机械特征 | J2 有 4 个 0.60 mm 宽金属化槽、2 个 Ø0.65 mm 定位孔。J5 有 4 个 Ø0.85 mm 金属化孔。另有 1 个麦克风声孔和 1.00 mm 宽的 U 形隔热铣槽 |

按 241 个金属化钻孔及槽、3 个非金属化孔，净板面积约 1,912.18 mm² 估算，孔密度 **127,603 个/m²**，低于[超量钻孔费门槛](https://www.jlc.com/portal/server_guide_53841.html) 150,000 个/m²。以工厂实际计孔和审核为准。

[嘉立创盘中孔设计规则](https://www.jlc.com/portal/factoryVisitDetails/38630) 将四层板盘中孔列为收费工艺，孔压在焊盘边缘也计入。本版全部采用盘外过孔。[阻焊开窗复核](review/ViaMask.rpt) 显示两面过孔孔壁到最近阻焊开窗的标称距离均不小于 0.095 mm，未计钻偏及阻焊对位公差。

这是 KiCad 工程，适用 **OSP 通用券**。按[免费打样规则](https://www.jlc.com/portal/server_guide_65083.html)和[领券中心](https://www.jlc.com/coupons)，通常需上月 PCB 实付满 20 元且订单已发货，EDA 专用券限嘉立创 EDA 原生设计。券资格、运费、特殊加工费和最终报价以账号及 CAM 审核为准。此版本未取得工厂报价或实板验证。

打样包根目录共 11 个文件，含四层铜、双面阻焊、双面丝印、外形和两份分开的 PTH/NPTH 钻孔。预览时核对层序、J2 四个 G85 长槽、U5 隔热槽和 U6 声孔。此包仅供裸板，未含钢网或贴装订单。坐标表共 86 个元件，包含通孔件，排除了 R22、J4、J6 和 TP1，投贴片前需核对角度和工艺。

## 备料和上电

- 完整主机含外接屏、扬声器、电池和 NTC，共 90 件。U8 用 [NXP PCF8563TS/5,118，立创 C27397](https://item.szlcsc.com/product/jpg_28146.html)，TSSOP-8，0.65 mm 间距。旧 PCF8563BS/4,118 为 HVSON-10，封装不兼容。Y1 选 32.768 kHz、CL 12.5 pF 晶体，C35 初值 22 pF。按 [PCF8563 数据手册](https://www.nxp.com/docs/en/data-sheet/PCF8563.pdf) 检查振荡启动和走时，TP1 测 CLKOUT 时外接上拉到 3.3 V。RTC 与主控共用 3.3 V，无独立后备电源，全部断电后须校时。
- 先不接电池、屏和扬声器，保持 R22 空焊。断电测短路和极性后，分别从两个口用限流 5 V 电源测试。检查未用入口无持续反灌、VSYS 轻载约 4.4 V、[U11 升降压](https://www.ti.com/lit/ds/symlink/tps63021.pdf)输出 3.3 V、U12 输出 1.8 V。U11 的 VINA 只接 C11 去耦。异常温升或电压异常立即断电。
- [U2 BQ24074](https://www.ti.com/lit/ds/symlink/bq24074.pdf) 设为 USB500 档，输入限流 450–500 mA，无 USB-PD。确认主机供电能力和允许电流。R7 为 4.7 kΩ，启用后典型快充电流约 189 mA。J3 用带保护板的单节 4.2 V 满充电池，JST SH 1.0 mm，1 脚正、2 脚负。核对实际极性、允许电流、连接器和线束载流能力。J6 的 10 kΩ B3435 探头须贴紧电芯，验证温度保护和充电电流后再决定是否装 R22。禁止用固定电阻绕过测温。
- 用轻负载依次验证两种 USB-C 插头方向和磁吸底座的枚举、下载与连续传输。D1 在 J2 附近，磁吸端的静电耐受需要实测。再逐步接入显示、无线和音频，测峰值电流与压降。J4 为桥接输出，两端均不可接地。USB 单独供电时，高亮、Wi-Fi 发射和大音量叠加可能导致复位。
- 屏 J1.10 和功放取电于 VSYS，电池供电时会随电芯电压下降。确认屏幕允许电压范围及低电量表现后再做续航测试。本版没有独立的屏幕欠压关断，SW5 是软件按键。

## 固件对照

原固件未随板更新。先检查旧电源管理芯片的初始化依赖，再适配 GPIO、I²C 扫描、RTC、软电源键和低电量策略。

| 功能 | ESP32-S3 GPIO 或信号 |
|---|---|
| USB | D− 19、D+ 20 |
| I²C | SCL 7、SDA 8，RTC 七位地址 0x51 |
| 屏幕 QSPI | CS 10、SCK 12、D0–D3 依次为 11 / 13 / 14 / 9、RST 21、TE 47 |
| 触摸与传感器 | TP_RST 5、TP_INT 6、IMU_INT 1、TOF_XSHUT 3。GPIO3 为启动配置脚，R15 上拉，复位时检查电平 |
| 按键 | SW1–SW3 为 48 / 40 / 41，SW4 接 EN，SW5 接 2，SW6 接 0 |
| 音频和灯 | 麦克风 SCK / WS / SD 为 4 / 15 / 16，功放 BCLK / LRC / DIN / SD 为 17 / 18 / 38 / 39，RGB 为 42 |

## 文件复核

[ERC](review/ERC.rpt) · [DRC 与原理图一致性](review/DRC.rpt) · [制板检查及文件哈希](review/Fabrication.rpt) · [检查脚本](src/check_fabrication.py)

本版重铺铜后 ERC、DRC、未连接和原理图一致性均为 0 项。按走线中心计算 U1 到 J2 A 面、J2 B 面、J5 的 D± 平面长度差分别为 0.167、0.211、小于 0.001 mm，未计过孔垂直长度和底座。此检查不能验证 USB 眼图、充电安全、散热、天线或外壳配合。

在本目录使用 KiCad 10 自带环境复核。修改电路板后，先重新导出制造文件和坐标，再运行最后一条命令。脚本核对接口、关键网络、制板参数、压缩包结构和钻孔坐标，铜层图形仍需 CAM 预览。

```powershell
$bin = 'C:/Program Files/KiCad/10.0/bin'
& "$bin/kicad-cli.exe" sch erc --severity-all --exit-code-violations -o review/ERC.rpt esp32-monitor-v2-free.kicad_sch
& "$bin/kicad-cli.exe" pcb drc --refill-zones --severity-all --all-track-errors --schematic-parity --exit-code-violations -o review/DRC.rpt esp32-monitor-v2-free.kicad_pcb
& "$bin/python.exe" src/check_routing.py
& "$bin/python.exe" src/check_fabrication.py
```

## 目录整理后复核

KiCad 10.0.9 的 [ERC](review/KiCad-10.0.9-ERC.rpt) 和 [DRC](review/KiCad-10.0.9-DRC.rpt) 均为 0 错误，未连接和原理图一致性问题均为 0。DRC 有 1 条警告，U3 的板上封装与本机 Package_SO 库中的 TSSOP-14 副本不一致。保留原设计，未替换封装。
