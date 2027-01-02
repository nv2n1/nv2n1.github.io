---
title: "nossui(1)"
name: "nossui"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nossui/"
description: "nossui – dialog-based frontend to noss"
---

<p>nossui – dialog-based frontend to noss</p> <h2>USAGE</h2>
<pre>  nossui [options] ...
</pre> <h2>DESCRIPTION</h2>
<p><b>nossui</b> is a <b><a href="/docs/linux/man/1-dialog/">dialog</a></b>(1)-based frontend to the <b>noss</b>(1) feed reader and aggregator. Most of the regular functionality in <b>noss</b>(1) should be accessible from this script.</p>
<p>Just like with <b>noss</b>(1), <b>nossui</b> must be given a list of feeds to aggregate via a feeds file. Consult the <b>Feeds File</b> section in the <b>noss</b>(1) manual for documentation on the format of a feeds file.</p>
<p><b>nossui</b> can also have some of its behavior tweaked through a <b>noss</b>(1) configuration file. Consult the <b>CONFIGURATION</b> section in the <b>noss</b>(1) manual for more information on the format of a configuration file and the available configuration options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>file</i></dt> 
<dd>Specify path to the <b>noss</b>(1) configuration file to use.</dd> 
<dt><b>-D</b> <i>dir</i></dt> 
<dd>Specify path to directory to use as the <b>noss</b>(1) data directory.</dd> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>Specify path to the <b>noss</b>(1) feeds file to use.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage message and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version and copyright information, then exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Consult the <b>ENVIRONMENT</b> section in the <b>noss</b>(1) manual for a list of recognized environment variables.</p> <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dialog/">dialog</a></b>(1), <b>noss</b>(1)</p>
