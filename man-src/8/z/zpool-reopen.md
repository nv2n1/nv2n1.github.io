---
title: "zpool-reopen(8)"
name: "zpool-reopen"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-reopen/"
description: "zpool-reopen – reopen vdevs associated with ZFS storage pools"
---

<p><code>zpool-reopen</code> – reopen vdevs associated with ZFS storage pools</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>reopen</code> [<code>-n</code>] [<var>pool</var>]…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Reopen all vdevs associated with the specified pools, or all pools if none specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-n</code></dt> 
<dd>Do not restart an in-progress scrub operation. This is not recommended and can result in partially resilvered devices unless a second scrub is performed.</dd>
</dl>
