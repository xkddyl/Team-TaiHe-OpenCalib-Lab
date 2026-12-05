# 太和机甲战队 · OpenCalib 静态教学实验室

在 Isaac Sim 6.0.1 中观察封闭房间内的 12 组原尺寸标定板，也可用随附的原始图像离线学习投影和重投影误差。实验室有地板、四面墙、顶棚、四盏灯及三个固定视角。全套标定板显示需要一次本地导入。

![实验室内俯拍的教学台，五个红色圆盘为实验目标](phase2/raw.png)

[教学点投影叠加图](phase2/overlay.png)

## 下载和打开

具有私有仓库读取权限的成员可下载标签对应的 ZIP，或使用 Git：

```bash
git clone --branch main https://github.com/xkddyl/Team-TaiHe-OpenCalib-Lab.git
cd Team-TaiHe-OpenCalib-Lab
sha256sum -c SHA256SUMS
python3 tools/import_boards.py /path/to/OpenCalib_Isaac.zip
```

向维护者或资产权利人申请获准使用的 **2026-11-21 OpenCalib Isaac 导出包**。以前实测的 ZIP SHA-256 为 `9d40189eea79036299ea6c771a8d7cb5c56e45458d7f401e0466c541a51fc7af`。导入器只写入本场景引用的 12 个 USDC 和 12 张纹理，逐文件核对摘要，保留包内相对布局。已有同名目录时会停止。历史全景、俯视、观察图及两张运行回执图的哈希保存在 tools/historical-room-images.sha256。因转换资产再分发授权未明，它们不随仓库提供；队内有权取得原实验目录的成员可按清单复制并验证，也可在 6.0.1 环境中运行 `python previews/capture.py runs/views-new` 生成新图。缺板或贴图时先核对导入结果，移动工程时一起移动 OpenCalib_Isaac 子目录。

启动已安装的 Isaac Sim **6.0.1**，用 **File → Open** 打开仓库根目录的 `Calibration_Room_Preview.usda`。从视口相机菜单选择 Panorama、Top 或 Observation。初始 Perspective 视图可能在墙外。使用支持 RTX 的图形环境，确保可用 GPU、驱动和 GUI 显示；历史轻量实验在 Ubuntu 24.04、Python 3.12、RTX 4060 Laptop 上完成。正式系统要求见 [NVIDIA 6.0.1 要求](https://docs.isaacsim.omniverse.nvidia.com/6.0.1/installation/requirements.html)。

## 固定相机与雷达教学场景

在 Isaac Sim 6.0.1 中打开同目录的 `Calibration_Room_Teaching_Sensors.usda`。Stage 中的 `/World/Teaching` 包含固定相机、1440 × 1080 渲染产品及通用旋转雷达。雷达采用标称垂直视场的教学近似。此前已核对场景加载及节点，本次发布仅核对文件完整性；此场景的图像和点云采集仍待验证。标定板按上节导入。

## 文件与复现

| 位置 | 用途 |
|---|---|
| Calibration_Room_Preview.usda、generate_scene.py | 保存的场景与 OpenUSD 生成器。直接打开场景即可；重新生成会写入同名场景，建议在工作副本执行。 |
| previews/ | 导入获准使用的资产后可运行 capture.py 生成三台相机的 RGB 图。 |
| phase2/ | 五点实验场景 Bench.usda、预设参考坐标、原始 RGB、叠加图、误差与独立核验摘录。 |
| phase3/ | 同步采集程序、两次正常退出记录、诊断超时记录、图像校验记录与独立复核。 |
| phase3/calibration/ | OpenCV 公开棋盘格数据、许可、预设划分、估计程序及评价结果。 |

**离线投影评价**使用带 NumPy、SciPy、Pillow 的 Python 环境。在仓库根目录运行：

```bash
mkdir -p runs
cp -r phase2 runs/projection
python3 runs/projection/evaluate.py
```

该命令重算原始图中红色圆盘的中心位置，并在副本更新 overlay.png 和 errors.json。五个预设位置均满足 2 px 判据，历史主评价最大误差 0.559 px，独立分割最大误差 0.423 px。phase2/capture.py 为历史采集源码，保留曾在图像保存后关闭停滞、退出码 143 的记录；生成实验场景和图像时会写同名文件。

**公开数据标定**可独立于 Isaac Sim 运行。历史环境为 OpenCV 4.6.0、NumPy 1.26.4：

```bash
python3 -B phase3/calibration/study.py
```

9 张训练图、486 个角点的拟合 RMS 为 0.46735 px。4 张留出图各用 27 个角点估计姿态，再用其余 27 个角点评价，合计 108 个评价角点，RMS 为 0.24426 px。棋盘格长以单位格距表示。结果描述教学图像的像素一致性，实物内参和物理距离精度仍无独立真值。

**同步静态采集**需要先导入资产，关闭其他 Isaac Sim 实例，并激活可导入 isaacsim、Pillow 和 NumPy 的 6.0.1 环境：

```bash
mkdir -p runs
python phase3/capture.py runs/observation-new
```

输出目录须为新路径。程序保存 1280 × 720 PNG、逐像素回读、释放渲染资源，再关闭应用。历史负对照已释放资源，默认关闭仍超时（124）；同步输出使用 `wait_for_replicator=False` 后两次退出码均为 0。此流程仅验证同步输出，异步 writer 需要单独处理队列。历史渲染图像存在轻微像素差异。

## 来源及分发范围

- 房间、布置与教学程序来自战队独立 OpenCalib-Lab。原始板图的来源之一为 [PJLab-ADG/SensorsCalibration 固定版本](https://github.com/PJLab-ADG/SensorsCalibration/tree/7fe8d46caac040cbcd89cc65e79e5519df01bcd4)，上游根许可证为 Apache-2.0。现有资料未明确覆盖整个 Blender 派生模型和转换后的 USDC/纹理再分发权，因此这些文件由成员另行取得，Git 只保存引用与校验清单。
- 公开棋盘格样例来自 [OpenCV 4.10.0 固定提交](https://github.com/opencv/opencv/tree/71d3237a093b60a27601c20e9ee6c3e52154e8b1/samples/data)。保留上游许可、文件来源及摘要，见 [数据说明](phase3/calibration/README.md)。
- 发布范围为独立静态教学与离线评价。设备资料、整车资产、生产工程、用户配置、Isaac Sim 本体和虚拟环境均由各自项目管理。

## 原实验室使用的项目级 Skills

场景打开和离线评价都可直接使用上述入口。Skills 的版本记录如下，本仓库不自动安装技能。

| 来源 | 固定版本 | 技能名称 |
|---|---|---|
| [NVIDIA IsaacSim](https://github.com/isaac-sim/IsaacSim/tree/045ca8b59622b99a408092124377c66346e8d9c2/skills) | v6.0.1 · 045ca8b5 | isaac-camera、isaac-sim-rendering、usd-composition-architecture、usd-pipeline、isaac-sim-troubleshooting、isaac-sim-validator、validation-diff-gifs、profile-isaac-sim |
| [第三方 6.0 Skills](https://github.com/dingdongdengdong/isaac-sim-60-skills/tree/81bce938c6f1d2189e431535379522adb064f183) | 81bce938 | isaac-sim-60-runtime、isaac-sim-60-troubleshooting、isaac-sim-viewport-debugger、isaac-sim-python-scripting |

历史会话发现了全部 12 项，仅部分技能有实际使用记录。第三方 runtime 的默认检查针对 6.0.0 Docker，与本项目使用的 6.0.1 venv 有区别。

## 本次发布检查

Verifier 将工程和获准使用的板资产导入带空格的新路径。OpenUSD 26.8 检查中，实验室解析出 13 层 USD、12 张纹理，教学台解析出 14 层 USD、12 张纹理，两者未解析引用均为 0。12 组板共有 36 个带面和材质绑定的网格。生成器在迁移副本中逐字节复现了发布的房间场景。发布检查只运行资产导入、场景生成和静态核查；上文的 Isaac Sim 实测值来自保留的历史实验。previews/capture.py 为便携化入口，本次进行了语法检查，其修改后的三视角入口待现场运行。

## 整车静态展示交接

具备整车资产访问权的成员可将获准使用的 sentry-simulation-assets 资产目录放在本仓库的同级目录，保留其内部结构。先按上文导入标定板，再打开 Calibration_Room_Vehicle_Preview.usda 查看整车外观。缺少整车资产时，其网格引用无法解析。

local-appearance-assets.tsv 记录现场最后保存的外观组合文件及其 15 个直接外部依赖的原始文件摘要，供有访问权的成员与本地原件核对。它不涵盖传递依赖。现场组合副本含原机绝对路径。整车原始模型、厂商 CAD、手册及派生网格的队内再分发授权仍待确认。本次交接仅包含静态展示层；历史随动验证仅覆盖整车展示节点平移。
