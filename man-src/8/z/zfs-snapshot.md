---
title: "zfs-snapshot(8)"
name: "zfs-snapshot"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-snapshot/"
description: "zfs-snapshot – create snapshots of ZFS datasets"
---

<p><code>zfs-snapshot</code> – create snapshots of ZFS datasets</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>snapshot</code> [<code>-r</code>] [<code>-o</code> <var>property</var>=<var>value</var>]… <var>dataset</var>@<var>snapname</var>…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Creates a snapshot of a dataset or multiple snapshots of different datasets.</p>
<p>Snapshots are created atomically. That is, a snapshot is a consistent image of a dataset at a specific point in time; it includes all modifications to the dataset made by system calls that have successfully completed before that point in time. Recursive snapshots created through the <code>-r</code> option are all created at the same time.</p>
<p><code>zfs</code> <code>snap</code> can be used as an alias for <code>zfs</code> <code>snapshot</code>.</p>
<p>See the Snapshots section of zfsconcepts(7) for details.</p>
<dl> 
<dt><code>-o</code> <var>property</var>=<var>value</var></dt> 
<dd>Set the specified property; see <code>zfs</code> <code>create</code> for details.</dd> 
<dt><code>-r</code></dt> 
<dd>Recursively create snapshots of all descendent datasets</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Creating a ZFS Snapshot</h3>
<p>The following command creates a snapshot named <var>yesterday</var>. This snapshot is mounted on demand in the .zfs/snapshot directory at the root of the <var>pool/home/bob</var> file system.</p>
<p><code># <code>zfs</code> <code>snapshot</code> <var>pool/home/bob</var>@<var>yesterday</var></code></p> <h3>Example 2: Creating and Destroying Multiple Snapshots</h3>
<p>The following command creates snapshots named <var>yesterday</var> of <var>pool/home</var> and all of its descendent file systems. Each snapshot is mounted on demand in the .zfs/snapshot directory at the root of its file system. The second command destroys the newly created snapshots.</p>
<p><code># <code>zfs</code> <code>snapshot</code> <code>-r</code> <var>pool/home</var>@<var>yesterday</var></code></p>
<p><code># <code>zfs</code> <code>destroy</code> <code>-r</code> <var>pool/home</var>@<var>yesterday</var></code></p> <h3>Example 3: Promoting a ZFS Clone</h3>
<p>The following commands illustrate how to test out changes to a file system, and then replace the original file system with the changed one, using clones, clone promotion, and renaming:</p> <pre># <code>zfs</code> <code>create</code> <var>pool/project/production</var>
  populate /pool/project/production with data
# <code>zfs</code> <code>snapshot</code> <var>pool/project/production</var>@<var>today</var>
# <code>zfs</code> <code>clone</code> <var>pool/project/production@today pool/project/beta</var>
  make changes to /pool/project/beta and test them
# <code>zfs</code> <code>promote</code> <var>pool/project/beta</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/production pool/project/legacy</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/beta pool/project/production</var>
  once the legacy version is no longer needed, it can be destroyed
# <code>zfs</code> <code>destroy</code> <var>pool/project/legacy</var></pre> <h3>Example 4: Performing a Rolling Snapshot</h3>
<p>The following example shows how to maintain a history of snapshots with a consistent naming scheme. To keep a week's worth of snapshots, the user destroys the oldest snapshot, renames the remaining snapshots, and then creates a new snapshot, as follows:</p> <pre># <code>zfs</code> <code>destroy</code> <code>-r</code> <var>pool/users@7daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@6daysago</var> @<var>7daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@5daysago</var> @<var>6daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@4daysago</var> @<var>5daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@3daysago</var> @<var>4daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@2daysago</var> @<var>3daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@yesterday</var> @<var>2daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@today</var> @<var>yesterday</var>
# <code>zfs</code> <code>snapshot</code> <code>-r</code> <var>pool/users</var>@<var>today</var></pre> <h2>SEE ALSO</h2>
<p>zfs-bookmark(8), zfs-clone(8), zfs-destroy(8), zfs-diff(8), zfs-hold(8), zfs-rename(8), zfs-rollback(8), zfs-send(8)</p>
