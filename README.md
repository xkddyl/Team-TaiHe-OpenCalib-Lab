# OpenCalib-Lab · v1.2.0 原版外观恢复（部分）

**公开版仅含原房间、灯光、观察视角及独立教学示例。房间内没有标定板或整车。** 12 组原始立体板及整车缺少完整的再分发授权，未发布任何替代模型。若需要旧版程序化棋盘，可单独查阅 [v1.1.0](https://github.com/xkddyl/Team-TaiHe-OpenCalib-Lab/releases/tag/v1.1.0-public-portable)。

[公开包](https://github.com/xkddyl/Team-TaiHe-OpenCalib-Lab/releases) · [资源清单](RESOURCES.md) · [变化说明](docs/RESOURCE_DIFF_REPORT.md) · [验收](VERIFICATION.md) · [状态](PROJECT_STATUS.md)

## 从空目录开始

使用 Bash 和 Python 3.10+。下载 Release ZIP 后解压并进入包目录，或执行前两条命令克隆。所有公开功能的项目文件都在包内，无需导入其他工程。

```bash
git clone --depth 1 --branch v1.2.0-original-appearance https://github.com/xkddyl/Team-TaiHe-OpenCalib-Lab.git
cd Team-TaiHe-OpenCalib-Lab
bash install.sh
bash verify.sh
bash launch.sh C
```

安装脚本原地检查，不联网或修改系统。支持带空格目录和从项目外使用脚本路径调用。

## 展示与教学互相独立

|命令|内容|状态|
|---|---|---|
|bash launch.sh room|仅原房间外壳。使用已安装的 Isaac Sim 6.0.1|OpenUSD 已核验，桌面待验|
|bash launch.sh A|完整原版实验室|BLOCKED，退出 77|
|bash launch.sh B|完整实验室与静态整车|BLOCKED，退出 77|
|bash launch.sh C|离线 Python 示例，仅依赖标准库|通过|
|bash launch.sh ros2-offline|ROS 2 Int32 序列化往返|通过|
|bash launch.sh ros2|同一进程内的本机整数发布订阅|已验证五个值，未验证跨进程通信|

在 Isaac Sim Python 环境中执行 bash verify.sh --usd 可严格检查 USD。也可把 ISAAC_PYTHON 指向该环境的 Python 可执行文件。桌面需要兼容 GPU、驱动和显示器。打开 scenes/Room.usda 后，可在 /World/Cameras 中选择 Panorama、Top 或 Observation。原观察位对准的位置现在为空。没有 pxr 时普通检查会明确跳过 USD 校验。

ROS 示例需要先在独立终端加载 ROS 2 Jazzy 环境，使用系统 Python、rclpy 和 std_msgs。示例仅传递数字 1 至 5，域 191，私有主题，本机发现。勿加载其他工程覆盖层。

[许可审计](docs/LICENSE_AUDIT.md) · [第三方声明](THIRD_PARTY_NOTICES.md) · [移植说明](docs/PORTABILITY_REPORT.md)
