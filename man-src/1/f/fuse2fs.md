---
title: "fuse2fs(1)"
name: "fuse2fs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fuse2fs/"
description: "fuse2fs – FUSE file system client for ext2/ext3/ext4 file systems"
---

<p>fuse2fs – FUSE file system client for ext2/ext3/ext4 file systems</p> <h2>SYNOPSIS</h2>
<pre><code>fuse2fs [ device/image ] [ mountpoint ] [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fuse2fs</b> is a FUSE file system client that supports reading and writing from devices or image files containing ext2, ext3, and ext4 file systems.</p> <h2>OPTIONS</h2> <h3>general options:</h3>
<dl> 
<dt><b>-o</b> opt,[opt...]</dt> 
<dd>mount options</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>print help</dd> 
<dt><b>-V</b> <b>--version</b></dt> 
<dd>print version</dd>
</dl> <h3>fuse2fs options:</h3>
<dl> 
<dt><b>-o</b> ro</dt> 
<dd>read-only mount</dd> 
<dt><b>-o</b> rw</dt> 
<dd>read-write mount (default)</dd> 
<dt><b>-o</b> bsddf</dt> 
<dd>bsd-style df (default)</dd> 
<dt><b>-o</b> minixdf</dt> 
<dd>minix-style df</dd> 
<dt><b>-o</b> acl</dt> 
<dd>enable file access control lists</dd> 
<dt><b>-o</b> cache_size</dt> 
<dd>Set the disk cache size to this quantity. The quantity may contain the suffixes k, m, or g. By default, the size is 32MB. The size may not be larger than 2GB.</dd> 
<dt><b>-o</b> direct</dt> 
<dd>Use O_DIRECT to access the block device.</dd> 
<dt><b>-o</b> errors=panic</dt> 
<dd>dump core on error</dd> 
<dt><b>-o</b> fakeroot</dt> 
<dd>pretend to be root for permission checks</dd> 
<dt><b>-o</b> fuse2fs_debug</dt> 
<dd>enable fuse2fs debugging</dd> 
<dt><b>-o</b> kernel</dt> 
<dd>Behave more like the kernel ext4 driver in the following ways: Allows processes owned by other users to access the filesystem. Uses the kernel's permissions checking logic instead of fuse2fs's. Enables setuid and device files. Note that these options can still be overridden (e.g. <i>nosuid</i> ) later.</dd> 
<dt><b>-o</b> lockfile=path</dt> 
<dd>use this file to control access to the filesystem</dd> 
<dt><b>-o</b> no_default_opts</dt> 
<dd>do not include default fuse options</dd> 
<dt><b>-o</b> norecovery</dt> 
<dd>do not replay the journal and mount the file system read-only</dd>
</dl> <h3>FUSE options:</h3>
<dl> 
<dt><b>-d -o</b> debug</dt> 
<dd>enable debug output (implies -f)</dd> 
<dt><b>-f</b></dt> 
<dd>foreground operation</dd> 
<dt><b>-s</b></dt> 
<dd>disable multi-threaded operation</dd>
</dl>
<p>For other FUSE options please see <b><a href="/docs/linux/man/8-mount-fuse/">mount.fuse</a></b>(8) or see the output of <i>fuse2fs --helpfull</i></p> <h2>AVAILABILITY</h2>
<p><b>fuse2fs</b> is part of the e2fsprogs package and is available from http://e2fsprogs.sourceforge.net.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-ext4/">ext4</a></b>(5) <b><a href="/docs/linux/man/8-e2fsck/">e2fsck</a></b>(8), <b><a href="/docs/linux/man/8-mount-fuse/">mount.fuse</a></b>(8)</p>
