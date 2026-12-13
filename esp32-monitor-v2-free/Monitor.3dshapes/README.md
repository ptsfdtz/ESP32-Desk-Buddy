# V3 主板的三维模型

用 KiCad 10 打开 [主板工程](../esp32-monitor-v2-free.kicad_pro)。本目录的 STEP 文件随工程一起下载，PCB 使用 `${KIPRJMOD}/Monitor.3dshapes/` 相对路径。其余器件使用 KiCad 10 标准 3D 库，须安装该库并配置 `KICAD10_3DMODEL_DIR`。

## 模型与尺寸依据

下表是按封装尺寸和本板焊盘位置绘制的简化模型，单位为 mm。尺寸为建模标称值，供检查朝向和展示布局使用。引脚细节、光窗、卡扣、磁铁外观和颜色有简化。开模、开光窗、定压缩量时请复核来料图纸和实物公差。

| 位号 | STEP | 长 × 宽 × 高 | 尺寸及封装参考 |
| --- | --- | --- | --- |
| J1 | [OK-F302-31115](OK-F302-31115.step) | 10.8 × 3.4 × 1.0 | [OCN OK-F302 系列图纸](https://285624.selcdn.ru/syms1/iblock/f03/f036397a40a02fbcf3fa79b5388254dd/Spec_Draw_OK_F302.pdf)，31 个交错焊尾，间距 0.30 |
| J5 | [PR5L2820-NP-C-F](PR5L2820-NP-C-F.step) | 21.2 × 6.86 × 2.8 | [SAMZO GA0481-P001 系列图纸](https://cdn.semikey.com/upload/pdfs/bd/45/bd45d847bf976cb18d15d2c77afb7568.pdf) 与[原项目结构参数](../../esp32-monitor-v2-enclosure/build_enclosure_and_dock.py)。按 NP 无定位柱版本绘制，磁铁中心距 14.64，针距 2.54，剪脚示意长度 1.6 另计 |
| U2 | [BQ24074RGTR](BQ24074RGTR.step) | 3 × 3 × 0.95 | [TI BQ24074](https://www.ti.com/lit/ds/symlink/bq24074.pdf)，RGT 16 引脚 |
| U5 | [SHT40-AD1B-R2](SHT40-AD1B-R2.step) | 1.5 × 1.5 × 0.5 | [Sensirion SHT40](https://sensirion.com/products/catalog/SHT40)，无中心焊盘 |
| U7 | [MAX98357AETE+](MAX98357AETE.step) | 3 × 3 × 0.75 | [Analog Devices MAX98357A](https://www.analog.com/en/products/max98357a.html)，16 引脚 TQFN |
| U9 | [VEML6030](VEML6030.step) | 2 × 2 × 0.87 | [Vishay 84366](https://www.vishay.com/docs/84366/veml6030.pdf)，第 10 页封装图 |
| U10 | [VL53L0X](VL53L0X.step) | 4.4 × 2.4 × 1.0 | [ST VL53L0X](https://www.st.com/resource/en/datasheet/vl53l0x.pdf)，双光孔中心距 3.0 |
| U11 | [TPS63021DSJT](TPS63021DSJT.step) | 3 × 4 × 0.95 | [TI TPS63021](https://www.ti.com/lit/ds/symlink/tps63021.pdf)，DSJ 14 引脚及 PGND |
| D4 | [WS2812B-2020-V6](WS2812B-2020-V6.step) | 2 × 2 × 0.84 | [Worldsemi V6 封装尺寸](https://www.tme.com/us/en-us/details/ws2812b-2020-v6/smd-colour-leds/worldsemi/) |

板上 90 个位号中，87 个关联模型，其中 9 个使用本目录模型，78 个引用标准库。R22 保留模型但标为不装。J4 是扬声器焊线点，J6 是外接热敏探头焊线点，TP1 是测试点。三处均保留裸焊盘。屏幕、电池、扬声器和探头属于外接件，不在板上渲染。

## 重新生成

在装有 Python 3.11 和 CadQuery 2.6.1 的环境中运行 [build_models.py](build_models.py)。脚本会重新生成同目录的九个 STEP，再读回检查实体及安装面。坐标原点位于封装基准点，正 Z 方向朝向器件顶部。脚本不修改 PCB 或生产文件。

从仓库根目录执行以下 PowerShell 命令可复现 README 中的视角。假设 `kicad-cli` 已在 PATH 中。

```powershell
$board = 'esp32-monitor-v2-free/esp32-monitor-v2-free.kicad_pcb'
$lighting = @('--width','2100','--height','1940','--quality','high','--light-camera','0.14','--light-side','0.21','--light-top','0.52','--light-bottom','0.52')
kicad-cli pcb render @lighting --side top --rotate '-24,-13,9' --zoom 0.78 -o docs/images/v3-top-3d.png $board
kicad-cli pcb render @lighting --side bottom --rotate '-26,28,4' --zoom 0.79 -o docs/images/v3-bottom-3d.png $board
```
