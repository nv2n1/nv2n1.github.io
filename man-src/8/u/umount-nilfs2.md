---
title: "umount.nilfs2(8)"
name: "umount-nilfs2"
section: "8"
letter: "u"
url: "/docs/linux/man/8-umount-nilfs2/"
description: "umount.nilfs2 – unmount NILFS2 file systems"
---

<p>umount.nilfs2 – unmount NILFS2 file systems</p> <h2>SYNOPSIS</h2>
<p>umount [-t nilfs2] [-dfilnrv] device | dir [...]</p><p>umount.nilfs2 [-nrv] dir [...]</p><p>umount.nilfs2 [-V]</p><h2>DESCRIPTION</h2>
<p><b>umount.nilfs2</b> detaches the NILFS2 file system(s) mentioned from the file hierarchy. This is the umount helper for NILFS2 to shutdown the garbage collector <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8) before detaching the file system. Usually it should be invoked through <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8).</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8) for the full set of options. Commonly used options with NILFS2 are as follows:</p>
<dl> 
<dt><b>-V</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b>-i</b></dt> 
<dd>Don't call <b>umount.nilfs2</b>. Valid for <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8).</dd> 
<dt><b>-n</b></dt> 
<dd>Unmount without writing in <i>/etc/mtab</i>. This option must be used carefully because <b>mount.nilfs2</b> and <b>umount.nilfs2</b> use the table to store the process ID of <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8).</dd> 
<dt><b>-r</b></dt> 
<dd>In case unmounting fails, try to remount read-only.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode.</dd>
</dl> <h2>THE LOOP DEVICE</h2>
<p><b>umount.nilfs2</b> will free the loop device (if any) associated with the mount, in case it finds the option `loop=...' in <i>/etc/mtab</i>. The -d option, which also allows <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8) to free the loop device without the `loop=...' option, is not supported.</p> <h2>AUTHOR</h2>
<p><b>umount.nilfs2</b> is written by Ryusuke Konishi &lt;konishi.ryusuke@gmail.com&gt; for NILFS2, based on the umount program included in the util-linux package.</p> <h2>AVAILABILITY</h2>
<p><b>umount.nilfs2</b> is part of the nilfs-utils package and is available from https://nilfs.sourceforge.io.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nilfs/">nilfs</a></b>(8), <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8), <b>mount.nilfs2</b>(8), <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8).</p>
