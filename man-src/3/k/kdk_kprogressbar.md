---
title: "kdk_KProgressBar(3)"
name: "kdk_kprogressbar"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kprogressbar/"
description: "kdk::KProgressBar – 进度条，支持三种状态显示"
---

<p>kdk::KProgressBar – 进度条，支持三种状态显示</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kprogressbar.h&gt;</code></pre><p>Inherits QProgressBar.</p><h3>Public Member Functions</h3><p>KProgressBar (QWidget *parent) ProgressBarState state () 获取状态 void setState (ProgressBarState state) 设置状态 QString text () const override 获取文本 void setOrientation (Qt::Orientation) 设置方向 void setBodyWidth (int width) 设置进度条宽度 void setGradationColor (QColor color1, QColor color2) 设置首尾位置的渐变颜色 void setBackgroundColor (QColor color) 设置背景色 void setFillColor (QColor color) 设置填充色 void setGradation (bool flag) 是否启用自定义渐变色 bool gradation () 获取是否启用自定义渐变色 void setAnimation (bool flag) 是否启用动画 bool animation () 获取是否启用动画</p><h3>Protected Member Functions</h3><p>void paintEvent (QPaintEvent *event) override QSize sizeHint () const</p><h2>Detailed Description</h2>
<p>进度条，支持三种状态显示</p>
<p><b>Examples</b> <br/> <b>testprogressbar/widget.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
