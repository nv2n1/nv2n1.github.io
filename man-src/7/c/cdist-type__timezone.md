---
title: "cdist-type__timezone(7)"
name: "cdist-type__timezone"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__timezone/"
description: "cdist-type__timezone – Allows one to configure the desired localtime timezone."
---

<p>cdist-type__timezone – Allows one to configure the desired localtime timezone.</p> <h2>DESCRIPTION</h2>
<p>This type creates a symlink (/etc/localtime) to the selected timezone (which should be available in /usr/share/zoneinfo).</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>tz</b></dt> 
<dd>The name of timezone to set.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># Set up Europe/Andorra as our timezone.
__timezone --tz Europe/Andorra
# Set up US/Central as our timezone.
__timezone --tz US/Central
</pre>
<h2>AUTHORS</h2>
<pre>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;
Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;
Ramon Salvadó &lt;&lt;rsalvado--@--gnuine--dot--com&gt;&gt;
Dennis Camera &lt;&lt;dennis.camera--@--ssrq-sds-fds.ch&gt;&gt;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2012-2020 the AUTHORS. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
