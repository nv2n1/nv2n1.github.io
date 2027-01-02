---
title: "netgroup(1)"
name: "netgroup"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netgroup/"
description: "netgroup – List netgroup members"
---

<p>netgroup – List netgroup members</p> <h2>SYNTAX</h2>
<p>netgroup [-dhu] &lt;<i>netgroup</i>&gt;</p> <h2>DESCRIPTION</h2>
<p>netgroup lists the requested member types in the given netgroup.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>List domain names.</dd> 
<dt><b>-h</b></dt> 
<dd>List host names (default)</dd> 
<dt><b>-u</b></dt> 
<dd>List user names</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To list all the hosts in the allhosts netgroup:</p>
<p>netgroup -h allhosts</p> <h2>CONFORMING TO</h2>
<p>A netgroup program first appeared in NetBSD 1.4.</p> <h2>AUTHORS</h2>
<p>Petter Reinholdtsen &lt;pere@hungry.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-getent/">getent</a>(1) innetgr(1) <a href="/docs/linux/man/3-setnetgrent/">setnetgrent</a>(3) <a href="/docs/linux/man/3-getnetgrent/">getnetgrent</a>(3) <a href="/docs/linux/man/3-endnetgrent/">endnetgrent</a>(3) <a href="/docs/linux/man/5-netgroup/">netgroup</a>(5)</p>
