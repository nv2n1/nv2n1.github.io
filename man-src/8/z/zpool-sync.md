---
title: "zpool-sync(8)"
name: "zpool-sync"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-sync/"
description: "zpool-sync – flush data to primary storage of ZFS storage pools"
---

<p><code>zpool-sync</code> – flush data to primary storage of ZFS storage pools</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>sync</code> [<var>pool</var>]…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This command forces all in-core dirty data to be written to the primary pool storage and not the ZIL. It will also update administrative information including quota reporting. Without arguments, <code>zpool</code> <code>sync</code> will sync all pools on the system. Otherwise, it will sync only the specified pools.</p> <h2>SEE ALSO</h2>
<p>zpoolconcepts(7), zpool-export(8), zpool-iostat(8)</p>
