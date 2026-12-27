---
title: "dump.erofs(1)"
name: "dump-erofs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dump-erofs/"
description: "dump.erofs – retrieve directory and file entries, show specific file or overall disk statistics information from an EROFS-formatted image."
---

<p>dump.erofs – retrieve directory and file entries, show specific file or overall disk statistics information from an EROFS-formatted image.</p> <h2>SYNOPSIS</h2>
<pre><code>dump.erofs [OPTIONS] IMAGE</code></pre><h2>DESCRIPTION</h2>
<p><b>dump.erofs</b> is used to retrieve erofs metadata and data from <i>IMAGE</i> and demonstrate <br/> 1) overall disk statistics, <br/> 2) superblock information, <br/> 3) file information of the given inode NID, <br/> 4) file extent information of the given inode NID, <br/> 5) file content for the given inode NID.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--device=</b><i>path</i></dt> 
<dd>Specify an extra device to be used together. You may give multiple <b>--device</b> options in the correct order.</dd> 
<dt><b>--ls</b></dt> 
<dd>List directory contents. <i>NID</i> or <i>path</i> required.</dd> 
<dt><b>--cat</b></dt> 
<dd>Write file content to standard output. <i>NID</i> or <i>path</i> required.</dd> 
<dt><b>--nid=</b><i>NID</i></dt> 
<dd>Specify an inode NID in order to print its file information.</dd> 
<dt><b>--path=</b><i>path</i></dt> 
<dd>Specify an inode path in order to print its file information.</dd> 
<dt><b>-e</b></dt> 
<dd>Show the file extent information. <i>NID</i> or <i>path</i> required.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help string and exit.</dd> 
<dt><b>-s</b></dt> 
<dd>Show superblock information. This is the default if no options are specified.</dd> 
<dt><b>-S</b></dt> 
<dd>Show image statistics, including file type/size distribution, number of (un)compressed files, compression ratio, etc.</dd>
</dl> <h2>AUTHOR</h2>
<p>Initial code was written by Wang Qi &lt;mpiglet@outlook.com&gt;, Guo Xuenan &lt;guoxuenan@huawei.com&gt;.</p>
<p>This manual page was written by Guo Xuenan &lt;guoxuenan@huawei.com&gt;</p> <h2>AVAILABILITY</h2>
<p><b>dump.erofs</b> is part of erofs-utils package and is available from git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs-utils.git.</p> <h2>SEE ALSO</h2>
<p><b>mkfs.erofs(1),</b> <b>fsck.erofs(1)</b></p>
