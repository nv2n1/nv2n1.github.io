---
title: "kdk_KDialog(3)"
name: "kdk_kdialog"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kdialog/"
description: "kdk::KDialog – 继承自 QDialog，支持响应式主题背景切换和图标主题切换、 标题颜色响应窗口激活状态"
---

<p>kdk::KDialog – 继承自 QDialog，支持响应式主题背景切换和图标主题切换、 标题颜色响应窗口激活状态</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kdialog.h&gt;</code></pre><p>Inherits QDialog, and ThemeController.</p><p>Inherited by kdk::KAboutDialog, kdk::KInputDialog, kdk::KMessageBox, kdk::KProgressDialog, kdk::KSecurityQuestionDialog, and kdk::KUninstallDialog.</p><h3>Public Member Functions</h3><p>KDialog (QWidget *parent=nullptr) void setWindowIcon (const QIcon &amp;icon) 设置对话框图标 void setWindowIcon (const QString &amp;iconName) 设置对话框图标 void setWindowTitle (const QString &amp;) 设置对话框标题名称 QPushButton * maximumButton () 获取最大化按钮 QPushButton * minimumButton () 获取最小化按钮 QPushButton * closeButton () 获取关闭按钮 KMenuButton * menuButton () 获取下拉菜单按钮 QWidget * mainWidget () 获取主内容区Widget KWindowButtonBar * windowButtonBar () windowButtonBar KIconBar * iconBar () iconBar</p><h3>Protected Member Functions</h3><pre><code>bool eventFilter (QObject *target, QEvent *event) override
void changeTheme ()
void changeIconStyle ()
QBoxLayout * mainLayout ()</code></pre><h2>Detailed Description</h2>
<p>继承自 QDialog，支持响应式主题背景切换和图标主题切换、 标题颜色响应窗口激活状态</p>

<p><b>Since</b></p>
<p>1.0.0</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
