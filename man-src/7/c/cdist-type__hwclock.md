---
title: "cdist-type__hwclock(7)"
name: "cdist-type__hwclock"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__hwclock/"
description: "cdist-type__hwclock – Manage the hardware real time clock."
---

<p>cdist-type__hwclock – Manage the hardware real time clock.</p> <h2>DESCRIPTION</h2>
<p>This type can be used to control how the hardware clock is used by the operating system.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>mode</b></dt> 
<dd>What mode the hardware clock is in. <p>Acceptable values:</p> </dd>
</dl> <dl> 
<dt><b>localtime</b></dt> 
<dd>The hardware clock is set to local time (common for systems also running Windows.)</dd> 
<dt><b>UTC</b></dt> 
<dd>The hardware clock is set to UTC (common on UNIX systems.)</dd>
</dl>
<h2>OPTIONAL PARAMETERS</h2>
<p>None.</p> <h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># Make the operating system treat the time read from the hwclock as UTC.
__hwclock --mode UTC
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-hwclock/">hwclock</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Dennis Camera &lt;&lt;dennis.camera@ssrq-sds-fds.ch&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 Dennis Camera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
