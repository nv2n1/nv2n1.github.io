---
title: "kdk_KBadge(3)"
name: "kdk_kbadge"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kbadge/"
description: "kdk::KBadge – 消息提醒气泡"
---

<p>kdk::KBadge – 消息提醒气泡</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kbadge.h&gt;</code></pre><p>Inherits QWidget.</p><h3>Public Member Functions</h3><p>KBadge (QWidget *parent) int value () 返回值 void setValue (int value) 设置值，最大显示数值为999，大于999显示'...' void setValueVisiable (bool flag) 设置值是否可见 bool isValueVisiable () const 获取值是否可见 QColor color () 获取背景色 void setColor (const QColor &amp;color) 设置背景色 int fontSize () 获取字体大小 void setFontSize (int size) 设置字体大小</p><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *event)
void resizeEvent (QResizeEvent *event)</code></pre><h2>Detailed Description</h2>
<p>消息提醒气泡</p>

<p><b>Since</b></p>
<p>1.0.0</p>
<p><b>Examples</b> <br/> <b>testbadge/widget.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
