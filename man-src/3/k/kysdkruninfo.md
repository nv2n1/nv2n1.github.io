---
title: "KySdkRunInfo(3)"
name: "kysdkruninfo"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdkruninfo/"
description: "KySdkRunInfo – 生成瞬时信息dbus信号类 主要用来生成瞬时网速，cpu温度、磁盘温度、磁盘转速dbus信号"
---

<p>KySdkRunInfo – 生成瞬时信息dbus信号类 主要用来生成瞬时网速，cpu温度、磁盘温度、磁盘转速dbus信号</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kysdkdbus.h&gt;</code></pre><p>Inherits QObject.</p><h3>Public Slots</h3><p>double getNetSpeed (const QString nc) const 获取瞬时网速信息 int getDiskRate (const QString diskpath) const 获取磁盘转速 double getCpuTemperature () const 获取CPU温度 double getDiskTemperature (const QString diskpath) const 获取磁盘温度</p><h2>Detailed Description</h2>
<p>生成瞬时信息dbus信号类 主要用来生成瞬时网速，cpu温度、磁盘温度、磁盘转速dbus信号</p> <h2>Public Slots</h2> <h3>double KySdkRunInfo::getCpuTemperature () const [slot]</h3>
<p>获取CPU温度</p>
<p><b>Returns</b></p>
<p>double CPU温度</p> <h3>int KySdkRunInfo::getDiskRate (const QString diskpath) const [slot]</h3>
<p>获取磁盘转速</p>
<p><b>Parameters</b></p>
<p><i>diskpath</i> 磁盘名称，应当是例如/dev/sda这种绝对路径</p>
<p><b>Returns</b></p>
<p>int 磁盘转速</p> <h3>double KySdkRunInfo::getDiskTemperature (const QString diskpath) const [slot]</h3>
<p>获取磁盘温度</p>
<p><b>Parameters</b></p>
<p><i>diskpath</i> 磁盘名称，应当是例如/dev/sda这种绝对路径</p>
<p><b>Returns</b></p>
<p>double 磁盘温度</p> <h3>double KySdkRunInfo::getNetSpeed (const QString nc) const [slot]</h3>
<p>获取瞬时网速信息</p>
<p><b>Parameters</b></p>
<p><i>nc</i> 网卡名称，如eno1</p>
<p><b>Returns</b></p>
<p>double 瞬时网速</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdkdbus.h from the source code.</p>
