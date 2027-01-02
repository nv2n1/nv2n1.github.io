---
title: "kdk_KSliderFrame(3)"
name: "kdk_ksliderframe"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ksliderframe/"
description: "kdk::KSliderFrame"
---

<p>kdk::KSliderFrame</p> <h2>SYNOPSIS</h2>
<p>Inherits kdk::KBaseFrame.</p><h3>Public Member Functions</h3><p>KSliderFrame (QString title, bool hasNode, QWidget *parent=nullptr, BorderRadiusStyle style=BorderRadiusStyle::None, Qt::Orientation orientation=Qt::Horizontal) 创建一个带 KSlider 的 Frame KSlider * slider () 获取 m_slider QLabel * leftLabel () 获取滑动条左侧label QLabel * rightLabel () 获取滑动条右侧label KLabel * titleLabel () 获取label QHBoxLayout * mainHLayout () 获取layout</p><p>Public Member Functions inherited from kdk::KBaseFrame KBaseFrame (QWidget *parent=nullptr, BorderRadiusStyle style=Around, bool heightAdaptive=false) 构造函数 void setRadiusType (BorderRadiusStyle style) 设置圆角风格 bool getTabletMode () 获取平板模式 bool isContainer () 获取是否是一个容器frame，此时settinggroup需要设置的是其子frame的圆角 void setContainer (bool b=false) 设置该frame是否是一个容器frame,如果是同时setFrameShape(NoFrame)；</p><h3>Additional Inherited Members</h3><p>Public Types inherited from kdk::KBaseFrame enum BorderRadiusStyle { Top, None, Bottom, Around }</p><pre><code>Signals inherited from kdk::KBaseFrame
void tabletModeChanged (bool b)
Protected Member Functions inherited from kdk::KBaseFrame
void paintEvent (QPaintEvent *e)</code></pre><h2>Constructor &amp; Destructor Documentation</h2> <h3>kdk::KSliderFrame::KSliderFrame (QString title, bool hasNode, QWidget * parent = nullptr<b>, </b><b>BorderRadiusStyle</b><b> style = </b><b>BorderRadiusStyle::None</b><b></b><b>, Qt::Orientation orientation = Qt::Horizontal</b><b>) [explicit]</b><b></b></h3>
<p>创建一个带 <b>KSlider</b> 的 Frame</p>
<p><b>Parameters</b></p>
<p><i>title</i> text of m_settingName
<br/>
<i>hasNode</i> 是否带节点
<br/>
<i>style</i> 设置圆角（None:无圆角,Top:上圆角,Bottom:下圆角,Around:四圆角）
<br/>
<i>parent</i></p> <h2>Member Function Documentation</h2> <h3>QLabel * kdk::KSliderFrame::leftLabel ()</h3>
<p>获取滑动条左侧label</p>
<p><b>Returns</b></p>
<p>QLabel</p> <h3>QHBoxLayout * kdk::KSliderFrame::mainHLayout ()</h3>
<p>获取layout</p>
<p><b>Returns</b></p>
<p>QHBoxLayout</p> <h3>QLabel * kdk::KSliderFrame::rightLabel ()</h3>
<p>获取滑动条右侧label</p>
<p><b>Returns</b></p>
<p>QLabel</p> <h3><b>KSlider</b> * kdk::KSliderFrame::slider ()</h3>
<p>获取 m_slider</p>
<p><b>Returns</b></p>
<p><b>KSlider</b></p> <h3><b>KLabel</b> * kdk::KSliderFrame::titleLabel ()</h3>
<p>获取label</p>
<p><b>Returns</b></p>
<p>QLabel</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
