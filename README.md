# Random-Name-Picker

一个用 Python + Tkinter 编写的随机点名小程序，支持 Windows 和 Linux。

## 功能

- 从 `config.json` 读取学生名单，按学号添加或删除学生
- 支持“全选”和“重置”当前点名名单
- 可设置每次点名学生人数，人数不能超过当前名单人数
- 开始点名后随机滚动显示抽中的学生，点击停止后保留最终结果
- 可勾选“自动删除被点名学生”，停止点名后自动从当前名单中移除被点名学生
- 学生列表和抽中列表支持自动换行、纵向滚动，窗口也可以纵向拉伸
- 支持通过 `config.json` 启用自定义字体
- 通过 GitHub Actions 自动构建 Windows 与 Linux 成品

## 使用方法

### 1. 配置 config.json

程序会从**运行时的当前目录**读取 `./config.json`。默认内容如下：

```json
{
  "custom_font": {
    "enable": false,
    "path": "path/to/font"
  },
  "student_data": {
    "1": "张三",
    "2": "李四",
    "3": "王五"
  }
}
```

配置说明：

- `student_data`：键是学号，值是学生姓名。程序启动时会把这名学生加入当前点名名单。
- `custom_font.enable`：`false` 时使用默认字体“微软雅黑”；`true` 时加载 `path` 指定的字体文件。
- `custom_font.path`：字体文件路径，支持 `.ttf`、`.otf` 等字体文件；相对路径相对于程序运行时的当前目录，也可以使用绝对路径。
- 修改 `config.json` 后需要重启程序才会生效。在界面上添加或删除学生只影响当前运行，不会写回 `config.json`。
- Linux 系统如果没有“微软雅黑”，建议启用自定义字体，或在 `custom_font.path` 中指定一个包含中文字符的字体文件。

### 2. 运行程序

#### 直接运行打包版本

- **Windows**：下载 Release 中的 `RNP_v<版本号>_win_x64.zip`，解压后运行 `main.exe`。
- **Linux**：下载 Release 中的 `RNP_v<版本号>_linux_x64.zip`，解压后运行 `./main`。如果提示权限不足，先执行 `chmod +x main`。
- **nightly 构建**：
  - Windows：`RNP_nightly_win_x64.zip`，解压后运行 `main.exe`。
  - Linux：`RNP_nightly_linux_x64.tar.gz`，解压后运行 `./main`。

打包版本中已经包含 `config.json`，运行前可以直接编辑它来修改学生名单和字体设置。建议进入解压后的目录再启动程序，否则程序可能会读取到其他目录下的 `config.json`。

#### 从源码运行

需要 Python 3 和 Tkinter（GitHub Actions 使用 Python 3.14），在项目根目录执行：

```bash
pip install -r requirements.txt
python main.py
```

Linux 下如果缺少 Tkinter，可以先安装：

```bash
sudo apt-get install -y python3-tk
```

### 3. 界面操作

1. 在“输入学号”中输入学号，点击“添加”把对应学生加入当前点名名单；点击“删除”把该学生从当前名单移除。
2. “全选”会把 `config.json` 中的全部学生加入当前名单；“重置”会清空当前名单。
3. 点击 `-` 或 `+` 调整点名人数，点名人数不能大于当前名单人数。
4. 点击“开始点名”开始随机抽取，点击“停止点名”停止并保留当前抽中结果。
5. 勾选“自动删除被点名学生”后，停止点名时会自动把本轮抽中的学生从当前名单中移除。
6. 学生列表和抽中列表内容较多时会自动换行，可通过右侧滚动条或鼠标滚轮查看；也可以拉高窗口显示更多内容。

## GitHub Actions

仓库包含两个工作流：

### nightly

向 `main` 分支推送、提交指向 `main` 的 Pull Request，或手动运行 `nightly` 时，会自动使用 Nuitka 编译 Windows（`windows-latest`）和 Linux（`ubuntu-22.04`）两个平台并上传 Artifact，不会创建 Release。

- Windows：Artifact 名称为 `RNP_nightly_win_x64`，下载后的压缩包名为 `RNP_nightly_win_x64.zip`，解压后运行其中的 `main.exe`。
- Linux：下载 `RNP_nightly_linux_x64.tar.gz`，解压后运行其中的 `./main`。

两个产物都已一并打包 `config.json`。

### release

正式发布时，在仓库的 **Actions** 页面选择 `release`，点击 **Run workflow**，选择 `main` 分支，并按需填写：

- `version`：版本号，例如 `1.3` 或 `v1.3`；留空则自动取最新 Release 版本号并将次版本号加 1。
- `release_notes`：版本介绍，会写入 Release 正文；留空则自动生成 Release Notes。

构建成功后会创建 GitHub Release（同时包含 Windows 与 Linux 构建）：

- Release 标签：`v<版本号>`，例如 `v1.3`
- Release 标题：`Random-Name-Picker v<版本号>`，例如 `Random-Name-Picker v1.3`
- Release 附件：
  - `RNP_v<版本号>_win_x64.zip`，例如 `RNP_v1.3_win_x64.zip`
  - `RNP_v<版本号>_linux_x64.zip`，例如 `RNP_v1.3_linux_x64.zip`（解压后运行 `./main`）

版本号规则：

- 填写了 `version` 时使用填写的版本号；`1.3` 和 `v1.3` 都可以。
- 未填写 `version` 时，自动取最新 Release 的版本号并将次版本号加 1，例如 `v1.2` → `v1.3`。
- 如果对应版本已经存在 Release，则跳过创建。
- 只有 `main` 分支会创建 Release。

## 本地打包

本地打包需要安装构建依赖，并且系统中有可用的 C 编译器。构建依赖包含 Nuitka、pyglet 和 fonttools：

```bash
pip install -r requirements-build.txt
```

### Windows

Windows 上通常需要 Visual Studio C++ 构建工具。

```bat
package\package-windows.bat
copy config.json out\main.dist\config.json
out\main.dist\main.exe
```

分发时打包整个 `out\main.dist\` 目录。

### Linux（以 Ubuntu 22.04 为例）

```bash
sudo apt-get update
sudo apt-get install -y python3-tk tk-dev patchelf
pip install -r requirements-build.txt
./package/package-linux.sh
cp config.json out/main.dist/config.json
cp icon.ico out/main.dist/icon.ico
mv out/main.dist/main.bin out/main.dist/main
chmod +x out/main.dist/main
cd out/main.dist
./main
```

Linux 下 Nuitka 生成的 `main.bin` 需要重命名为 `main`，并复制 `config.json` 和 `icon.ico` 到 `out/main.dist/`。分发时打包整个 `out/main.dist/` 目录。
