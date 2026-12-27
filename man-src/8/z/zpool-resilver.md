---
title: "zpool-resilver(8)"
name: "zpool-resilver"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-resilver/"
description: "zpool-resilver – resilver devices in ZFS storage pools"
---

<p><code>zpool-resilver</code> – resilver devices in ZFS storage pools</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>resilver</code> <var>pool</var>…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Starts a resilver of the specified pools. If an existing resilver is already running it will be restarted from the beginning. Any drives that were scheduled for a deferred resilver will be added to the new one. This requires the <b>resilver_defer</b> pool feature.</p> <h2>SEE ALSO</h2>
<p>zpool-iostat(8), zpool-online(8), zpool-reopen(8), zpool-replace(8), zpool-scrub(8), zpool-status(8)</p>
