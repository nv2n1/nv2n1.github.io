---
title: "kdk_KPressButton(3)"
name: "kdk_kpressbutton"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kpressbutton/"
description: "kdk::KPressButton – 按压按钮，可根据情况设置loading状态"
---

<p>kdk::KPressButton – 按压按钮，可根据情况设置loading状态</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kpressbutton.h&gt;</code></pre><p>Inherits QPushButton.</p><h3>Public Types</h3><p>enum ButtonType { NormalType, CircleType }</p><h3>Public Member Functions</h3><p>KPressButton (QWidget *parent=0) void setBorderRadius (int radius) 设置圆角 void setBorderRadius (int bottomLeft, int topLeft, int topRight, int bottomRight) 设置圆角 void setCheckable (bool) 设置是否可选中 bool isCheckable () const 返回是否可选中 void setChecked (bool) 设置是否选中 bool isChecked () const 返回是否选中 void setButtonType (ButtonType type) 设置button类型 KPressButton::ButtonType buttonType () 返回button类型 void setLoaingStatus (bool flag) 设置是否启用loading状态 bool isLoading () 返回是否启用loading状态 void setTranslucent (bool flag) 设置是否启用透明度 bool isTranslucent () 返回是否启用透明度</p><h3>Protected Member Functions</h3><p>void paintEvent (QPaintEvent *event) override</p><h2>Detailed Description</h2>
<p>按压按钮，可根据情况设置loading状态</p>

<p><b>Since</b></p>
<p>1.2.0</p> <h2>Member Function Documentation</h2> <h3>KPressButton::ButtonType kdk::KPressButton::buttonType ()</h3>
<p>返回button类型</p>
<p><b>Returns</b></p>  <h3>bool kdk::KPressButton::isCheckable () const</h3>
<p>返回是否可选中</p>
<p><b>Returns</b></p>  <h3>bool kdk::KPressButton::isChecked () const</h3>
<p>返回是否选中</p>
<p><b>Returns</b></p>  <h3>bool kdk::KPressButton::isLoading ()</h3>
<p>返回是否启用loading状态</p>
<p><b>Returns</b></p>  <h3>bool kdk::KPressButton::isTranslucent ()</h3>
<p>返回是否启用透明度</p>
<p><b>Returns</b></p>  <h3>void kdk::KPressButton::setBorderRadius (int bottomLeft, int topLeft, int topRight, int bottomRight)</h3>
<p>设置圆角</p>
<p><b>Parameters</b></p>
<p><i>buttomLeft</i>
<br/>
<i>topLeft</i>
<br/>
<i>topRight</i>
<br/>
<i>bottomRight</i></p> <h3>void kdk::KPressButton::setBorderRadius (int radius)</h3>
<p>设置圆角</p>
<p><b>Parameters</b></p>
<p><i>radius</i></p> <h3>void kdk::KPressButton::setButtonType (ButtonType type)</h3>
<p>设置button类型</p>
<p><b>Parameters</b></p>
<p><i>type</i></p> <h3>void kdk::KPressButton::setCheckable (bool)</h3>
<p>设置是否可选中</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KPressButton::setChecked (bool)</h3>
<p>设置是否选中</p>
<p><b>Returns</b></p>  <h3>void kdk::KPressButton::setLoaingStatus (bool flag)</h3>
<p>设置是否启用loading状态</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KPressButton::setTranslucent (bool flag)</h3>
<p>设置是否启用透明度</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
