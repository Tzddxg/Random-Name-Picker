# Random-Name-Picker
一个用Python+Tkinter编写的随机点名小程序

## 使用 GitHub Actions 编译

推送到 `main` 分支、提交 Pull Request，或在仓库的 **Actions** 页面选择 **Build Windows executable** 并点击 **Run workflow**，GitHub 就会在 Windows 上自动使用 Nuitka 编译。

Artifact 和 Release 附件都按 `RNP_V<版本号>_win_x64.zip` 命名，例如 `RNP_V1.1_win_x64.zip`；`RNP` 是 Random-Name-Picker 的缩写。构建成功后，在该次运行页面的 **Artifacts** 区域下载压缩包并解压，运行其中的 `main.exe` 即可（`student_data.json` 已一并打包）。

当 `main` 分支构建成功时，工作流还会自动创建 GitHub Release：

- Release 标签：`v<版本号>`，例如 `v1.1`
- Release 标题：`Random-Name-Picker v<版本号>`，例如 `Random-Name-Picker v1.1`
- Release 附件：`RNP_V<版本号>_win_x64.zip`，例如 `RNP_V1.1_win_x64.zip`

版本号规则：

- 直接推送到 `main` 时，自动取最新 Release 的版本号并将次版本号加 1，例如 `v1.0` → `v1.1`。
- 手动运行工作流时，可在 **Run workflow** 的 `version` 输入框中填写 `1.2` 或 `v1.2` 来指定版本号；留空时同样自动将上一版本号加 0.1。

本地编译需要安装构建依赖（以及可用的 C 编译器，Windows 上通常是 Visual Studio C++ 构建工具）：

```bat
pip install -r requirements-build.txt
package.bat
```
