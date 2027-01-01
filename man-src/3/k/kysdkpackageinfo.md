---
title: "KySdkPackageInfo(3)"
name: "kysdkpackageinfo"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdkpackageinfo/"
description: "KySdkPackageInfo – 获取包列表信息类 主要用来获取系统中所有包列表、获取系统中指定包的版本号、检测指定包名的软件包是否正确安装"
---

<p>KySdkPackageInfo – 获取包列表信息类 主要用来获取系统中所有包列表、获取系统中指定包的版本号、检测指定包名的软件包是否正确安装</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kysdkdbus.h&gt;</code></pre><p>Inherits QObject.</p><h3>Public Slots</h3><p>QStringList getPackageList () const 获取系统中所有包列表 QString getPackageVersion (const QString packageName) const 获取系统中指定包的版本号 int getPackageInstalled (const QString packageName, const QString version) const 检测指定包名的软件包是否正确安装</p><h2>Detailed Description</h2>
<p>获取包列表信息类 主要用来获取系统中所有包列表、获取系统中指定包的版本号、检测指定包名的软件包是否正确安装</p> <h2>Public Slots</h2> <h3>int KySdkPackageInfo::getPackageInstalled (const QString packageName, const QString version) const [slot]</h3>
<p>检测指定包名的软件包是否正确安装</p>
<p><b>Parameters</b></p>
<p><i>packageName</i> 包名
<br/>
<i>version</i> 版本号，大部分情况下为NULL，预留为snap做准备</p>
<p><b>Returns</b></p>
<p>int 成功返回0，失败返回错误码</p> <h3>QStringList KySdkPackageInfo::getPackageList () const [slot]</h3>
<p>获取系统中所有包列表</p>
<p><b>Returns</b></p>
<p>QStringList 系统中所有包列表</p> <h3>QString KySdkPackageInfo::getPackageVersion (const QString packageName) const [slot]</h3>
<p>获取系统中指定包的版本号</p>
<p><b>Parameters</b></p>
<p><i>packageName</i> 软件包名</p>
<p><b>Returns</b></p>
<p>QString 版本号</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdkdbus.h from the source code.</p>
