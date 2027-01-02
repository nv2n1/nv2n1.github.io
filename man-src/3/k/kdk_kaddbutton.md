---
title: "kdk_KAddButton(3)"
name: "kdk_kaddbutton"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kaddbutton/"
description: "kdk::KAddButton"
---

<p>kdk::KAddButton</p> <h2>SYNOPSIS</h2>
<p>Inherits QPushButton.</p><h3>Signals</h3><pre><code>void tabletModeChanged (bool b)</code></pre><h3>Public Member Functions</h3><p>KAddButton (QWidget *parent=nullptr, KBaseFrame::BorderRadiusStyle style=KBaseFrame::BorderRadiusStyle::Bottom, bool heightAdaptive=true) void setRadiusType (KBaseFrame::BorderRadiusStyle style) 设置圆角模式 bool getTabletMode () 获取平板模式 void setHeightAdaptive (bool flag) 设置高度是否自适应</p><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *event)</code></pre><h2>Member Function Documentation</h2> <h3>bool kdk::KAddButton::getTabletMode ()</h3>
<p>获取平板模式</p>
<p><b>Returns</b></p>
<p>bool 是否是平板模式</p> <h3>void kdk::KAddButton::setHeightAdaptive (bool flag)</h3>
<p>设置高度是否自适应</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KAddButton::setRadiusType (<b>KBaseFrame::BorderRadiusStyle</b> style)</h3>
<p>设置圆角模式</p>
<p><b>Parameters</b></p>
<p><i>style</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
