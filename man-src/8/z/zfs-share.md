---
title: "zfs-share(8)"
name: "zfs-share"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-share/"
description: "zfs-share – share and unshare ZFS filesystems"
---

<p><code>zfs-share</code> – share and unshare ZFS filesystems</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>share</code> [<code>-l</code>] <code>-a</code>|<var>filesystem</var></td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>unshare</code> <code>-a</code>|<var>filesystem</var>|<var>mountpoint</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zfs</code> <code>share</code> [<code>-l</code>] <code>-a</code>|<var>filesystem</var></dt> 
<dd>Shares available ZFS file systems. <dl> 
<dt><code>-l</code></dt> 
<dd>Load keys for encrypted filesystems as they are being mounted. This is equivalent to executing <code>zfs</code> <code>load-key</code> on each encryption root before mounting it. Note that if a filesystem has <b>keylocation</b>=<b>prompt</b>, this will cause the terminal to interactively block after asking for the key.</dd> 
<dt><code>-a</code></dt> 
<dd>Share all available ZFS file systems. Invoked automatically as part of the boot process.</dd> 
<dt><var>filesystem</var></dt> 
<dd>Share the specified filesystem according to the <b>sharenfs</b> and <b>sharesmb</b> properties. File systems are shared when the <b>sharenfs</b> or <b>sharesmb</b> property is set.</dd> </dl> </dd> 
<dt><code>zfs</code> <code>unshare</code> <code>-a</code>|<var>filesystem</var>|<var>mountpoint</var></dt> 
<dd>Unshares currently shared ZFS file systems. <dl> 
<dt><code>-a</code></dt> 
<dd>Unshare all available ZFS file systems. Invoked automatically as part of the shutdown process.</dd> 
<dt><var>filesystem</var>|<var>mountpoint</var></dt> 
<dd>Unshare the specified filesystem. The command can also be given a path to a ZFS file system shared on the system.</dd> </dl> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-exports/">exports</a>(5), <a href="/docs/linux/man/5-smb-conf/">smb.conf</a>(5), zfsprops(7)</p>
