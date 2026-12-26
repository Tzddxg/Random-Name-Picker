# Random-Name-Picker
一个用Python+Tkinter编写的随机点名小程序

## 使用 GitHub Actions 编译

推送到 `main` 分支、提交 Pull Request，或在仓库的 **Actions** 页面选择 **Build Windows executable** 并点击 **Run workflow**，GitHub 就会在 Windows 上自动使用 Nuitka 编译。

构建成功后，在该次运行页面的 **Artifacts** 区域下载 `Random-Name-Picker-windows` 并解压，运行其中的 `main.exe` 即可。`student_data.json` 已一并打包进 Artifact。

本地编译需要安装构建依赖（以及可用的 C 编译器，Windows 上通常是 Visual Studio C++ 构建工具）：

```bat
pip install -r requirements-build.txt
package.bat
```
