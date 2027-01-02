---
title: "mltail(1)"
name: "mltail"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mltail/"
description: "mltail – tail frontend for multilog files"
---

<p>mltail – tail frontend for multilog files</p> <h2>SYNOPSIS</h2>
<pre><code>mltail [OPTION]... SERVICE [TAIL-OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>tail frontend for multilog files</p>
<dl> 
<dt><b>-f</b>, <b>--follow</b></dt> 
<dd>Output appended data as the file grows</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit</dd>
</dl>
<p>This utility is a frontend for tail to easily tail logfiles from services running under daemontools. Simply specify the service name (which is the name of the service directory without leading path). You can specify any tail options after the service name. See the man page for tail for more infos.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Klaus Reimer &lt;k@ailis.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2011 by Klaus Reimer <br/> This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
