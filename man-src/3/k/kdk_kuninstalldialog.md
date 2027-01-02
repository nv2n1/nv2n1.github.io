---
title: "kdk_KUninstallDialog(3)"
name: "kdk_kuninstalldialog"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kuninstalldialog/"
description: "kdk::KUninstallDialog – 卸载对话框，当用户卸载时可能会弹出此提示对话框"
---

<p>kdk::KUninstallDialog – 卸载对话框，当用户卸载时可能会弹出此提示对话框</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kuninstalldialog.h&gt;</code></pre><p>Inherits kdk::KDialog.</p><h3>Public Member Functions</h3><p>KUninstallDialog (QString appName, QString appVersion, QWidget *parent=nullptr) QLabel * debAppNameLabel () debAppNameLabel QLabel * debNameLabel () 包名Label QLabel * debIconLabel () 包IconLabel QLabel * debVersionLabel () 包版本Label QPushButton * uninstallButtton () 卸载按钮</p><p>Public Member Functions inherited from kdk::KDialog KDialog (QWidget *parent=nullptr) void setWindowIcon (const QIcon &amp;icon) 设置对话框图标 void setWindowIcon (const QString &amp;iconName) 设置对话框图标 void setWindowTitle (const QString &amp;) 设置对话框标题名称 QPushButton * maximumButton () 获取最大化按钮 QPushButton * minimumButton () 获取最小化按钮 QPushButton * closeButton () 获取关闭按钮 KMenuButton * menuButton () 获取下拉菜单按钮 QWidget * mainWidget () 获取主内容区Widget KWindowButtonBar * windowButtonBar () windowButtonBar KIconBar * iconBar () iconBar</p><h3>Protected Member Functions</h3><pre><code>void changeTheme ()
Protected Member Functions inherited from kdk::KDialog
bool eventFilter (QObject *target, QEvent *event) override
void changeTheme ()
void changeIconStyle ()
QBoxLayout * mainLayout ()</code></pre><h2>Detailed Description</h2>
<p>卸载对话框，当用户卸载时可能会弹出此提示对话框</p>

<p><b>Since</b></p>
<p>1.0.0</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
