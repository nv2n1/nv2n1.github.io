---
title: "kdk_KSwitchButton(3)"
name: "kdk_kswitchbutton"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kswitchbutton/"
description: "kdk::KSwitchButton – 指示打开/关闭两种状态"
---

<p>kdk::KSwitchButton – 指示打开/关闭两种状态</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kswitchbutton.h&gt;</code></pre><p>Inherits QPushButton.</p><h3>Signals</h3><p>void stateChanged (bool) 当选中状态发生变化时，发出此信号</p><h3>Public Member Functions</h3><p>KSwitchButton (QWidget *parent=0) void setCheckable (bool) 设置是否可选中 bool isCheckable () const 返回是否可选中 bool isChecked () const 返回是否选中 void setChecked (bool) 设置是否选中 void setTranslucent (bool flag) 设置是否启用半透明效果 bool isTranslucent () 获取是否启用半透明效果</p><h3>Protected Member Functions</h3><p>void paintEvent (QPaintEvent *event) override void resizeEvent (QResizeEvent *event) override QSize sizeHint () const</p><h2>Detailed Description</h2>
<p>指示打开/关闭两种状态</p>

<p><b>Since</b></p>
<p>1.0.0</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
