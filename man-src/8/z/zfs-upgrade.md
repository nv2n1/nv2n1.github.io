---
title: "zfs-upgrade(8)"
name: "zfs-upgrade"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-upgrade/"
description: "zfs-upgrade – manage on-disk version of ZFS filesystems"
---

<p><code>zfs-upgrade</code> – manage on-disk version of ZFS filesystems</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>upgrade</code></td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>upgrade</code> <code>-v</code></td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>upgrade</code> [<code>-r</code>] [<code>-V</code> <var>version</var>] <code>-a</code>|<var>filesystem</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zfs</code> <code>upgrade</code></dt> 
<dd>Displays a list of file systems that are not the most recent version.</dd> 
<dt><code>zfs</code> <code>upgrade</code> <code>-v</code></dt> 
<dd>Displays a list of currently supported file system versions.</dd> 
<dt><code>zfs</code> <code>upgrade</code> [<code>-r</code>] [<code>-V</code> <var>version</var>] <code>-a</code>|<var>filesystem</var></dt> 
<dd>Upgrades file systems to a new on-disk version. Once this is done, the file systems will no longer be accessible on systems running older versions of ZFS. <code>zfs</code> <code>send</code> streams generated from new snapshots of these file systems cannot be accessed on systems running older versions of ZFS. <p>In general, the file system version is independent of the pool version. See zpool-features(7) for information on features of ZFS storage pools.</p> <p>In some cases, the file system version and the pool version are interrelated and the pool version must be upgraded before the file system version can be upgraded.</p> <dl> 
<dt><code>-V</code> <var>version</var></dt> 
<dd>Upgrade to <var>version</var>. If not specified, upgrade to the most recent version. This option can only be used to increase the version number, and only up to the most recent version supported by this version of ZFS.</dd> 
<dt><code>-a</code></dt> 
<dd>Upgrade all file systems on all imported pools.</dd> 
<dt><var>filesystem</var></dt> 
<dd>Upgrade the specified file system.</dd> 
<dt><code>-r</code></dt> 
<dd>Upgrade the specified file system and all descendent file systems.</dd> </dl> </dd>
</dl> <h2>SEE ALSO</h2>
<p>zpool-upgrade(8)</p>
