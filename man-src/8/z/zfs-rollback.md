---
title: "zfs-rollback(8)"
name: "zfs-rollback"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-rollback/"
description: "zfs-rollback – roll ZFS dataset back to snapshot"
---

<p><code>zfs-rollback</code> – roll ZFS dataset back to snapshot</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>rollback</code> [<code>-Rfr</code>] <var>snapshot</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>When a dataset is rolled back, all data that has changed since the snapshot is discarded, and the dataset reverts to the state at the time of the snapshot. By default, the command refuses to roll back to a snapshot other than the most recent one. In order to do so, all intermediate snapshots and bookmarks must be destroyed by specifying the <code>-r</code> option.</p>
<p>The <code>-rR</code> options do not recursively destroy the child snapshots of a recursive snapshot. Only direct snapshots of the specified filesystem are destroyed by either of these options. To completely roll back a recursive snapshot, you must roll back the individual child snapshots.</p>
<dl> 
<dt><code>-R</code></dt> 
<dd>Destroy any more recent snapshots and bookmarks, as well as any clones of those snapshots.</dd> 
<dt><code>-f</code></dt> 
<dd>Used with the <code>-R</code> option to force an unmount of any clone file systems that are to be destroyed.</dd> 
<dt><code>-r</code></dt> 
<dd>Destroy any snapshots and bookmarks more recent than the one specified.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Rolling Back a ZFS File System</h3>
<p>The following command reverts the contents of <var>pool/home/anne</var> to the snapshot named <var>yesterday</var>, deleting all intermediate snapshots:</p>
<p><code># <code>zfs</code> <code>rollback</code> <code>-r</code> <var>pool/home/anne</var>@<var>yesterday</var></code></p> <h2>SEE ALSO</h2>
<p>zfs-snapshot(8)</p>
