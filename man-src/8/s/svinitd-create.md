---
title: "svinitd-create(8)"
name: "svinitd-create"
section: "8"
letter: "s"
url: "/docs/linux/man/8-svinitd-create/"
description: "svinitd-create – Create an init.d-script for a supervised process"
---

<p>svinitd-create – Create an init.d-script for a supervised process</p> <h2>SYNOPSIS</h2>
<pre><code>svinitd-create [OPTION]... SERVICE [SERVICE...]</code></pre><h2>DESCRIPTION</h2>
<p>Create an init.d-script for a supervised process</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit</dd>
</dl>
<p>This utility prints an init.d-wrapper script for a supervised process. You can specify more than one service name to control more supervised processes with one init.d script.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Klaus Reimer &lt;k@ailis.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2011 by Klaus Reimer <br/> This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
