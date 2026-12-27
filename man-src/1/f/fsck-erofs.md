---
title: "fsck.erofs(1)"
name: "fsck-erofs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fsck-erofs/"
description: "fsck.erofs – tool to check an EROFS filesystem's integrity"
---

<p>fsck.erofs – tool to check an EROFS filesystem's integrity</p> <h2>SYNOPSIS</h2>
<pre><code>fsck.erofs [OPTIONS] IMAGE</code></pre><h2>DESCRIPTION</h2>
<p>fsck.erofs is used to scan an EROFS filesystem <i>IMAGE</i> and check the integrity of it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version number of fsck.erofs and exit.</dd> 
<dt><b>-d </b><i>#</i></dt> 
<dd>Specify the level of debugging messages. The default is 2, which shows basic warning messages.</dd> 
<dt><b>-p</b></dt> 
<dd>Print total compression ratio of all files including compressed and non-compressed files.</dd> 
<dt><b>--device=</b><i>path</i></dt> 
<dd>Specify an extra blob device to be used together. You may give multiple <b>--device</b> options in the correct order.</dd> 
<dt><b>--extract</b><i>[=directory]</i></dt> 
<dd>Test to extract the whole file system. It scans all inode data, including compressed inode data, which leads to more I/O and CPU load, so it might take a long time depending on the image size. <p>Optionally extract contents of the <i>IMAGE</i> to <i>directory</i>.</p> </dd> 
<dt><b>--no-sbcrc</b></dt> 
<dd>Bypass the on-disk superblock checksum verification.</dd> 
<dt><b>--nid=</b><i>#</i></dt> 
<dd>Specify the target inode by its NID for checking or extraction. The default is the root inode.</dd> 
<dt><b>--path=</b><i>path</i></dt> 
<dd>Specify the target inode by its path for checking or extraction. If both <b>--nid</b> and <b>--path</b> are specified, <b>--path</b> takes precedence.</dd> 
<dt><b>--[no-]xattrs</b></dt> 
<dd>Whether to dump extended attributes during extraction (default off).</dd> 
<dt><b>--xattr-inode-digest</b></dt> 
<dd>Verify per-inode digests recorded as extended attributes during image creation with <b>mkfs.erofs --xattr-inode-digest</b>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help string and exit.</dd> 
<dt><b>-a</b>, <b>-A</b>, <b>-y</b></dt> 
<dd>These options do nothing at all; they are provided only for compatibility with the fsck programs of other filesystems.</dd>
</dl> <h2>AUTHOR</h2>
<p>This version of <b>fsck.erofs</b> is written by Daeho Jeong &lt;daehojeong@google.com&gt;.</p> <h2>AVAILABILITY</h2>
<p><b>fsck.erofs</b> is part of erofs-utils package and is available from git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs-utils.git.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8).</p>
