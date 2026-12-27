---
title: "zfs-clone(8)"
name: "zfs-clone"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-clone/"
description: "zfs-clone – clone snapshot of ZFS dataset"
---

<p><code>zfs-clone</code> – clone snapshot of ZFS dataset</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>clone</code> [<code>-pu</code>] [<code>-o</code> <var>property</var>=<var>value</var>]… <var>snapshot</var> <var>filesystem</var>|<var>volume</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>See the Clones section of zfsconcepts(7) for details. The target dataset can be located anywhere in the ZFS hierarchy, and is created as the same type as the original.</p>
<dl> 
<dt><code>-o</code> <var>property</var>=<var>value</var></dt> 
<dd>Sets the specified property; see <code>zfs</code> <code>create</code> for details.</dd> 
<dt><code>-p</code></dt> 
<dd>Creates all the non-existing parent datasets. Datasets created in this manner are automatically mounted according to the <b>mountpoint</b> property inherited from their parent. If the target filesystem or volume already exists, the operation completes successfully.</dd> 
<dt><code>-u</code></dt> 
<dd>Do not mount the newly created file system.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Creating a ZFS Clone</h3>
<p>The following command creates a writable file system whose initial contents are the same as <var>pool/home/bob@yesterday</var>.</p>
<p><code># <code>zfs</code> <code>clone</code> <var>pool/home/bob@yesterday pool/clone</var></code></p> <h3>Example 2: Promoting a ZFS Clone</h3>
<p>The following commands illustrate how to test out changes to a file system, and then replace the original file system with the changed one, using clones, clone promotion, and renaming:</p> <pre># <code>zfs</code> <code>create</code> <var>pool/project/production</var>
  populate /pool/project/production with data
# <code>zfs</code> <code>snapshot</code> <var>pool/project/production</var>@<var>today</var>
# <code>zfs</code> <code>clone</code> <var>pool/project/production@today pool/project/beta</var>
  make changes to /pool/project/beta and test them
# <code>zfs</code> <code>promote</code> <var>pool/project/beta</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/production pool/project/legacy</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/beta pool/project/production</var>
  once the legacy version is no longer needed, it can be destroyed
# <code>zfs</code> <code>destroy</code> <var>pool/project/legacy</var></pre> <h2>SEE ALSO</h2>
<p>zfs-promote(8), zfs-snapshot(8)</p>
