---
title: "kdk_KProgressCircle(3)"
name: "kdk_kprogresscircle"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kprogresscircle/"
description: "kdk::KProgressCircle – 以圆环样式显示进度，支持三种状态"
---

<p>kdk::KProgressCircle – 以圆环样式显示进度，支持三种状态</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kprogresscircle.h&gt;</code></pre><p>Inherits QWidget.</p><h3>Public Slots</h3><pre><code>void reset ()
void setRange (int minimum, int maximum)
void setMinimum (int minimum)
void setMaximum (int maximum)
void setValue (int value)</code></pre><h3>Signals</h3><pre><code>void valueChanged (int value)</code></pre><h3>Public Member Functions</h3><p>KProgressCircle (QWidget *parent=nullptr) int minimum () const 获取KProgressCircle最小值 int maximum () const 获取KProgressCircle最大值 int value () const 获取当前值 QString text () const 获取文本 void setTextVisible (bool visible) 设置文本是否可见 bool isTextVisible () const 返回文本是否可见 ProgressBarState state () 获取当前KProgressCircle状态 void setState (ProgressBarState state) 设置当前KProgressCircle状态</p><h3>Protected Member Functions</h3><p>void paintEvent (QPaintEvent *) override</p><h2>Detailed Description</h2>
<p>以圆环样式显示进度，支持三种状态</p>

<p><b>Since</b></p>
<p>1.0.0</p> <h2>Member Function Documentation</h2> <h3>bool kdk::KProgressCircle::isTextVisible () const</h3>
<p>返回文本是否可见</p>
<p><b>Returns</b></p>
<p>bool</p> <h3>int kdk::KProgressCircle::maximum () const</h3>
<p>获取KProgressCircle最大值</p>
<p><b>Returns</b></p>
<p>int</p> <h3>int kdk::KProgressCircle::minimum () const</h3>
<p>获取KProgressCircle最小值</p>
<p><b>Returns</b></p>
<p>int</p> <h3>void kdk::KProgressCircle::setState (<b>ProgressBarState</b> state)</h3>
<p>设置当前KProgressCircle状态</p>
<p><b>Parameters</b></p>
<p><i>state</i></p> <h3>void kdk::KProgressCircle::setTextVisible (bool visible)</h3>
<p>设置文本是否可见</p>
<p><b>Parameters</b></p>
<p><i>visible</i></p> <h3><b>ProgressBarState</b> kdk::KProgressCircle::state ()</h3>
<p>获取当前KProgressCircle状态</p>
<p><b>Returns</b></p>  <h3>QString kdk::KProgressCircle::text () const</h3>
<p>获取文本</p>
<p><b>Returns</b></p>
<p>QString</p> <h3>int kdk::KProgressCircle::value () const</h3>
<p>获取当前值</p>
<p><b>Returns</b></p>
<p>int</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
