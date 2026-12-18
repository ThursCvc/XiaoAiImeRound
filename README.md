# 小爱输入法圆角

**XiaoAiImeRound** 是一个 LSPosed 纯模块，用于让「超级小爱输入法」在普通输入框中也保持圆角键盘。

## 功能

- 强制超级小爱输入法的键盘容器在全部输入场景使用圆角轮廓
- 不修改键盘主题、按键样式或深浅色设置

## 适配版本

- `0.2.1788.e355a8f2`
- `0.2.1571.b691a20a`

| 项目 | 值 |
| --- | --- |
| 目标应用 | 超级小爱输入法 |
| 包名 | `com.xiaomi.type` |
| LSPosed API | 102 |

> 输入法更新后，内部混淆类名可能变化，模块可能失效，需要重新适配。当前版本已同时兼容 `0.2.1571.b691a20a` 和 `0.2.1788.e355a8f2`。

## 原理

原版输入法使用 `HyperMaterial` 控制键盘容器轮廓；系统搜索框等白名单场景会启用圆角，普通应用则是直角。

模块 Hook：

```text
0.2.1571.b691a20a：hb.n0.g()
0.2.1788.e355a8f2：b62.g()
```

使其固定返回 `true`，从而复用输入法原有的圆角轮廓，不重绘界面。

## 安装

1. 安装 APK
2. 在 LSPosed / Vector 管理器中启用「小爱输入法圆角」
3. 作用域勾选「超级小爱输入法」：`com.xiaomi.type`
4. 强行停止超级小爱输入法，或重启设备

## 构建

```powershell
$env:JAVA_HOME="C:\AndroidDev\jdk-21"
$env:ANDROID_HOME="C:\AndroidDev\sdk"
Set-Location "D:\XiaomiImeRound"
& "C:\AndroidDev\gradle-9.9.2\bin\gradle.bat" assembleRelease
```
