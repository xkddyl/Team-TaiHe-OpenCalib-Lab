# OpenCalib · 公开静态教学实验室 v1.1.0

在六米宽、五米深、三米高的教室中观察 12 组棋盘，或在任意装有 Bash 和 Python 3.10+ 的 Linux 电脑上完成离线像素误差练习。所有教学资源已包含在仓库快照中，不需要向维护者申请文件。

[版本下载](https://github.com/xkddyl/Team-TaiHe-OpenCalib-Lab/releases) · [资源来源及替换差异](RESOURCES.md) · [验证记录](VERIFICATION.md) · [许可](LICENSE)

## 快速开始

下载本版本源码并解压，或使用下面的命令。使用 GitHub 源码 ZIP 时，先进入解压后的项目目录，直接执行最后三行。

```bash
git clone --depth 1 https://github.com/xkddyl/Team-TaiHe-OpenCalib-Lab.git
cd Team-TaiHe-OpenCalib-Lab
bash install.sh
bash verify.sh
bash launch.sh --offline
```

脚本按自身目录定位资源。支持从其他目录用带引号的脚本路径调用。安装是原地检查，不修改系统或下载软件。离线练习只依赖 Python 标准库。没有 pxr 时普通检查明确跳过 USD 解析，严格检查使用 bash verify.sh --usd。

## 看懂离线实验

打开 data/corners.csv。前 3 列为以米为单位的相机坐标，后 2 列为像素观测。每块棋盘有 8 × 5 个内部角点。示例单独使用正对图案、距离 1 m 的理想相机。计算 u = 600 X/Z + 320 和 v = 600 Y/Z + 240，求每点二维残差平方和的平均值再开平方。人为加入横向 ±0.2 和纵向 ±0.1 像素偏差，预期输出 40 点、RMSE 0.223607 px。它是可手算的合成练习，不是教室渲染的测量结果。

## 可选三维观察

在已安装 Isaac Sim 6.0.1 的 Python 环境中运行。若使用独立解释器，可将 ISAAC_PYTHON 设置为该环境的 Python 可执行文件绝对路径。

```bash
bash verify.sh --usd
bash launch.sh
```

也可以在 Isaac Sim 的 File → Open 打开 Calibration_Room_Preview.usda，保留 assets 子目录。选择 /World/Overview 观察前墙，/World/Top 俯视，/World/Detail 查看单板。保持时间轴停止。图形功能需要兼容 RTX 设备、驱动及可用桌面，当前版本尚未完成桌面实测。缺运行环境时入口可返回 77。参见 [NVIDIA 系统要求](https://docs.isaacsim.omniverse.nvidia.com/6.0.1/installation/requirements.html)。

## 文件核对

用 sha256sum -c SHA256SUMS 核对版本内容。verify.sh 还会在内存重建场景、棋盘及数据并逐字节比较。build.py 单独执行会重写这三个生成文件，仅建议在实验副本使用。所有图形资源均为相对引用，无需旧版资产导入工具。
