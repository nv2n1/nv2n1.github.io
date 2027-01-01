---
title: "KySdkPeripheralsEnum(3)"
name: "kysdkperipheralsenum"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdkperipheralsenum/"
description: "KySdkPeripheralsEnum – 生成usb设备信息dbus信号类 主要用来生成usb设备的名称、类型、pid、vid、序列号、路径信息dbus信号"
---

<p>KySdkPeripheralsEnum – 生成usb设备信息dbus信号类 主要用来生成usb设备的名称、类型、pid、vid、序列号、路径信息dbus信号</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kysdkdbus.h&gt;</code></pre><p>Inherits QObject.</p><h3>Public Slots</h3><p>QStringList getAllUsbInfo () const 获取外接usb设备信息</p><h2>Detailed Description</h2>
<p>生成usb设备信息dbus信号类 主要用来生成usb设备的名称、类型、pid、vid、序列号、路径信息dbus信号</p> <h2>Public Slots</h2> <h3>QStringList KySdkPeripheralsEnum::getAllUsbInfo () const [slot]</h3>
<p>获取外接usb设备信息</p>
<p><b>Returns</b></p>
<p>QStringList usb设备名称、类型、pid、vid、序列号、路径信息列表</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdkdbus.h from the source code.</p>
