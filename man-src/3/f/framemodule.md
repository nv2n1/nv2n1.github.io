---
title: "FrameModule(3)"
name: "framemodule"
section: "3"
letter: "f"
url: "/docs/linux/man/3-framemodule/"
description: "FrameModule – FrameModule"
---

<p>FrameModule – FrameModule</p>
<p> <br/> - 轮播图片控件</p>
 <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class kdk::KWidget 继承自QWidget,支持响应主题背景切换，图标主题切换，标题颜色响应窗口激活状态，内容区域分为side区和base区</p><h3>Functions</h3><pre><code>kdk::KWidget::KWidget (QWidget *parent=nullptr)
void kdk::KWidget::setIcon (const QIcon &amp;icon)
设置窗体图标 void kdk::KWidget::setIcon (const QString &amp;iconName)
设置窗体图标 void kdk::KWidget::setWidgetName (const QString &amp;widgetName)
设置窗体名称 QWidget * kdk::KWidget::sideBar ()
获取左边栏widget,通过setlayout添加自定义内容 QWidget * kdk::KWidget::baseBar ()
获取主内容区widget,通过setlayout添加自定义内容 KWindowButtonBar * kdk::KWidget::windowButtonBar ()
获取窗口三联组合控件，以控制是否显示最大化、最小化按钮和下拉菜单按钮；也可增加自定义按钮 KIconBar * kdk::KWidget::iconBar ()
获取窗口标题、图标组合控件，以控制相关样式 void kdk::KWidget::setLayoutType (LayoutType type)
设置布局结构类型 void kdk::KWidget::setWindowFlags (Qt::WindowFlags type)
设置窗口标志 void kdk::KWidget::setWindowFlag (Qt::WindowType flag, bool on=true)
设置窗口标志 void kdk::KWidget::setSidebarFollowMode (bool flag)
设置sidebar是否遵循系统更改宽度 bool kdk::KWidget::sidebarFollowMode ()
返回sidebar是否遵循系统更改宽度 bool kdk::KWidget::eventFilter (QObject *target, QEvent *event) override
virtual void kdk::KWidget::changeIconStyle ()
virtual void kdk::KWidget::changeTheme ()</code></pre><h2>Detailed Description</h2>
<p>轮播图片控件</p>
<p>{</p>
<p><b>Since</b></p>
<p>2.5.2.0</p><p>2.0.2.1 {</p>
<p>2.5.2.0 {</p> <h2>Function Documentation</h2> <h3>QWidget * kdk::KWidget::baseBar ()</h3>
<p>获取主内容区widget,通过setlayout添加自定义内容</p>
<p><b>Returns</b></p>
<p>返回主内容区widget</p> <h3><b>KIconBar</b> * kdk::KWidget::iconBar ()</h3>
<p>获取窗口标题、图标组合控件，以控制相关样式</p>
<p><b>Returns</b></p>
<p>返回窗口标题、图标组合控件</p> <h3>void kdk::KWidget::setIcon (const QIcon &amp; icon)</h3>
<p>设置窗体图标</p>
<p><b>Parameters</b></p>
<p><i>icon</i></p> <h3>void kdk::KWidget::setIcon (const QString &amp; iconName)</h3>
<p>设置窗体图标</p>
<p><b>Parameters</b></p>
<p><i>iconName</i> 直接指定系统目录中的图标名称，如'kylin-music'</p> <h3>void kdk::KWidget::setSidebarFollowMode (bool flag)</h3>
<p>设置sidebar是否遵循系统更改宽度</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>
<p><b>Since</b></p>
<p>1.2.0</p> <h3>void kdk::KWidget::setWidgetName (const QString &amp; widgetName)</h3>
<p>设置窗体名称</p>
<p><b>Parameters</b></p>
<p><i>widgetName</i></p> <h3>void kdk::KWidget::setWindowFlag (Qt::WindowType flag, bool on = true<i>)</i></h3>
<p>设置窗口标志</p>
<p><b>Parameters</b></p>
<p><i>flag</i>
<br/>
<i>on</i></p>
<p><b>Since</b></p>
<p>1.2.0</p> <h3>void kdk::KWidget::setWindowFlags (Qt::WindowFlags type)</h3>
<p>设置窗口标志</p>
<p><b>Parameters</b></p>
<p><i>type</i></p>
<p><b>Since</b></p>
<p>1.2.0</p> <h3>QWidget * kdk::KWidget::sideBar ()</h3>
<p>获取左边栏widget,通过setlayout添加自定义内容</p>
<p><b>Returns</b></p>
<p>返回左边栏widget</p> <h3>bool kdk::KWidget::sidebarFollowMode ()</h3>
<p>返回sidebar是否遵循系统更改宽度</p>
<p><b>Returns</b></p>  <p><b>Since</b></p>
<p>1.2.0</p> <h3><b>KWindowButtonBar</b> * kdk::KWidget::windowButtonBar ()</h3>
<p>获取窗口三联组合控件，以控制是否显示最大化、最小化按钮和下拉菜单按钮；也可增加自定义按钮</p>
<p><b>Returns</b></p>
<p>返回窗口三联组合控件</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
