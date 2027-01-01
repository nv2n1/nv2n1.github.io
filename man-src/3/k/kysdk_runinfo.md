---
title: "kysdk_Runinfo(3)"
name: "kysdk_runinfo"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdk_runinfo/"
description: "kysdk.Runinfo – 获取瞬时信息 主要用来获取瞬时网速，cpu温度、磁盘温度、磁盘转速"
---

<p>kysdk.Runinfo – 获取瞬时信息 主要用来获取瞬时网速，cpu温度、磁盘温度、磁盘转速</p>
 <h2>SYNOPSIS</h2>
<p>Inherits kysdk.Base.</p><h3>Public Member Functions</h3><p>def __init__ (self) def getNetSpeed (self, netcard) 获取瞬时网速信息 def getDiskRate (self, disk_path) 获取磁盘转速 def getCpuTemperature (self) 获取CPU温度 def getDiskTemperature (self, disk_path) 获取磁盘温度</p><h3>Additional Inherited Members</h3><h2>Detailed Description</h2>
<p>获取瞬时信息 主要用来获取瞬时网速，cpu温度、磁盘温度、磁盘转速</p>

 <h2>Member Function Documentation</h2> <h3>def kysdk.Runinfo.getCpuTemperature ( self)</h3>
<p>获取CPU温度</p>
<p><b>Returns</b></p>
<p>CPU温度</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Runinfo.getDiskRate ( self, disk_path)</h3>
<p>获取磁盘转速</p>
<p><b>Parameters</b></p>
<p><i>disk_path</i> 磁盘名称，应当是例如/dev/sda这种绝对路径</p>
<p><b>Returns</b></p>
<p>磁盘转速</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Runinfo.getDiskTemperature ( self, disk_path)</h3>
<p>获取磁盘温度</p>
<p><b>Parameters</b></p>
<p><i>disk_path</i> 磁盘名称，应当是例如/dev/sda这种绝对路径</p>
<p><b>Returns</b></p>
<p>磁盘温度</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Runinfo.getNetSpeed ( self, netcard)</h3>
<p>获取瞬时网速信息</p>
<p><b>Parameters</b></p>
<p><i>netcard</i> 网卡名称，如eno1</p>
<p><b>Returns</b></p>
<p>瞬时网速</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdk.py from the source code.</p>
