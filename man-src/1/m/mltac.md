---
title: "mltac(1)"
name: "mltac"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mltac/"
description: "mltac – tac frontend for multilog files"
---

<p>mltac – tac frontend for multilog files</p> <h2>SYNOPSIS</h2>
<pre><code>mltac [OPTION]... SERVICE [CAT-OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>tac frontend for multilog files</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit</dd>
</dl>
<p>This utility is a frontend for tac to easily tac logfiles from services running under daemontools. Simply specify the service name (which is the name of the service directory without leading path). You can specify any tac options after the service name. See the man page for tac for more infos.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Klaus Reimer &lt;k@ailis.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2011 by Klaus Reimer <br/> This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
