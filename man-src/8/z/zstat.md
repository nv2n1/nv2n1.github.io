---
title: "zstat(8)"
name: "zstat"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zstat/"
description: "zstat – display Zephyr statistics"
---

<p>zstat – display Zephyr statistics</p> <h2>SYNOPSIS</h2>
<pre><code>zstat [ -h ] [ -s ] [ host ... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Zstat</i> is used to display statistics reported by a HostManager, <i>zhm(8),</i> or a Zephyr Server <i>zephyrd(8),</i> or both.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>is used to indicate that only HostManager statistics should be displayed.</dd> 
<dt><b>-s</b></dt> 
<dd>is used to indicate that only server statistics should be displayed.</dd> 
<dt>If no hosts are specified, the current host is assumed.</dt> 
<dd>When both HostManager and server statistics are displayed, statistics from the current server for each host are displayed.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zephyr(1), zhm(8), zephyrd(8) <br/> Project Athena Technical Plan Section E.4.1, `Zephyr Notification Service'</p> <h2>AUTHOR</h2>
<p>David C. Jedlinsky (MIT-Project Athena)</p> <h2>RESTRICTIONS</h2>
<p>Copyright (c) 1987,1988 by the Massachusetts Institute of Technology. All Rights Reserved. <br/> <i>zephyr(1)</i> specifies the terms and conditions for redistribution.</p>
