---
title: "kdk_KTabBar(3)"
name: "kdk_ktabbar"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ktabbar/"
description: "kdk::KTabBar – 支持三种样式"
---

<p>kdk::KTabBar – 支持三种样式</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ktabbar.h&gt;</code></pre><p>Inherits QTabBar.</p><h3>Signals</h3><p>void rightlicked (QPoint point) 鼠标右键信号</p><h3>Public Member Functions</h3><p>KTabBar (KTabBarStyle barStyle=SegmentLight, QWidget *parent=nullptr) void setTabBarStyle (KTabBarStyle barStyle) 设置TabBar样式 KTabBarStyle barStyle () 返回TabBar样式 void setBorderRadius (int radius) 设置圆角半径，只对SegmentDark，SegmentLight样式生效 int borderRadius () 获取圆角半径 void setBackgroundColor (const QColor &amp;color) 设置背景色</p><h3>Protected Member Functions</h3><pre><code>QSize sizeHint () const
QSize minimumTabSizeHint (int index) const
QSize tabSizeHint (int index) const
void paintEvent (QPaintEvent *event)</code></pre><h2>Detailed Description</h2>
<p>支持三种样式</p>

<p><b>Since</b></p>
<p>1.0.0</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
