---
title: "SliderModule(3)"
name: "slidermodule"
section: "3"
letter: "s"
url: "/docs/linux/man/3-slidermodule/"
description: "SliderModule – SliderModule"
---

<p>SliderModule – SliderModule</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class kdk::KSlider 支持三种样式的滑动条 非步数关系：步数为1，可以在任意位置点击和拖拽 步数关系：步数为固定值，可根据步数值点击和拖拽 节点关系：步数为节点间隔，可根据节点间隔点击和拖拽</p><h3>Enumerations</h3><p>enum KSliderType { SmoothSlider, StepSlider, NodeSlider, SingleSelectSlider }</p><h3>Functions</h3><p>kdk::KSlider::KSlider (QWidget *parent) kdk::KSlider::KSlider (Qt::Orientation orientation, QWidget *parent=nullptr) void kdk::KSlider::setTickInterval (int interval) 设置节点间隔 void kdk::KSlider::setSliderType (KSliderType type) 设置滑动条类型 KSliderType kdk::KSlider::sliderType () 获取滑动条类型 int kdk::KSlider::tickInterval () const 获取节点间隔 void kdk::KSlider::setValue (int) 设置值 void kdk::KSlider::setNodeVisible (bool flag) 设置是否显示节点 bool kdk::KSlider::nodeVisible () 获取是否显示节点 void kdk::KSlider::setToolTip (const QString &amp;) 设置tooltip QString kdk::KSlider::toolTip () const 获取toolTip void kdk::KSlider::setTranslucent (bool flag) 设置是否启用半透明效果 bool kdk::KSlider::isTranslucent () 获取是否启用半透明效果 void kdk::KSlider::paintEvent (QPaintEvent *event) void kdk::KSlider::resizeEvent (QResizeEvent *event) void kdk::KSlider::mousePressEvent (QMouseEvent *event) void kdk::KSlider::mouseReleaseEvent (QMouseEvent *event) void kdk::KSlider::mouseMoveEvent (QMouseEvent *event) void kdk::KSlider::wheelEvent (QWheelEvent *event) bool kdk::KSlider::eventFilter (QObject *watched, QEvent *event) QSize kdk::KSlider::sizeHint () const override</p> <h2>Function Documentation</h2> <h3>bool kdk::KSlider::isTranslucent ()</h3>
<p>获取是否启用半透明效果</p>
<p><b>Since</b></p>
<p>1.2.0</p>
<p><b>Returns</b></p>
<p>flag</p> <h3>bool kdk::KSlider::nodeVisible ()</h3>
<p>获取是否显示节点</p>
<p><b>Returns</b></p>  <h3>void kdk::KSlider::setNodeVisible (bool flag)</h3>
<p>设置是否显示节点</p>
<p><b>Returns</b></p>  <h3>void kdk::KSlider::setSliderType (KSliderType type)</h3>
<p>设置滑动条类型</p>
<p><b>Parameters</b></p>
<p><i>type</i></p> <h3>void kdk::KSlider::setTickInterval (int interval)</h3>
<p>设置节点间隔</p>
<p><b>Parameters</b></p>
<p><i>interval</i></p> <h3>void kdk::KSlider::setToolTip (const QString &amp;)</h3>
<p>设置tooltip</p>
<p><b>Since</b></p>
<p>1.2.0</p> <h3>void kdk::KSlider::setTranslucent (bool flag)</h3>
<p>设置是否启用半透明效果</p>
<p><b>Since</b></p>
<p>1.2.0</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>KSliderType kdk::KSlider::sliderType ()</h3>
<p>获取滑动条类型</p>
<p><b>Returns</b></p>  <h3>int kdk::KSlider::tickInterval () const</h3>
<p>获取节点间隔</p>
<p><b>Returns</b></p>  <h3>QString kdk::KSlider::toolTip () const</h3>
<p>获取toolTip</p>
<p><b>Since</b></p>
<p>1.2.0</p>
<p><b>Returns</b></p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
