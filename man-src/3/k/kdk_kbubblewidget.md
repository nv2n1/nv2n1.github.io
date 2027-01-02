---
title: "kdk_KBubbleWidget(3)"
name: "kdk_kbubblewidget"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kbubblewidget/"
description: "kdk::KBubbleWidget – 提供了一个带三角形窗体。"
---

<p>kdk::KBubbleWidget – 提供了一个带三角形窗体。</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kbubblewidget.h&gt;</code></pre><p>Inherits QWidget.</p><h3>Public Member Functions</h3><p>KBubbleWidget (QWidget *parent=nullptr) void setTailSize (const QSize &amp;size) 设置气泡尾部尺寸 QSize tailSize () 获取气泡尾部尺寸 void setTailPosition (TailDirection dirType, TailLocation locType=MiddleLocation) 设置气泡尾部显示位置 TailDirection tailDirection () 获取气泡尾部显示方向 TailLocation tailLocation () 获取气泡尾部显示位置 void setBorderRadius (int bottomLeft, int topLeft, int topRight, int bottomRight) 设置窗体圆角半径 void setBorderRadius (int radius) 设置窗体圆角半径 void setEnableBlur (bool flag) 设置是否启用毛玻璃效果 bool enableBlur () 获取是否已启用毛玻璃效果 void setOpacity (qreal opacity) 设置透明度 qreal opacity () 获取透明度 void setHighlightBackground (bool flag) 设置是否启用高亮背景色</p><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *)</code></pre><h2>Detailed Description</h2>
<p>提供了一个带三角形窗体。</p>

<p><b>Since</b></p>
<p>2.0.2.1</p> <h2>Member Function Documentation</h2> <h3>bool kdk::KBubbleWidget::enableBlur ()</h3>
<p>获取是否已启用毛玻璃效果</p>
<p><b>Returns</b></p>  <h3>qreal kdk::KBubbleWidget::opacity ()</h3>
<p>获取透明度</p>
<p><b>Returns</b></p>  <h3>void kdk::KBubbleWidget::setBorderRadius (int bottomLeft, int topLeft, int topRight, int bottomRight)</h3>
<p>设置窗体圆角半径</p>
<p><b>Parameters</b></p>
<p><i>bottomLeft</i>
<br/>
<i>topLeft</i>
<br/>
<i>topRight</i>
<br/>
<i>bottomRight</i></p> <h3>void kdk::KBubbleWidget::setBorderRadius (int radius)</h3>
<p>设置窗体圆角半径</p>
<p><b>Parameters</b></p>
<p><i>radius</i></p> <h3>void kdk::KBubbleWidget::setEnableBlur (bool flag)</h3>
<p>设置是否启用毛玻璃效果</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KBubbleWidget::setHighlightBackground (bool flag)</h3>
<p>设置是否启用高亮背景色</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>
<p><b>Since</b></p>
<p>2.4.1.0</p> <h3>void kdk::KBubbleWidget::setOpacity (qreal opacity)</h3>
<p>设置透明度</p>
<p><b>Parameters</b></p>
<p><i>opacity</i></p> <h3>void kdk::KBubbleWidget::setTailPosition (<b>TailDirection</b> dirType, <b>TailLocation</b> locType = MiddleLocation<b>)</b></h3>
<p>设置气泡尾部显示位置</p>
<p><b>Parameters</b></p>
<p><i>dirType</i>
<br/>
<i>locType</i></p> <h3>void kdk::KBubbleWidget::setTailSize (const QSize &amp; size)</h3>
<p>设置气泡尾部尺寸</p>
<p><b>Parameters</b></p>
<p><i>size</i></p> <h3><b>TailDirection</b> kdk::KBubbleWidget::tailDirection ()</h3>
<p>获取气泡尾部显示方向</p>
<p><b>Returns</b></p>
<p>左、上、右、下</p> <h3><b>TailLocation</b> kdk::KBubbleWidget::tailLocation ()</h3>
<p>获取气泡尾部显示位置</p>
<p><b>Returns</b></p>
<p>居左、居中、居右</p> <h3>QSize kdk::KBubbleWidget::tailSize ()</h3>
<p>获取气泡尾部尺寸</p>
<p><b>Returns</b></p>  
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
