---
title: "kdk_KSwitchButtonFrame(3)"
name: "kdk_kswitchbuttonframe"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kswitchbuttonframe/"
description: "kdk::KSwitchButtonFrame"
---

<p>kdk::KSwitchButtonFrame</p> <h2>SYNOPSIS</h2>
<p>Inherits kdk::KBaseFrame.</p><h3>Public Member Functions</h3><p>KSwitchButtonFrame (const QString title, QWidget *parent=nullptr, BorderRadiusStyle style=BorderRadiusStyle::None) 创建一个带 KSwitchButton 的 Frame void setHintText (QString &amp;hintText) 设置提示文案 KSwitchButton * switchButton () 获取 switchbutton KLabel * titleLabel () 获取label QHBoxLayout * mainHLayout () 获取layout</p><p>Public Member Functions inherited from kdk::KBaseFrame KBaseFrame (QWidget *parent=nullptr, BorderRadiusStyle style=Around, bool heightAdaptive=false) 构造函数 void setRadiusType (BorderRadiusStyle style) 设置圆角风格 bool getTabletMode () 获取平板模式 bool isContainer () 获取是否是一个容器frame，此时settinggroup需要设置的是其子frame的圆角 void setContainer (bool b=false) 设置该frame是否是一个容器frame,如果是同时setFrameShape(NoFrame)；</p><h3>Additional Inherited Members</h3><p>Public Types inherited from kdk::KBaseFrame enum BorderRadiusStyle { Top, None, Bottom, Around }</p><pre><code>Signals inherited from kdk::KBaseFrame
void tabletModeChanged (bool b)
Protected Member Functions inherited from kdk::KBaseFrame
void paintEvent (QPaintEvent *e)</code></pre><h2>Constructor &amp; Destructor Documentation</h2> <h3>kdk::KSwitchButtonFrame::KSwitchButtonFrame (const QString title, QWidget * parent = nullptr<b>, </b><b>BorderRadiusStyle</b><b> style = </b><b>BorderRadiusStyle::None</b><b></b><b>) [explicit]</b><b></b></h3>
<p>创建一个带 <b>KSwitchButton</b> 的 Frame</p>
<p><b>Parameters</b></p>
<p><i>title</i> text of m_settingName
<br/>
<i>style</i> 设置圆角（None:无圆角,Top:上圆角,Bottom:下圆角,Around:四圆角）
<br/>
<i>parent</i></p> <h2>Member Function Documentation</h2> <h3>QHBoxLayout * kdk::KSwitchButtonFrame::mainHLayout ()</h3>
<p>获取layout</p>
<p><b>Returns</b></p>
<p>QHBoxLayout</p> <h3>void kdk::KSwitchButtonFrame::setHintText (QString &amp; hintText)</h3>
<p>设置提示文案</p>
<p><b>Parameters</b></p>
<p><i>hintText</i></p> <h3><b>KSwitchButton</b> * kdk::KSwitchButtonFrame::switchButton ()</h3>
<p>获取 switchbutton</p>
<p><b>Returns</b></p>
<p><b>KSlider</b>: m_slider</p> <h3><b>KLabel</b> * kdk::KSwitchButtonFrame::titleLabel ()</h3>
<p>获取label</p>
<p><b>Returns</b></p>
<p>QLabel</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
