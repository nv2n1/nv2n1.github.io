---
title: "kdk_KBreadCrumb(3)"
name: "kdk_kbreadcrumb"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kbreadcrumb/"
description: "kdk::KBreadCrumb – 面包屑控件"
---

<p>kdk::KBreadCrumb – 面包屑控件</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kbreadcrumb.h&gt;</code></pre><p>Inherits QTabBar.</p><h3>Public Member Functions</h3><p>KBreadCrumb (QWidget *parent=nullptr) void setIcon (const QIcon &amp;icon) 设置图标 QIcon icon () const 获取图标 bool isFlat () const 返回按钮边框是否凸起 void setFlat (bool flat) 设置按钮边框是否凸起</p><h3>Protected Member Functions</h3><pre><code>QSize tabSizeHint (int index) const
void paintEvent (QPaintEvent *event)</code></pre><h2>Detailed Description</h2>
<p>面包屑控件</p>

<p><b>Since</b></p>
<p>1.0.0</p> <h2>Member Function Documentation</h2> <h3>QIcon kdk::KBreadCrumb::icon () const</h3>
<p>获取图标</p>
<p><b>Returns</b></p>  <h3>bool kdk::KBreadCrumb::isFlat () const</h3>
<p>返回按钮边框是否凸起</p>
<p><b>Returns</b></p>  <h3>void kdk::KBreadCrumb::setFlat (bool flat)</h3>
<p>设置按钮边框是否凸起</p>
<p><b>Parameters</b></p>
<p><i>flat</i></p> <h3>void kdk::KBreadCrumb::setIcon (const QIcon &amp; icon)</h3>
<p>设置图标</p>
<p><b>Parameters</b></p>
<p><i>icon</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
