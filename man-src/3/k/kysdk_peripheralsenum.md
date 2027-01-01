---
title: "kysdk_Peripheralsenum(3)"
name: "kysdk_peripheralsenum"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdk_peripheralsenum/"
description: "kysdk.Peripheralsenum – 获取usb设备信息dbus信号类 主要用来获取usb设备的名称、类型、pid、vid、序列号、路径信息"
---

<p>kysdk.Peripheralsenum – 获取usb设备信息dbus信号类 主要用来获取usb设备的名称、类型、pid、vid、序列号、路径信息</p>
 <h2>SYNOPSIS</h2>
<p>Inherits kysdk.Base.</p><h3>Public Member Functions</h3><p>def __init__ (self) def getAllUsbInfo (self) 获取外接usb设备信息</p><h3>Additional Inherited Members</h3><h2>Detailed Description</h2>
<p>获取usb设备信息dbus信号类 主要用来获取usb设备的名称、类型、pid、vid、序列号、路径信息</p>

 <h2>Member Function Documentation</h2> <h3>def kysdk.Peripheralsenum.getAllUsbInfo ( self)</h3>
<p>获取外接usb设备信息</p>
<p><b>Returns</b></p>
<p>QStringList usb设备名称、类型、pid、vid、序列号、路径信息列表</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdk.py from the source code.</p>
