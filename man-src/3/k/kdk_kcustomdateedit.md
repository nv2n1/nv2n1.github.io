---
title: "kdk_KCustomDateEdit(3)"
name: "kdk_kcustomdateedit"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kcustomdateedit/"
description: "kdk::KCustomDateEdit"
---

<p>kdk::KCustomDateEdit</p> <h2>SYNOPSIS</h2>
<p>Inherits QDateTimeEdit.</p><h3>Signals</h3><pre><code>void changeDate ()</code></pre><h3>Public Member Functions</h3><p>KCustomDateEdit (QWidget *parent=nullptr) void showCalendar () 触发日历控件显示 void setShowLunar (bool showLunar) 是否显示农历 void updateStyle (bool isDark) 适应系统风格</p><h3>Protected Member Functions</h3><p>void mousePressEvent (QMouseEvent *event) override void paintEvent (QPaintEvent *e) override bool eventFilter (QObject *obj, QEvent *event) override</p><h2>Member Function Documentation</h2> <h3>void kdk::KCustomDateEdit::setShowLunar (bool showLunar)</h3>
<p>是否显示农历</p>
<p><b>Parameters</b></p>
<p><i>showLunar</i></p> <h3>void kdk::KCustomDateEdit::updateStyle (bool isDark)</h3>
<p>适应系统风格</p>
<p><b>Parameters</b></p>
<p><i>isDark：是否深色模式</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
