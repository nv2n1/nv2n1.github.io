---
title: "kysdk_Packageinfo(3)"
name: "kysdk_packageinfo"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdk_packageinfo/"
description: "kysdk.Packageinfo – 获取包列表信息 主要用来获取系统中所有包列表、获取系统中指定包的版本号、检测指定包名的软件包是否正确安装"
---

<p>kysdk.Packageinfo – 获取包列表信息 主要用来获取系统中所有包列表、获取系统中指定包的版本号、检测指定包名的软件包是否正确安装</p>
 <h2>SYNOPSIS</h2>
<p>Inherits kysdk.Base.</p><h3>Public Member Functions</h3><p>def __init__ (self) def getPackageList (self) 获取系统中所有包列表 def getPackageVersion (self, package_name) 获取系统中指定包的版本号 def getPackageInstalled (self, package_name, version=None) 检测指定包名的软件包是否正确安装</p><h3>Additional Inherited Members</h3><h2>Detailed Description</h2>
<p>获取包列表信息 主要用来获取系统中所有包列表、获取系统中指定包的版本号、检测指定包名的软件包是否正确安装</p>

 <h2>Member Function Documentation</h2> <h3>def kysdk.Packageinfo.getPackageInstalled ( self, package_name, version = None)</h3>
<p>检测指定包名的软件包是否正确安装</p>
<p><b>Parameters</b></p>
<p><i>package_name</i> 包名
<br/>
<i>version</i> 版本号，大部分情况下为NULL，预留为snap做准备</p>
<p><b>Returns</b></p>
<p>成功返回0，失败返回错误码</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Packageinfo.getPackageList ( self)</h3>
<p>获取系统中所有包列表</p>
<p><b>Returns</b></p>
<p>系统中所有包列表</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Packageinfo.getPackageVersion ( self, package_name)</h3>
<p>获取系统中指定包的版本号</p>
<p><b>Parameters</b></p>
<p><i>package_name</i> 软件包名</p>
<p><b>Returns</b></p>
<p>版本号</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdk.py from the source code.</p>
