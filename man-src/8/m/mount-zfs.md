---
title: "mount.zfs(8)"
name: "mount-zfs"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mount-zfs/"
description: "mount.zfs – mount ZFS filesystem"
---

<p><code>mount.zfs</code> – mount ZFS filesystem</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mount.zfs</code></td> <td>[<code>-sfnvh</code>] [<code>-o</code> <var>options</var>] <var>dataset</var> <var>mountpoint</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>mount.zfs</code> helper is used by <a href="/docs/linux/man/8-mount/">mount</a>(8) to mount filesystem snapshots and <b>mountpoint=</b><var>legacy</var> ZFS filesystems, as well as by zfs(8) when the <b>ZFS_MOUNT_HELPER</b> environment variable is not set. Users should should invoke either <a href="/docs/linux/man/8-mount/">mount</a>(8) or zfs(8) in most cases.</p>
<p><var>options</var> are handled according to the <i>Temporary Mount Point Properties</i> section in zfsprops(7), except for those described below.</p>
<p>If /etc/mtab is a regular file and <code>-n</code> was not specified, it will be updated via libmount.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-s</code></dt> 
<dd>Ignore unknown (sloppy) mount options.</dd> 
<dt><code>-f</code></dt> 
<dd>Do everything except actually executing the system call.</dd> 
<dt><code>-n</code></dt> 
<dd>Never update /etc/mtab.</dd> 
<dt><code>-v</code></dt> 
<dd>Print resolved mount options and parser state.</dd> 
<dt><code>-h</code></dt> 
<dd>Print the usage message.</dd> 
<dt><code>-o</code> <var>zfsutil</var></dt> 
<dd>This private flag indicates that <a href="/docs/linux/man/8-mount/">mount</a>(8) is being called by the zfs(8) command.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-fstab/">fstab</a>(5), <a href="/docs/linux/man/8-mount/">mount</a>(8), zfs-mount(8)</p>
