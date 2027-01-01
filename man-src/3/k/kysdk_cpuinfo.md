---
title: "kysdk_Cpuinfo(3)"
name: "kysdk_cpuinfo"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdk_cpuinfo/"
description: "kysdk.Cpuinfo – 获取cpu信息 主要用来获取cpu的架构、制造厂商、型号、额定主频、核心数量、虚拟化支持和线程数信息"
---

<p>kysdk.Cpuinfo – 获取cpu信息 主要用来获取cpu的架构、制造厂商、型号、额定主频、核心数量、虚拟化支持和线程数信息</p>
 <h2>SYNOPSIS</h2>
<p>Inherits kysdk.Base.</p><h3>Public Member Functions</h3><p>def __init__ (self) def getCpuArch (self) 获取cpu架构 def getCpuVendor (self) 获取cpu制造厂商 def getCpuModel (self) 获取cpu型号 def getCpuFreqMHz (self) 获取cpu额定主频 def getCpuCorenums (self) 获取cpu核心数量 def getCpuVirt (self) 获取cpu对虚拟化的支持 def getCpuProcess (self) 获取cpu线程数</p><h3>Additional Inherited Members</h3><h2>Detailed Description</h2>
<p>获取cpu信息 主要用来获取cpu的架构、制造厂商、型号、额定主频、核心数量、虚拟化支持和线程数信息</p>

 <h2>Member Function Documentation</h2> <h3>def kysdk.Cpuinfo.getCpuArch ( self)</h3>
<p>获取cpu架构</p>
<p><b>Returns</b></p>
<p>架构信息，如'x86_64'</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Cpuinfo.getCpuCorenums ( self)</h3>
<p>获取cpu核心数量</p>
<p><b>Returns</b></p>
<p>所有可用的CPU核心数量</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Cpuinfo.getCpuFreqMHz ( self)</h3>
<p>获取cpu额定主频</p>
<p><b>Returns</b></p>
<p>额定主频赫兹数，如“1794.742”</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Cpuinfo.getCpuModel ( self)</h3>
<p>获取cpu型号</p>
<p><b>Returns</b></p>
<p>CPU型号名称，如“Intel(R) Core(TM) i7-4790K CPU @ 4.00GHz”</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Cpuinfo.getCpuProcess ( self)</h3>
<p>获取cpu线程数</p>
<p><b>Returns</b></p>
<p>cpu支持的线程数</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Cpuinfo.getCpuVendor ( self)</h3>
<p>获取cpu制造厂商</p>
<p><b>Returns</b></p>
<p>制造厂商，如“GenuineIntel”</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Cpuinfo.getCpuVirt ( self)</h3>
<p>获取cpu对虚拟化的支持</p>
<p><b>Returns</b></p>
<p>若CPU支持虚拟化，则返回虚拟化技术，如“vmx”；若不支持，返回NULL</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdk.py from the source code.</p>
