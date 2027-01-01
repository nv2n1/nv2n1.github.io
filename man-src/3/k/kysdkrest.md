---
title: "KySdkRest(3)"
name: "kysdkrest"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdkrest/"
description: "KySdkRest – 生成屏幕分辨率信息dbus信号类 主要用来生成系统当前显示屏幕,分辨率,系统支持分辨率dbus信号"
---

<p>KySdkRest – 生成屏幕分辨率信息dbus信号类 主要用来生成系统当前显示屏幕,分辨率,系统支持分辨率dbus信号</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kysdkrest.h&gt;</code></pre><p>Inherits QObject.</p><h3>Public Slots</h3><p>QStringList getSysLegalResolution () const 获取系统当前显示屏幕,分辨率,系统支持分辨率</p><h3>Public Member Functions</h3><pre><code>KySdkRest (QObject *parent=nullptr)</code></pre><h2>Detailed Description</h2>
<p>生成屏幕分辨率信息dbus信号类 主要用来生成系统当前显示屏幕,分辨率,系统支持分辨率dbus信号</p> <h2>Public Slots</h2> <h3>QStringList KySdkRest::getSysLegalResolution () const [slot]</h3>
<p>获取系统当前显示屏幕,分辨率,系统支持分辨率</p>
<p><b>Returns</b></p>
<p>QStringList 当前显示屏幕,分辨率,系统支持分辨率信息列表</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdkrest.h from the source code.</p>
