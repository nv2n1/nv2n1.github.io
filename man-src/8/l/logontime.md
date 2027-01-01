---
title: "logontime(8)"
name: "logontime"
section: "8"
letter: "l"
url: "/docs/linux/man/8-logontime/"
description: "logontime – show cumulative logon time from wtmp"
---

<p>logontime – show cumulative logon time from wtmp</p> <h2>Syntax</h2>
<p><b>logontime</b> [<b>-t</b>]</p> <h2>Description</h2>
<p>Examines the output of `last -ax` (depends on /var/log/wtmp) and calculates the cumulative logon time for each user.</p> <h2>Options</h2>
<dl> 
<dt><b>-t</b></dt> 
<dd>Sort by logon time rather than alphabetically.</dd>
</dl> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
