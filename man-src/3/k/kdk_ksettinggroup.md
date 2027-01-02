---
title: "kdk_KSettingGroup(3)"
name: "kdk_ksettinggroup"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ksettinggroup/"
description: "kdk::KSettingGroup"
---

<p>kdk::KSettingGroup</p> <h2>SYNOPSIS</h2>
<p>Inherits kdk::KBaseFrame.</p><h3>Public Member Functions</h3><p>KSettingGroup (QWidget *parent=nullptr, Shape shape=QFrame::NoFrame, BorderRadiusStyle style=BorderRadiusStyle::None) 创建一个 Spacing 为 1 的垂直布局 Frame void addWidget (QFrame *item, bool autoUpdateShape=true, bool visible=true) 为 mainLayout 添加控件并更新圆角 void insertWidget (int index, QFrame *item, bool autoUpdateShape=true, bool visible=true) 为 mainLayout 添加控件并更新圆角 void removeWidget (QWidget *w, bool autoUpdateShape=true) 为 mainLayout 移除控件并更新圆角 void updateShape () 更新圆角 QVBoxLayout * layout () 获取 mainLayout void setLastRadiusStyle (BorderRadiusStyle style) 设置最后一个frame的圆角风格 void setOneRadiusStyle (BorderRadiusStyle style) 设置仅一个frame时的圆角风格 int showItemsCount () 获取显示的子控件个数 void removeAndDeleteAllWidget () 移除并删除所有子控件</p><p>Public Member Functions inherited from kdk::KBaseFrame KBaseFrame (QWidget *parent=nullptr, BorderRadiusStyle style=Around, bool heightAdaptive=false) 构造函数 void setRadiusType (BorderRadiusStyle style) 设置圆角风格 bool getTabletMode () 获取平板模式 bool isContainer () 获取是否是一个容器frame，此时settinggroup需要设置的是其子frame的圆角 void setContainer (bool b=false) 设置该frame是否是一个容器frame,如果是同时setFrameShape(NoFrame)；</p><h3>Protected Member Functions</h3><pre><code>bool eventFilter (QObject *watched, QEvent *event)
Protected Member Functions inherited from kdk::KBaseFrame
void paintEvent (QPaintEvent *e)</code></pre><h3>Additional Inherited Members</h3><p>Public Types inherited from kdk::KBaseFrame enum BorderRadiusStyle { Top, None, Bottom, Around }</p><pre><code>Signals inherited from kdk::KBaseFrame
void tabletModeChanged (bool b)</code></pre><h2>Constructor &amp; Destructor Documentation</h2> <h3>kdk::KSettingGroup::KSettingGroup (QWidget * parent = nullptr<b>, Shape shape = QFrame::NoFrame</b>, <b>BorderRadiusStyle</b> style = <b>BorderRadiusStyle::None</b><b>) [explicit]</b></h3>
<p>创建一个 Spacing 为 1 的垂直布局 Frame</p>
<p><b>Parameters</b></p>
<p><i>Shape</i> 设置frameShap
<br/>
<i>style</i> 设置圆角（None:无圆角,Top:上圆角,Bottom:下圆角,Around:四圆角）
<br/>
<i>parent</i></p> <h2>Member Function Documentation</h2> <h3>void kdk::KSettingGroup::addWidget (QFrame * item, bool autoUpdateShape = true<i>, bool visible = true</i>)</h3>
<p>为 mainLayout 添加控件并更新圆角</p>
<p><b>Parameters</b></p>
<p><i>item</i> 需要添加的控件
<br/>
<i>autoUpdateShape</i> 是否自动更新item圆角样式
<br/>
<i>visible</i> 实际未show控件时isVisible总是false，导致圆角无法正常，因此重新设置，应为Qt的BUG</p> <h3>void kdk::KSettingGroup::insertWidget (int index, QFrame * item, bool autoUpdateShape = true<i>, bool visible = true</i>)</h3>
<p>为 mainLayout 添加控件并更新圆角</p>
<p><b>Parameters</b></p>
<p><i>index</i> 序号
<br/>
<i>item</i> 需要添加的控件
<br/>
<i>autoUpdateShape</i> 是否自动更新item圆角样式
<br/>
<i>visible</i> 实际未show控件时isVisible总是false，导致圆角无法正常，因此重新设置，应为Qt的BUG</p> <h3>QVBoxLayout * kdk::KSettingGroup::layout ()</h3>
<p>获取 mainLayout</p>
<p><b>Returns</b></p>
<p>QVBoxLayout mainLayout</p> <h3>void kdk::KSettingGroup::removeWidget (QWidget * w, bool autoUpdateShape = true<b>)</b></h3>
<p>为 mainLayout 移除控件并更新圆角</p>
<p><b>Parameters</b></p>
<p><i>w</i> 需要移除的控件
<br/>
<i>autoUpdateShape</i> 是否自动更新item圆角样式</p> <h3>void kdk::KSettingGroup::setLastRadiusStyle (<b>BorderRadiusStyle</b> style)</h3>
<p>设置最后一个frame的圆角风格</p>
<p><b>Parameters</b></p>
<p><i>style</i> 圆角风格</p> <h3>void kdk::KSettingGroup::setOneRadiusStyle (<b>BorderRadiusStyle</b> style)</h3>
<p>设置仅一个frame时的圆角风格</p>
<p><b>Parameters</b></p>
<p><i>style</i></p> <h3>int kdk::KSettingGroup::showItemsCount ()</h3>
<p>获取显示的子控件个数</p>
<p><b>Returns</b></p>
<p>int 显示的子控件个数</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
