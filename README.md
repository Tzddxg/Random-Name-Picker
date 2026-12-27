# Random-Name-Picker
一个用Python+Tkinter编写的随机点名小程序

## GitHub Actions

仓库包含两个工作流：

### nightly

向 `main` 分支推送、提交指向 `main` 的 Pull Request，或手动运行 `nightly` 时，会自动使用 Nuitka 编译 Windows（`windows-latest`）和 Linux（`ubuntu-22.04`）两个平台并上传 Artifact，不会创建 Release。

- Windows：Artifact 名称为 `RNP_nightly_win_x64`，下载后的压缩包名为 `RNP_nightly_win_x64.zip`，解压后运行其中的 `main.exe`。
- Linux：下载 `RNP_nightly_linux_x64.tar.gz`，解压后运行其中的 `./main`。

两个产物都已一并打包 `student_data.json`。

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

本地编译需要安装构建依赖（以及可用的 C 编译器，Windows 上通常是 Visual Studio C++ 构建工具）。

Windows：

```bat
pip install -r requirements-build.txt
package\package-windows.bat
```

Linux（以 Ubuntu 22.04 为例）：

```bash
sudo apt-get install -y python3-tk tk-dev patchelf
pip install -r requirements-build.txt
./package/package-linux.sh
cp student_data.json out/main.dist/student_data.json
mv out/main.dist/main.bin out/main.dist/main
./out/main.dist/main
```
