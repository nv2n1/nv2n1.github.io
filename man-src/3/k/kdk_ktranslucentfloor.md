---
title: "kdk_KTranslucentFloor(3)"
name: "kdk_ktranslucentfloor"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ktranslucentfloor/"
description: "kdk::KTranslucentFloor – 提供一个半透明底板，可作为基础窗体进行布局"
---

<p>kdk::KTranslucentFloor – 提供一个半透明底板，可作为基础窗体进行布局</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ktranslucentfloor.h&gt;</code></pre><p>Inherits QFrame.</p><h3>Public Member Functions</h3><p>KTranslucentFloor (QWidget *parent=nullptr) void setBorderRadius (int radius) 设置圆角半径 int borderRadius () 返回圆角半径 void setShadow (bool flag) 设置是否显示阴影 bool shadow () 返回是否显示阴影 void setEnableBlur (bool flag) 设置是否启用毛玻璃效果 bool enableBlur () 获取是否已启用毛玻璃效果 void setOpacity (qreal opacity) 设置透明度 qreal opacity () 获取透明度</p><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *)</code></pre><h2>Detailed Description</h2>
<p>提供一个半透明底板，可作为基础窗体进行布局</p>

<p><b>Since</b></p>
<p>1.2.0</p> <h2>Member Function Documentation</h2> <h3>int kdk::KTranslucentFloor::borderRadius ()</h3>
<p>返回圆角半径</p>
<p><b>Returns</b></p>  <h3>bool kdk::KTranslucentFloor::enableBlur ()</h3>
<p>获取是否已启用毛玻璃效果</p>
<p><b>Returns</b></p>  <h3>qreal kdk::KTranslucentFloor::opacity ()</h3>
<p>获取透明度</p>
<p><b>Returns</b></p>  <h3>void kdk::KTranslucentFloor::setBorderRadius (int radius)</h3>
<p>设置圆角半径</p>
<p><b>Parameters</b></p>
<p><i>radius</i></p> <h3>void kdk::KTranslucentFloor::setEnableBlur (bool flag)</h3>
<p>设置是否启用毛玻璃效果</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KTranslucentFloor::setOpacity (qreal opacity)</h3>
<p>设置透明度</p>
<p><b>Parameters</b></p>
<p><i>opacity</i></p> <h3>void kdk::KTranslucentFloor::setShadow (bool flag)</h3>
<p>设置是否显示阴影</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>bool kdk::KTranslucentFloor::shadow ()</h3>
<p>返回是否显示阴影</p>
<p><b>Returns</b></p>  
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
