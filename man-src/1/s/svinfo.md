---
title: "svinfo(1)"
name: "svinfo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svinfo/"
description: "svinfo – Get infos about a supervised process"
---

<p>svinfo – Get infos about a supervised process</p> <h2>SYNOPSIS</h2>
<pre><code>svinfo [OPTION]... SERVICE</code></pre><h2>DESCRIPTION</h2>
<p>Get infos about a supervised process</p>
<dl> 
<dt><b>-l</b>, <b>--log</b></dt> 
<dd>Get infos about the attached log process instead of the process itself</dd> 
<dt><b>-w</b>, <b>--when</b></dt> 
<dd>Output the time when the service was started</dd> 
<dt><b>-p</b>, <b>--pid</b></dt> 
<dd>Output the process id of the service (0 if not running)</dd> 
<dt><b>-s</b>, <b>--state</b></dt> 
<dd>Return the process state</dd>
<dd>0=down and stopped, 1=up and stopped, 2=down and started, 3=up and started</dd></dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit</dd>
</dl>
<p>With this utility you can gather some information about a supervised process. If no parameters are specified this utility prints the status output from svstat.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Klaus Reimer &lt;k@ailis.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2011 by Klaus Reimer <br/> This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
