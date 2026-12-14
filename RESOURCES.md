# 公开资源与来源 · v1.1.0

本版采用从零生成的教学资源。此版本中新增代码、文档、合成数据及几何均按 [MIT](LICENSE) 提供，允许保留许可声明后再分发。此授权不延伸至历史提交中的其他资产、第三方软件或商标。

|文件|来源与作用|依赖与分发|
|---|---|---|
|Calibration_Room_Preview.usda|build.py 生成的米制教室、灯、观察相机和 12 个摆位|MIT，仅引用 assets/Grid.usda|
|assets/Grid.usda|build.py 根据方格行列生成框及 54 个黑白格|MIT，USD 内建几何、displayColor，无贴图、插件或外部材质|
|data/corners.csv|build.py 生成的 40 个相机坐标与合成像素观测|MIT，不含实测数据、照片或设备信息|
|build.py、lab.py|本版编写的资源生成、核验、离线示例和可选启动程序|MIT，离线只用 Python 标准库|
|install.sh、verify.sh、launch.sh|本版编写的 Bash 入口|MIT，无自动下载或提权|
|README.md、RESOURCES.md、VERIFICATION.md、SHA256SUMS|本版说明、实测汇总和内容清单|MIT，清单不含自身|

## 替换边界

原转换包的 12 个 USDC 和 12 张 PNG 没有确认可公开再分发的授权，本版一律不包含。采用一套 9 × 6 格、每格 50 mm 的程序化教学板，在三面墙上各放四块。保留了多板观察教学用途。板型、尺寸、姿态、材质和示例数据均重新定义，不能沿用此前的实验结论。

历史采集图、第三方样本、日志、原导入器、车辆展示层、外部转换包、工程配置及装备资料全部排除。历史版本仍可从 Git 历史查看，本清单只覆盖本版本快照。无外部数据服务、凭据、私人目录、符号链接或需要另行下载的资产。

OpenUSD、Isaac Sim、Python 和 Bash 均由使用者按各自许可安装。本包不再分发上述运行环境。
