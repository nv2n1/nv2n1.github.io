---
title: "kylin-sysinfo(1)"
name: "kylin-sysinfo"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kylin-sysinfo/"
description: "kylin-sysinfo – System version information display tool"
---

<p>kylin-sysinfo – System version information display tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>kylin-sysinfo &lt;option&gt; --&lt;target&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>kylin-sysinfo</b> is a command-line tool used to display system version related information. It can display various system version information including product line, major version number, minor version number, version alias, serial number, and customization information.</p>
 <h2>OPTIONS</h2> <h3>Command Options</h3>
<dl> 
<dt><b>version</b></dt> 
<dd>Specify to query system version information (currently the only supported option)  </dd>
</dl> <h3>Target Parameters</h3>
<dl> 
<dt><b>--production</b></dt> 
<dd>Display system product line information</dd> 
<dt><b>--major</b></dt> 
<dd>Display system major version number</dd> 
<dt><b>--minor</b></dt> 
<dd>Display system minor version number</dd> 
<dt><b>--alias</b></dt> 
<dd>Display system version alias</dd> 
<dt><b>--serial</b></dt> 
<dd>Display system serial name</dd> 
<dt><b>--customization</b></dt> 
<dd>Display system customization version information</dd> 
<dt><b>--all</b></dt> 
<dd>Display all system version information</dd> 
<dt><b>--help</b></dt> 
<dd>Display help information  </dd>
</dl> <h2>EXAMPLES</h2>
<pre># Display system major version number
kylin-sysinfo version --major
# Display all system version information
kylin-sysinfo version --all
# Display help information
kylin-sysinfo --help</pre>
 <h2>AUTHOR</h2>
<p>KylinSoft Co., Ltd.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2024-2025, KylinSoft Co., Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lsb_release/">lsb_release</a></b>(1)</p>
