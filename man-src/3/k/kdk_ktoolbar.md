---
title: "kdk_KToolBar(3)"
name: "kdk_ktoolbar"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ktoolbar/"
description: "kdk::KToolBar"
---

<p>kdk::KToolBar</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ktoolbar.h&gt;</code></pre><p>Inherits QWidget.</p><h3>Public Member Functions</h3><pre><code>KToolBar (QWidget *parent=nullptr)
Qt::Orientation orientation ()
void setOrientation (Qt::Orientation orientation)
KToolButton * addButton (QIcon icon)
KToolButton * addButton (QString string)
QList&lt; KToolButton * &gt; addButton (QList&lt; QIcon &gt; list)
QList&lt; KToolButton * &gt; addButton (QList&lt; QString &gt; list)
QList&lt; KToolButton * &gt; buttonList ()
void removeButton (KToolButton *button)
void removeButton (int id)
void removeButton (QList&lt; KToolButton * &gt; list)
void setBorderRadius (int radius)
int borderRadius ()
void setExclusive (bool)
bool exclusive ()
void setCheckable (bool flag)
bool isCheckable ()
QList&lt; KToolButton * &gt; checkedButton ()
void setLineVisible (bool flag)
bool isLineVisible ()
void setBackgroundColorEnabled (bool flag)
bool backgroundColorEnabled ()</code></pre><h3>Protected Member Functions</h3><pre><code>void paintEvent (QPaintEvent *event)</code></pre><h2>Detailed Description</h2>
<p><b>Since</b></p>
<p>2.5.2.0</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
