---
title: "kdk_UkuiStyleHelper(3)"
name: "kdk_ukuistylehelper"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_ukuistylehelper/"
description: "kdk::UkuiStyleHelper – 解决wayland环境下的双标题栏问题"
---

<p>kdk::UkuiStyleHelper – 解决wayland环境下的双标题栏问题</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ukuistylehelper.h&gt;</code></pre><p>Inherits QObject.</p><h3>Public Member Functions</h3><p>void removeHeader (QWidget *widget) 移除窗管标题栏</p><h3>Static Public Member Functions</h3><pre><code>static UkuiStyleHelper * self ()</code></pre><h3>Protected Member Functions</h3><p>bool eventFilter (QObject *obj, QEvent *ev) override</p><h2>Detailed Description</h2>
<p>解决wayland环境下的双标题栏问题</p>

<p><b>Since</b></p>
<p>1.2.0</p> <h2>Member Function Documentation</h2> <h3>void kdk::UkuiStyleHelper::removeHeader (QWidget * widget)</h3>
<p>移除窗管标题栏</p>
<p><b>Parameters</b></p>
<p><i>widget</i></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>
