---
title: "zfs-destroy(8)"
name: "zfs-destroy"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-destroy/"
description: "zfs-destroy – destroy ZFS dataset, snapshots, or bookmark"
---

<p><code>zfs-destroy</code> – destroy ZFS dataset, snapshots, or bookmark</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>destroy</code> [<code>-Rfnprv</code>] <var>filesystem</var>|<var>volume</var></td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>destroy</code> [<code>-Rdnprv</code>] <var>filesystem</var>|<var>volume</var>@<var>snap</var>[%<var>snap</var>[,<var>snap</var>[%<var>snap</var>]]]…</td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>destroy</code> <var>filesystem</var>|<var>volume</var>#<var>bookmark</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zfs</code> <code>destroy</code> [<code>-Rfnprv</code>] <var>filesystem</var>|<var>volume</var></dt> 
<dd>Destroys the given dataset. By default, the command unshares any file systems that are currently shared, unmounts any file systems that are currently mounted, and refuses to destroy a dataset that has active dependents (children or clones). <dl> 
<dt><code>-R</code></dt> 
<dd>Recursively destroy all dependents, including cloned file systems outside the target hierarchy.</dd> 
<dt><code>-f</code></dt> 
<dd>Forcibly unmount file systems. This option has no effect on non-file systems or unmounted file systems.</dd> 
<dt><code>-n</code></dt> 
<dd>Do a dry-run (&quot;No-op&quot;) deletion. No data will be deleted. This is useful in conjunction with the <code>-v</code> or <code>-p</code> flags to determine what data would be deleted.</dd> 
<dt><code>-p</code></dt> 
<dd>Print machine-parsable verbose information about the deleted data.</dd> 
<dt><code>-r</code></dt> 
<dd>Recursively destroy all children.</dd> 
<dt><code>-v</code></dt> 
<dd>Print verbose information about the deleted data.</dd> </dl> <p>Extreme care should be taken when applying either the <code>-r</code> or the <code>-R</code> options, as they can destroy large portions of a pool and cause unexpected behavior for mounted file systems in use.</p> </dd> 
<dt><code>zfs</code> <code>destroy</code> [<code>-Rdnprv</code>] <var>filesystem</var>|<var>volume</var>@<var>snap</var>[%<var>snap</var>[,<var>snap</var>[%<var>snap</var>]]]…</dt> 
<dd>Attempts to destroy the given snapshot(s). This will fail if any clones of the snapshot exist or if the snapshot is held. In this case, by default, <code>zfs</code> <code>destroy</code> will have no effect and exit in error. If the <code>-d</code> option is applied, the command will instead mark the given snapshot for automatic destruction as soon as it becomes eligible. While marked for destruction, a snapshot remains visible, and the user may create new clones from it and place new holds on it. <p>The read-only snapshot properties <b>defer_destroy</b> and <b>userrefs</b> are used by <code>zfs</code> <code>destroy</code> to determine eligibility and marked status.</p> <p>An inclusive range of snapshots may be specified by separating the first and last snapshots with a percent sign. The first and/or last snapshots may be left blank, in which case the filesystem's oldest or newest snapshot will be implied.</p> <p>Multiple snapshots (or ranges of snapshots) of the same filesystem or volume may be specified in a comma-separated list of snapshots. Only the snapshot's short name (the part after the <b>@</b>) should be specified when using a range or comma-separated list to identify multiple snapshots.</p> <dl> 
<dt><code>-R</code></dt> 
<dd>Recursively destroy all clones of these snapshots, including the clones, snapshots, and children. If this flag is specified, the <code>-d</code> flag will have no effect.</dd> 
<dt><code>-d</code></dt> 
<dd>Rather than returning error if the given snapshot is ineligible for immediate destruction, mark it for deferred, automatic destruction once it becomes eligible.</dd> 
<dt><code>-n</code></dt> 
<dd>Do a dry-run (&quot;No-op&quot;) deletion. No data will be deleted. This is useful in conjunction with the <code>-p</code> or <code>-v</code> flags to determine what data would be deleted.</dd> 
<dt><code>-p</code></dt> 
<dd>Print machine-parsable verbose information about the deleted data.</dd> 
<dt><code>-r</code></dt> 
<dd>Destroy (or mark for deferred deletion) all snapshots with this name in descendent file systems.</dd> 
<dt><code>-v</code></dt> 
<dd>Print verbose information about the deleted data.</dd> </dl> <p>Extreme care should be taken when applying either the <code>-r</code> or the <code>-R</code> options, as they can destroy large portions of a pool and cause unexpected behavior for mounted file systems in use.</p> </dd> 
<dt><code>zfs</code> <code>destroy</code> <var>filesystem</var>|<var>volume</var>#<var>bookmark</var></dt> 
<dd>The given bookmark is destroyed.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Creating and Destroying Multiple Snapshots</h3>
<p>The following command creates snapshots named <var>yesterday</var> of <var>pool/home</var> and all of its descendent file systems. Each snapshot is mounted on demand in the .zfs/snapshot directory at the root of its file system. The second command destroys the newly created snapshots.</p>
<p><code># <code>zfs</code> <code>snapshot</code> <code>-r</code> <var>pool/home</var>@<var>yesterday</var></code></p>
<p><code># <code>zfs</code> <code>destroy</code> <code>-r</code> <var>pool/home</var>@<var>yesterday</var></code></p> <h3>Example 2: Promoting a ZFS Clone</h3>
<p>The following commands illustrate how to test out changes to a file system, and then replace the original file system with the changed one, using clones, clone promotion, and renaming:</p> <pre># <code>zfs</code> <code>create</code> <var>pool/project/production</var>
  populate /pool/project/production with data
# <code>zfs</code> <code>snapshot</code> <var>pool/project/production</var>@<var>today</var>
# <code>zfs</code> <code>clone</code> <var>pool/project/production@today pool/project/beta</var>
  make changes to /pool/project/beta and test them
# <code>zfs</code> <code>promote</code> <var>pool/project/beta</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/production pool/project/legacy</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/beta pool/project/production</var>
  once the legacy version is no longer needed, it can be destroyed
# <code>zfs</code> <code>destroy</code> <var>pool/project/legacy</var></pre> <h3>Example 3: Performing a Rolling Snapshot</h3>
<p>The following example shows how to maintain a history of snapshots with a consistent naming scheme. To keep a week's worth of snapshots, the user destroys the oldest snapshot, renames the remaining snapshots, and then creates a new snapshot, as follows:</p> <pre># <code>zfs</code> <code>destroy</code> <code>-r</code> <var>pool/users@7daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@6daysago</var> @<var>7daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@5daysago</var> @<var>6daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@4daysago</var> @<var>5daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@3daysago</var> @<var>4daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@2daysago</var> @<var>3daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@yesterday</var> @<var>2daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@today</var> @<var>yesterday</var>
# <code>zfs</code> <code>snapshot</code> <code>-r</code> <var>pool/users</var>@<var>today</var></pre> <h2>SEE ALSO</h2>
<p>zfs-create(8), zfs-hold(8), zfsprops(8)</p>
