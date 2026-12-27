---
title: "zpool-history(8)"
name: "zpool-history"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-history/"
description: "zpool-history – inspect command history of ZFS storage pools"
---

<p><code>zpool-history</code> – inspect command history of ZFS storage pools</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>history</code> [<code>-il</code>] [<var>pool</var>]…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Displays the command history of the specified pool(s) or all pools if no pool is specified.</p>
<dl> 
<dt><code>-i</code></dt> 
<dd>Displays internally logged ZFS events in addition to user initiated events.</dd> 
<dt><code>-l</code></dt> 
<dd>Displays log records in long format, which in addition to standard format includes, the user name, the hostname, and the zone in which the operation was performed.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zpool-checkpoint(8), zpool-events(8), zpool-status(8), zpool-wait(8)</p>
