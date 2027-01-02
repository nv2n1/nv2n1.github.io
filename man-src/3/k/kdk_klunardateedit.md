---
title: "kdk_KLunarDateEdit(3)"
name: "kdk_klunardateedit"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_klunardateedit/"
description: "kdk::KLunarDateEdit"
---

<p>kdk::KLunarDateEdit</p> <h2>SYNOPSIS</h2>
<p>Inherits QWidget.</p><h3>Signals</h3><pre><code>void dateChanged (QDate)</code></pre><h3>Public Member Functions</h3><p>KLunarDateEdit (QWidget *parent=nullptr) void setShowLunar (bool showLunar) 是否显示农历 QDateTimeEdit * getDateEdit () 获取控件中的DateEdit控件</p><h3>Protected Member Functions</h3><pre><code>void resizeEvent (QResizeEvent *event)</code></pre><h2>Member Function Documentation</h2> <h3>QDateTimeEdit * kdk::KLunarDateEdit::getDateEdit ()</h3>
<p>获取控件中的DateEdit控件</p>
<p><b>Returns</b></p>  <h3>void kdk::KLunarDateEdit::setShowLunar (bool showLunar)</h3>
<p>是否显示农历</p>
<p><b>Parameters</b></p>
<p><i>showLunar：true显示，false不显示</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
