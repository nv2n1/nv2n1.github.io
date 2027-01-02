---
title: "kdk_KAboutDialog(3)"
name: "kdk_kaboutdialog"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kaboutdialog/"
description: "kdk::KAboutDialog – 关于对话框，支持两种样式，一种是无特定说明的，另一种是有特定说明的。"
---

<p>kdk::KAboutDialog – 关于对话框，支持两种样式，一种是无特定说明的，另一种是有特定说明的。</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kaboutdialog.h&gt;</code></pre><p>Inherits kdk::KDialog.</p><h3>Public Member Functions</h3><p>KAboutDialog (QWidget *parent=nullptr, const QIcon &amp;appIcon=QIcon(), const QString &amp;appName='', const QString &amp;appVersion='', const QString &amp;appInfo='') void setAppIcon (const QIcon &amp;icon) 设置应用程序图标 void setAppName (const QString &amp;appName) 设置应用程序名称 QString appName () 获取应用程序名称 void setAppVersion (const QString &amp;appVersion) 设置应用程序版本号 QString appVersion () 获取应用程序版本号 void setBodyText (const QString &amp;bodyText) 设置具体的说明内容 QString bodyText () 获取具体的说明内容 void setAppSupport (const QString &amp;appSupport) 设置服务与支持邮箱，有默认缺省 QString appSupport () 获取服务与支持邮箱 void setBodyTextVisiable (bool flag) 设置是否显示说明内容,应设计要求，1.2.0.9中不再显示说明内容 void setAppPrivacyLabelVisible (bool flag) 设置隐私按钮是否可见 bool AppPrivacyLabelIsVisible () 返回隐私按钮是否可见</p><p>Public Member Functions inherited from kdk::KDialog KDialog (QWidget *parent=nullptr) void setWindowIcon (const QIcon &amp;icon) 设置对话框图标 void setWindowIcon (const QString &amp;iconName) 设置对话框图标 void setWindowTitle (const QString &amp;) 设置对话框标题名称 QPushButton * maximumButton () 获取最大化按钮 QPushButton * minimumButton () 获取最小化按钮 QPushButton * closeButton () 获取关闭按钮 KMenuButton * menuButton () 获取下拉菜单按钮 QWidget * mainWidget () 获取主内容区Widget KWindowButtonBar * windowButtonBar () windowButtonBar KIconBar * iconBar () iconBar</p><h3>Protected Member Functions</h3><p>void changeTheme () override void paintEvent (QPaintEvent *paintEvent) override</p><pre><code>Protected Member Functions inherited from kdk::KDialog
bool eventFilter (QObject *target, QEvent *event) override
void changeTheme ()
void changeIconStyle ()
QBoxLayout * mainLayout ()</code></pre><h2>Detailed Description</h2>
<p>关于对话框，支持两种样式，一种是无特定说明的，另一种是有特定说明的。</p>

<p><b>Since</b></p>
<p>1.0.0</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
