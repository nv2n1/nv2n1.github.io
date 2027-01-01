---
title: "KySdkMainBoard(3)"
name: "kysdkmainboard"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdkmainboard/"
description: "KySdkMainBoard – 生成主板信息dbus信号类 主要用来生成主板型号、生产日期、序列号、厂商信息dbus信号类"
---

<p>KySdkMainBoard – 生成主板信息dbus信号类 主要用来生成主板型号、生产日期、序列号、厂商信息dbus信号类</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kysdkdbus.h&gt;</code></pre><p>Inherits QObject.</p><h3>Public Slots</h3><p>QString getMainboardName () const 获取主板型号 QString getMainboardDate () const 获取主板生产日期 QString getMainboardSerial () const 获取主板序列号 QString getMainboardVendor () const 获取主板厂商</p><h2>Detailed Description</h2>
<p>生成主板信息dbus信号类 主要用来生成主板型号、生产日期、序列号、厂商信息dbus信号类</p> <h2>Public Slots</h2> <h3>QString KySdkMainBoard::getMainboardDate () const [slot]</h3>
<p>获取主板生产日期</p>
<p><b>Returns</b></p>
<p>QString 主板生产日期</p> <h3>QString KySdkMainBoard::getMainboardName () const [slot]</h3>
<p>获取主板型号</p>
<p><b>Returns</b></p>
<p>QString 主板型号</p> <h3>QString KySdkMainBoard::getMainboardSerial () const [slot]</h3>
<p>获取主板序列号</p>
<p><b>Returns</b></p>
<p>QString 主板序列号</p> <h3>QString KySdkMainBoard::getMainboardVendor () const [slot]</h3>
<p>获取主板厂商</p>
<p><b>Returns</b></p>
<p>QString 主板厂商名</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdkdbus.h from the source code.</p>
