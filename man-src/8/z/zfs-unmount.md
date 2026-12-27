---
title: "zfs-unmount(8)"
name: "zfs-unmount"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-unmount/"
description: "zfs-mount – manage mount state of ZFS filesystems"
---

<p><code>zfs-mount</code> – manage mount state of ZFS filesystems</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>mount</code> [<code>-j</code>]</td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>mount</code> [<code>-Oflv</code>] [<code>-o</code> <var>options</var>] <code>-a</code>|<code>-R</code> <var>filesystem</var>|<var>filesystem</var></td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>unmount</code> [<code>-fu</code>] <code>-a</code>|<var>filesystem</var>|<var>mountpoint</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zfs</code> <code>mount</code> [<code>-j</code>]</dt> 
<dd>Displays all ZFS file systems currently mounted. <dl> 
<dt><code>-j</code>, <code>--json</code></dt> 
<dd>Displays all mounted file systems in JSON format.</dd> </dl> </dd> 
<dt><code>zfs</code> <code>mount</code> [<code>-Oflv</code>] [<code>-o</code> <var>options</var>] <code>-a</code>|<code>-R</code> <var>filesystem</var>|<var>filesystem</var></dt> 
<dd>Mount ZFS filesystem on a path described by its <b>mountpoint</b> property, if the path exists and is empty. If <b>mountpoint</b> is set to <i>legacy</i>, the filesystem should be instead mounted using <a href="/docs/linux/man/8-mount/">mount</a>(8). <dl> 
<dt><code>-O</code></dt> 
<dd>Perform an overlay mount. Allows mounting in non-empty <b>mountpoint</b>. See <a href="/docs/linux/man/8-mount/">mount</a>(8) for more information.</dd> 
<dt><code>-a</code></dt> 
<dd>Mount all available ZFS file systems. Invoked automatically as part of the boot process if configured.</dd> 
<dt><code>-R</code></dt> 
<dd>Mount the specified filesystems along with all their children.</dd> 
<dt><var>filesystem</var></dt> 
<dd>Mount the specified filesystem.</dd> 
<dt><code>-o</code> <var>options</var></dt> 
<dd>An optional, comma-separated list of mount options to use temporarily for the duration of the mount. See the <i>Temporary Mount Point Properties</i> section of zfsprops(7) for details.</dd> 
<dt><code>-l</code></dt> 
<dd>Load keys for encrypted filesystems as they are being mounted. This is equivalent to executing <code>zfs</code> <code>load-key</code> on each encryption root before mounting it. Note that if a filesystem has <b>keylocation</b>=<b>prompt</b>, this will cause the terminal to interactively block after asking for the key.</dd> 
<dt><code>-v</code></dt> 
<dd>Report mount progress.</dd> 
<dt><code>-f</code></dt> 
<dd>Attempt to force mounting of all filesystems, even those that couldn't normally be mounted (e.g. redacted datasets).</dd> </dl> </dd> 
<dt><code>zfs</code> <code>unmount</code> [<code>-fu</code>] <code>-a</code>|<var>filesystem</var>|<var>mountpoint</var></dt> 
<dd>Unmounts currently mounted ZFS file systems. <dl> 
<dt><code>-a</code></dt> 
<dd>Unmount all available ZFS file systems. Invoked automatically as part of the shutdown process.</dd> 
<dt><code>-f</code></dt> 
<dd>Forcefully unmount the file system, even if it is currently in use. This option is not supported on Linux.</dd> 
<dt><code>-u</code></dt> 
<dd>Unload keys for any encryption roots unmounted by this command.</dd> 
<dt><var>filesystem</var>|<var>mountpoint</var></dt> 
<dd>Unmount the specified filesystem. The command can also be given a path to a ZFS file system mount point on the system.</dd> </dl> </dd>
</dl>
