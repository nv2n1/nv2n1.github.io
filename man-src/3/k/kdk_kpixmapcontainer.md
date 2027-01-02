---
title: "kdk_KPixmapContainer(3)"
name: "kdk_kpixmapcontainer"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kpixmapcontainer/"
description: "kdk::KPixmapContainer – 为指定的pixmap添加右上角消息提示气泡，样式类似微信头像的消息提示"
---

<p>kdk::KPixmapContainer – 为指定的pixmap添加右上角消息提示气泡，样式类似微信头像的消息提示</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kpixmapcontainer.h&gt;</code></pre><p>Inherits QWidget.</p><h3>Public Member Functions</h3><p>KPixmapContainer (QWidget *parent=nullptr) int value () const 获取值 void setValue (int value) 设置值 void setValueVisiable (bool flag) 设置值是否可见 bool isValueVisiable () const 获取值是否可见 void setPixmap (const QPixmap &amp;pixmap) 设置pixmap QPixmap pixmap () const 获取pixmap void clearValue () 清除值 QColor color () 返回背景色 void setColor (const QColor &amp;color) 设置背景色 int fontSize () 返回字体大小 void setFontSize (int size) 设置字体大小</p><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *event)</code></pre><h2>Detailed Description</h2>
<p>为指定的pixmap添加右上角消息提示气泡，样式类似微信头像的消息提示</p>

<p><b>Since</b></p>
<p>1.0.0</p>
<p><b>Examples</b> <br/> <b>testbadge/widget.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
