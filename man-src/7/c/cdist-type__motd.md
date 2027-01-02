---
title: "cdist-type__motd(7)"
name: "cdist-type__motd"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__motd/"
description: "cdist-type__motd – Manage message of the day"
---

<p>cdist-type__motd – Manage message of the day</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to easily setup /etc/motd.</p>
<p><b>Note:</b></p> <p>In some OS, motd is a bit special, check <i><a href="/docs/linux/man/5-motd/">motd</a>(5)</i>. Currently Debian, Devuan, Ubuntu and FreeBSD are taken into account. If your OS of choice does something besides /etc/motd, check the source and contribute support for it. Otherwise it will likely just work.</p><h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>source</b></dt> 
<dd>If supplied, copy this file from the host running cdist to the target. If source is '-' (dash), take what was written to stdin as the file content. If not supplied, a default message will be placed onto the target.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Use cdist defaults
__motd
# Supply source file from a different type
__motd --source &quot;$__type/files/my-motd&quot;
# Supply source from stdin
__motd --source &quot;-&quot; &lt;&lt;EOF
Take this kiss upon the brow!
And, in parting from you now,
Thus much let me avow-
You are not wrong, who deem
That my days have been a dream
EOF
</pre>
<h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
