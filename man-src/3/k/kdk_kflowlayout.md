---
title: "kdk_KFlowLayout(3)"
name: "kdk_kflowlayout"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kflowlayout/"
description: "kdk::KFlowLayout"
---

<p>kdk::KFlowLayout</p> <h2>SYNOPSIS</h2>
<p>Inherits QLayout.</p><h3>Public Member Functions</h3><p>KFlowLayout (QWidget *parent, bool home=false, int margin=-1, int hSpacing=-1, int vSpacing=-1) 创建一个父对象为parent，边距为margin，水平间距为hSpacing，垂直间距为vSpacing的布局。 KFlowLayout (int margin=-1, int hSpacing=-1, int vSpacing=-1) 创建一个边距为margin，水平间距为hSpacing，垂直间距为vSpacing的布局。 int horizontalSpacing () const 水平间距 int verticalSpacing () const 垂直间距</p><h3>Protected Member Functions</h3><p>void addItem (QLayoutItem *item) Q_DECL_OVERRIDE Qt::Orientations expandingDirections () const Q_DECL_OVERRIDE bool hasHeightForWidth () const Q_DECL_OVERRIDE int heightForWidth (int) const Q_DECL_OVERRIDE int count () const Q_DECL_OVERRIDE QLayoutItem * itemAt (int index) const Q_DECL_OVERRIDE QSize minimumSize () const Q_DECL_OVERRIDE void setGeometry (const QRect &amp;rect) Q_DECL_OVERRIDE QSize sizeHint () const Q_DECL_OVERRIDE QLayoutItem * takeAt (int index) Q_DECL_OVERRIDE</p><h2>Constructor &amp; Destructor Documentation</h2> <h3>kdk::KFlowLayout::KFlowLayout (QWidget * parent, bool home = false<b>, int margin = -1</b>, int hSpacing = -1<b>, int vSpacing = -1</b>) [explicit]<b></b></h3>
<p>创建一个父对象为parent，边距为margin，水平间距为hSpacing，垂直间距为vSpacing的布局。</p>
<p><b>Parameters</b></p>
<p><i>home</i> 是否首页布局
<br/>
<i>margin</i> 边距
<br/>
<i>hSpacing</i> 水平间距
<br/>
<i>vSpacing</i> 垂直间距
<br/>
<i>parent</i></p> <h3>kdk::KFlowLayout::KFlowLayout (int margin = -1<i>, int hSpacing = -1</i>, int vSpacing = -1<i>) [explicit]</i></h3>
<p>创建一个边距为margin，水平间距为hSpacing，垂直间距为vSpacing的布局。</p>
<p><b>Parameters</b></p>
<p><i>margin</i> 边距
<br/>
<i>hSpacing</i> 水平间距
<br/>
<i>vSpacing</i> 垂直间距</p> <h2>Member Function Documentation</h2> <h3>int kdk::KFlowLayout::horizontalSpacing () const</h3>
<p>水平间距</p>
<p><b>Parameters</b></p>
<p><i>无</i></p> <h3>int kdk::KFlowLayout::verticalSpacing () const</h3>
<p>垂直间距</p>
<p><b>Parameters</b></p>
<p><i>无</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
