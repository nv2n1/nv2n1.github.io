---
title: "kdk_KBaseFrame(3)"
name: "kdk_kbaseframe"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kbaseframe/"
description: "kdk::KBaseFrame"
---

<p>kdk::KBaseFrame</p> <h2>SYNOPSIS</h2>
<p>Inherits QFrame.</p><p>Inherited by kdk::KComboBoxFrame, kdk::KLineEditFrame, kdk::KPushButtonFrame, kdk::KRadioButtonFrame, kdk::KSettingGroup, kdk::KSliderFrame, and kdk::KSwitchButtonFrame.</p><h3>Public Types</h3><p>enum BorderRadiusStyle { Top, None, Bottom, Around }</p><h3>Signals</h3><pre><code>void tabletModeChanged (bool b)</code></pre><h3>Public Member Functions</h3><p>KBaseFrame (QWidget *parent=nullptr, BorderRadiusStyle style=Around, bool heightAdaptive=false) 构造函数 void setRadiusType (BorderRadiusStyle style) 设置圆角风格 bool getTabletMode () 获取平板模式 bool isContainer () 获取是否是一个容器frame，此时settinggroup需要设置的是其子frame的圆角 void setContainer (bool b=false) 设置该frame是否是一个容器frame,如果是同时setFrameShape(NoFrame)；</p><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *e)</code></pre><h2>Member Enumeration Documentation</h2> <h3>enum <b>kdk::KBaseFrame::BorderRadiusStyle</b></h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>Top </i><b></b><i></i></dt> 
<dd>顶部有圆角</dd> 
<dt><b></b><i>None </i><b></b><i></i></dt> 
<dd>没有圆角</dd> 
<dt><b></b><i>Bottom </i><b></b><i></i></dt> 
<dd>底部有圆角</dd> 
<dt><b></b><i>Around </i><b></b><i></i></dt> 
<dd>四周都有圆角</dd>
</dl> <h2>Constructor &amp; Destructor Documentation</h2> <h3>kdk::KBaseFrame::KBaseFrame (QWidget * parent = nullptr<i>, </i><b>BorderRadiusStyle</b><i> style = </i><b>Around</b><i></i><b>, bool heightAdaptive = false</b><i>) [explicit]</i><b></b></h3>
<p>构造函数</p>
<p><b>Parameters</b></p>
<p><i>parent</i> 父对象
<br/>
<i>style</i> 圆角风格枚举值
<br/>
<i>heightAdaptive</i> 是否自动调整高度，默认PC下60，平板模式64</p> <h2>Member Function Documentation</h2> <h3>bool kdk::KBaseFrame::getTabletMode ()</h3>
<p>获取平板模式</p>
<p><b>Returns</b></p>
<p>bool 是否是平板模式</p> <h3>bool kdk::KBaseFrame::isContainer ()</h3>
<p>获取是否是一个容器frame，此时settinggroup需要设置的是其子frame的圆角</p>
<p><b>Returns</b></p>
<p>bool 是/不是</p> <h3>void kdk::KBaseFrame::setContainer (bool b = false<b>)</b></h3>
<p>设置该frame是否是一个容器frame,如果是同时setFrameShape(NoFrame)；</p>
<p><b>Parameters</b></p>
<p><i>b</i> 是/不是</p> <h3>void kdk::KBaseFrame::setRadiusType (<b>BorderRadiusStyle</b> style)</h3>
<p>设置圆角风格</p>
<p><b>Parameters</b></p>
<p><i>style</i> 圆角风格枚举值</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
