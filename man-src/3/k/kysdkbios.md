---
title: "KySdkBios(3)"
name: "kysdkbios"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdkbios/"
description: "KySdkBios – 生成bios信息dbus信号类 主要用来生成bios的厂商和版本信息dbus信号类"
---

<p>KySdkBios – 生成bios信息dbus信号类 主要用来生成bios的厂商和版本信息dbus信号类</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kysdkdbus.h&gt;</code></pre><p>Inherits QObject.</p><h3>Public Slots</h3><p>QString getBiosVendor () const 获取bios厂商 QString getBiosVersion () const 获取bios版本</p><h2>Detailed Description</h2>
<p>生成bios信息dbus信号类 主要用来生成bios的厂商和版本信息dbus信号类</p> <h2>Public Slots</h2> <h3>QString KySdkBios::getBiosVendor () const [slot]</h3>
<p>获取bios厂商</p>
<p><b>Returns</b></p>
<p>QString 厂商名</p> <h3>QString KySdkBios::getBiosVersion () const [slot]</h3>
<p>获取bios版本</p>
<p><b>Returns</b></p>
<p>QString 版本号</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdkdbus.h from the source code.</p>
