---
title: "kdk_KWidget(3)"
name: "kdk_kwidget"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kwidget/"
description: "kdk::KWidget – 继承自QWidget,支持响应主题背景切换，图标主题切换，标题颜色响应窗口激活状态，内容区域分为side区和base区"
---

<p>kdk::KWidget – 继承自QWidget,支持响应主题背景切换，图标主题切换，标题颜色响应窗口激活状态，内容区域分为side区和base区</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kwidget.h&gt;</code></pre><p>Inherits QWidget, and ThemeController.</p><h3>Public Member Functions</h3><p>KWidget (QWidget *parent=nullptr) void setIcon (const QIcon &amp;icon) 设置窗体图标 void setIcon (const QString &amp;iconName) 设置窗体图标 void setWidgetName (const QString &amp;widgetName) 设置窗体名称 QWidget * sideBar () 获取左边栏widget,通过setlayout添加自定义内容 QWidget * baseBar () 获取主内容区widget,通过setlayout添加自定义内容 KWindowButtonBar * windowButtonBar () 获取窗口三联组合控件，以控制是否显示最大化、最小化按钮和下拉菜单按钮；也可增加自定义按钮 KIconBar * iconBar () 获取窗口标题、图标组合控件，以控制相关样式 void setLayoutType (LayoutType type) 设置布局结构类型 void setWindowFlags (Qt::WindowFlags type) 设置窗口标志 void setWindowFlag (Qt::WindowType flag, bool on=true) 设置窗口标志 void setSidebarFollowMode (bool flag) 设置sidebar是否遵循系统更改宽度 bool sidebarFollowMode () 返回sidebar是否遵循系统更改宽度</p><h3>Protected Member Functions</h3><pre><code>bool eventFilter (QObject *target, QEvent *event) override
virtual void changeIconStyle ()
virtual void changeTheme ()</code></pre><h2>Detailed Description</h2>
<p>继承自QWidget,支持响应主题背景切换，图标主题切换，标题颜色响应窗口激活状态，内容区域分为side区和base区</p>

<p><b>Since</b></p>
<p>1.0.0</p>
<p><b>Examples</b> <br/> <b>testDialog/widget.h</b>, <b>testPushbutton/widget.h</b>, <b>testWidget/testwidget.h</b>, <b>testbadge/widget.h</b>, <b>testballontip/widget.h</b>, <b>testinputdialog/widget.cpp</b>, <b>testinputdialog/widget.h</b>, <b>testnavigationbar/widget.h</b>, <b>testpasswordedit/widget.h</b>, <b>testprogressbar/widget.h</b>, <b>testprogressdialog/widget.cpp</b>, <b>testprogressdialog/widget.h</b>, <b>testsearchlinedit/widget.h</b>, <b>testsecuritylevelbar/widget.h</b>, <b>testslider/widget.h</b>, <b>testtabbar/widget.h</b>, and <b>testtoolbutton/widget.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
