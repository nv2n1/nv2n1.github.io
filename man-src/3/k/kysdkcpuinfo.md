---
title: "KySdkCpuInfo(3)"
name: "kysdkcpuinfo"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdkcpuinfo/"
description: "KySdkCpuInfo – 生成cpu信息dbus信号类 主要用来生成cpu的架构、制造厂商、型号、额定主频、核心数量、虚拟化支持和线程数信息dbus信号"
---

<p>KySdkCpuInfo – 生成cpu信息dbus信号类 主要用来生成cpu的架构、制造厂商、型号、额定主频、核心数量、虚拟化支持和线程数信息dbus信号</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kysdkdbus.h&gt;</code></pre><p>Inherits QObject.</p><h3>Public Slots</h3><p>QString getCpuArch () const 获取cpu架构 QString getCpuVendor () const 获取cpu制造厂商 QString getCpuModel () const 获取cpu型号 QString getCpuFreqMHz () const 获取cpu额定主频 unsigned int getCpuCorenums () const 获取cpu核心数量 QString getCpuVirt () const 获取cpu对虚拟化的支持 unsigned int getCpuProcess () const 获取cpu线程数</p><h2>Detailed Description</h2>
<p>生成cpu信息dbus信号类 主要用来生成cpu的架构、制造厂商、型号、额定主频、核心数量、虚拟化支持和线程数信息dbus信号</p> <h2>Public Slots</h2> <h3>QString KySdkCpuInfo::getCpuArch () const [slot]</h3>
<p>获取cpu架构</p>
<p><b>Returns</b></p>
<p>QString 架构信息，如'x86_64'</p> <h3>unsigned int KySdkCpuInfo::getCpuCorenums () const [slot]</h3>
<p>获取cpu核心数量</p>
<p><b>Returns</b></p>
<p>unsigned int 所有可用的CPU核心数量</p> <h3>QString KySdkCpuInfo::getCpuFreqMHz () const [slot]</h3>
<p>获取cpu额定主频</p>
<p><b>Returns</b></p>
<p>QString 额定主频赫兹数，如“1794.742”</p> <h3>QString KySdkCpuInfo::getCpuModel () const [slot]</h3>
<p>获取cpu型号</p>
<p><b>Returns</b></p>
<p>QString CPU型号名称，如“Intel(R) Core(TM) i7-4790K CPU @ 4.00GHz”</p> <h3>unsigned int KySdkCpuInfo::getCpuProcess () const [slot]</h3>
<p>获取cpu线程数</p>
<p><b>Returns</b></p>
<p>unsigned int cpu支持的线程数</p> <h3>QString KySdkCpuInfo::getCpuVendor () const [slot]</h3>
<p>获取cpu制造厂商</p>
<p><b>Returns</b></p>
<p>QString 制造厂商，如“GenuineIntel”</p> <h3>QString KySdkCpuInfo::getCpuVirt () const [slot]</h3>
<p>获取cpu对虚拟化的支持</p>
<p><b>Returns</b></p>
<p>QString 若CPU支持虚拟化，则返回虚拟化技术，如“vmx”；若不支持，返回NULL</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdkdbus.h from the source code.</p>
