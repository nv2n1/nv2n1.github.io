---
title: "erofs(5)"
name: "erofs"
section: "5"
letter: "e"
url: "/docs/linux/man/5-erofs/"
description: "erofs – the Enhanced Read-Only File System"
---

<p>erofs – the Enhanced Read-Only File System</p> <h2>DESCRIPTION</h2>
<p><b>erofs</b> is a create-once read-only filesystem, with support for compression and a multi-device backing store.</p>
<p>There are two inode formats:</p>
<dl> 
<dt>•</dt> 
<dd>32-byte compact with 16-bit UID/GID, 32-bit file size, and no file times</dd> 
<dt>•</dt> 
<dd>64-byte extended with 32-bit UID/GID, 64-bit file size, and a modification time (<i>st_mtim</i>).</dd>
</dl> <h3>Mount options</h3>
<dl> 
<dt><b>user_xattr</b></dt> 
 
<dt><b>nouser_xattr</b></dt> 
<dd>Controls whether <i>user</i> extended attributes are exposed. Defaults to yes.</dd> 
<dt><b>acl</b></dt> 
 
<dt><b>noacl</b></dt> 
<dd>Controls whether POSIX <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5)s are exposed. Defaults to yes.</dd> 
<dt><b>cache_strategy</b>=<b>disabled</b>|<b>readahead</b>|<b>readaround</b></dt> 
<dd>Cache allocation for compressed files: never, if reading from start of file, regardless of position. Defaults to <b>readaround</b>.</dd> 
<dt><b>dax</b></dt> 
 
<dt><b>dax</b>=<b>always</b>|<b>never</b></dt> 
<dd>Direct Access control. If <b>always</b> and the source device supports DAX, uncompressed non-inlined files will be read directly, without going through the page cache. <b>dax</b> is a synonym for <b>always</b>. Defaults to unset, which is equivalent to <b>never</b>.</dd> 
<dt><b>device</b>=<b><i>blobdev</i></b></dt> 
<dd>Add extra device holding some of the data. Must be given as many times and in the same order as <b>--blobdev</b> was to <b>mkfs.erofs</b>(1).</dd> 
<dt><b>domain_id</b>=<b><i>did</i></b></dt> 
 
<dt><b>fsid</b>=<b><i>id</i></b></dt> 
<dd>Control CacheFiles on-demand read support. To be documented.</dd>
</dl> <h2>VERSIONS</h2>
<p><b>erofs</b> images are versioned through the use of feature flags; these are listed in the <b>-E</b> section of <b>mkfs.erofs</b>(1),</p> <h2>CONFIGURATION</h2>
<p>Linux must be configured with the <b>CONFIG_EROFS_FS</b> option to mount EROFS filesystems. There are sub-configuration items that restrict the availability of some of the parameters above.</p> <h2>SEE ALSO</h2>
<p><b>mkfs.erofs</b>(1), <b>fsck.erofs</b>(1), <b>dump.erofs</b>(1)</p>
<p><i>Documentation/filesystems/erofs.rst</i> in the Linux source.</p>
