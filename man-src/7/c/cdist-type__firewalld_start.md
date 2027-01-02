---
title: "cdist-type__firewalld_start(7)"
name: "cdist-type__firewalld_start"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__firewalld_start/"
description: "cdist-type__firewalld_start – start and enable firewalld"
---

<p>cdist-type__firewalld_start – start and enable firewalld</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to start and enable firewalld.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>startstate</b></dt> 
<dd>'present' or 'absent', start/stop firewalld. Default is 'present'.</dd> 
<dt><b>bootstate</b></dt> 
<dd>'present' or 'absent', enable/disable firewalld on boot. Default is 'present'.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># start and enable firewalld
__firewalld_start
# only enable firewalld to start on boot
__firewalld_start --startstate present --bootstate absent
</pre>
<h2>SEE ALSO</h2>
<p><b>firewalld</b>(8)</p> <h2>AUTHORS</h2>
<p>Darko Poljak &lt;&lt;darko.poljak--@--ungleich.ch&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2016 Darko Poljak. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
