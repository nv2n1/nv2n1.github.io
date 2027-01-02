---
title: "kdk_KLoopPlayPage(3)"
name: "kdk_kloopplaypage"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kloopplaypage/"
description: "kdk::KLoopPlayPage"
---

<p>kdk::KLoopPlayPage</p> <h2>SYNOPSIS</h2>
<p>Inherits QWidget.</p><h3>Signals</h3><pre><code>void leftClick ()
void centerClick ()
void rightClick ()</code></pre><h3>Public Member Functions</h3><p>KLoopPlayPage (QWidget *parent=nullptr) void addWidget (QWidget *widget) 添加widget void removeWidget (QWidget *widget) 删除widget void setCurrentWidget (int i) 设置当前中心界面 int currentWidget () 获取当前中心界面index void setWidgetSpacing (int spacing) 设置窗体间距 void setLoopTime (int time) 设置轮播时长</p><h3>Protected Member Functions</h3><p>void resizeEvent (QResizeEvent *event) void paintEvent (QPaintEvent *event) void showEvent (QShowEvent *event) override</p><h2>Member Function Documentation</h2> <h3>void kdk::KLoopPlayPage::addWidget (QWidget * widget)</h3>
<p>添加widget</p>
<p><b>Parameters</b></p>
<p><i>widget</i></p> <h3>int kdk::KLoopPlayPage::currentWidget ()</h3>
<p>获取当前中心界面index</p>
<p><b>Returns</b></p>  <h3>void kdk::KLoopPlayPage::removeWidget (QWidget * widget)</h3>
<p>删除widget</p>
<p><b>Parameters</b></p>
<p><i>widget</i></p> <h3>void kdk::KLoopPlayPage::setCurrentWidget (int i)</h3>
<p>设置当前中心界面</p>
<p><b>Parameters</b></p>
<p><i>i</i></p> <h3>void kdk::KLoopPlayPage::setLoopTime (int time)</h3>
<p>设置轮播时长</p>
<p><b>Parameters</b></p>
<p><i>time</i></p> <h3>void kdk::KLoopPlayPage::setWidgetSpacing (int spacing)</h3>
<p>设置窗体间距</p>
<p><b>Parameters</b></p>
<p><i>spacing</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
