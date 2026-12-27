---
title: "zfs-rename(8)"
name: "zfs-rename"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-rename/"
description: "zfs-rename – rename ZFS dataset"
---

<p><code>zfs-rename</code> – rename ZFS dataset</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>rename</code> [<code>-f</code>] <var>filesystem</var>|<var>volume</var>|<var>snapshot</var> <var>filesystem</var>|<var>volume</var>|<var>snapshot</var></td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>rename</code> <code>-p</code> [<code>-f</code>] <var>filesystem</var>|<var>volume</var> <var>filesystem</var>|<var>volume</var></td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>rename</code> <code>-u</code> [<code>-f</code>] <var>filesystem</var> <var>filesystem</var></td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>rename</code> <code>-r</code> <var>snapshot</var> <var>snapshot</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zfs</code> <code>rename</code> [<code>-f</code>] <var>filesystem</var>|<var>volume</var>|<var>snapshot</var> <var>filesystem</var>|<var>volume</var>|<var>snapshot</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>zfs</code> <code>rename</code> <code>-p</code> [<code>-f</code>] <var>filesystem</var>|<var>volume</var> <var>filesystem</var>|<var>volume</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>zfs</code> <code>rename</code> <code>-u</code> [<code>-f</code>] <var>filesystem</var> <var>filesystem</var></dt> 
<dd>Renames the given dataset. The new target can be located anywhere in the ZFS hierarchy, with the exception of snapshots. Snapshots can only be renamed within the parent file system or volume. When renaming a snapshot, the parent file system of the snapshot does not need to be specified as part of the second argument. Renamed file systems can inherit new mount points, in which case they are unmounted and remounted at the new mount point. <dl> 
<dt><code>-f</code></dt> 
<dd>Force unmount any file systems that need to be unmounted in the process. This flag has no effect if used together with the <code>-u</code> flag.</dd> 
<dt><code>-p</code></dt> 
<dd>Creates all the nonexistent parent datasets. Datasets created in this manner are automatically mounted according to the <b>mountpoint</b> property inherited from their parent.</dd> 
<dt><code>-u</code></dt> 
<dd>Do not remount file systems during rename. If a file system's <b>mountpoint</b> property is set to <b>legacy</b> or <b>none</b>, the file system is not unmounted even if this option is not given.</dd> </dl> </dd> 
<dt><code>zfs</code> <code>rename</code> <code>-r</code> <var>snapshot</var> <var>snapshot</var></dt> 
<dd>Recursively rename the snapshots of all descendent datasets. Snapshots are the only dataset that can be renamed recursively.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Promoting a ZFS Clone</h3>
<p>The following commands illustrate how to test out changes to a file system, and then replace the original file system with the changed one, using clones, clone promotion, and renaming:</p> <pre># <code>zfs</code> <code>create</code> <var>pool/project/production</var>
  populate /pool/project/production with data
# <code>zfs</code> <code>snapshot</code> <var>pool/project/production</var>@<var>today</var>
# <code>zfs</code> <code>clone</code> <var>pool/project/production@today pool/project/beta</var>
  make changes to /pool/project/beta and test them
# <code>zfs</code> <code>promote</code> <var>pool/project/beta</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/production pool/project/legacy</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/beta pool/project/production</var>
  once the legacy version is no longer needed, it can be destroyed
# <code>zfs</code> <code>destroy</code> <var>pool/project/legacy</var></pre> <h3>Example 2: Performing a Rolling Snapshot</h3>
<p>The following example shows how to maintain a history of snapshots with a consistent naming scheme. To keep a week's worth of snapshots, the user destroys the oldest snapshot, renames the remaining snapshots, and then creates a new snapshot, as follows:</p> <pre># <code>zfs</code> <code>destroy</code> <code>-r</code> <var>pool/users@7daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@6daysago</var> @<var>7daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@5daysago</var> @<var>6daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@4daysago</var> @<var>5daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@3daysago</var> @<var>4daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@2daysago</var> @<var>3daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@yesterday</var> @<var>2daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@today</var> @<var>yesterday</var>
# <code>zfs</code> <code>snapshot</code> <code>-r</code> <var>pool/users</var>@<var>today</var></pre>
