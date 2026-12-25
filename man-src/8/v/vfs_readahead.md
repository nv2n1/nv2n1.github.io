---
title: "vfs_readahead(8)"
name: "vfs_readahead"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_readahead/"
description: "vfs_readahead – pre-load the kernel buffer cache"
---

<p>vfs_readahead – pre-load the kernel buffer cache</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = readahead</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>This vfs_readahead VFS module detects read requests at multiples of a given offset (hex 0x80000 by default) and then tells the kernel via either the readahead system call (on Linux) or the posix_fadvise system call to pre-fetch this data into the buffer cache.</p>
<p>This module is useful for Windows Vista clients reading data using the Windows Explorer program, which asynchronously does multiple file read requests at offset boundaries of 0x80000 bytes.</p>
<p>The offset multiple used is given by the readahead:offset option, which defaults to 0x80000.</p>
<p>The size of the disk read operations performed by vfs_readahead is determined by the readahead:length option. By default this is set to the same value as the readahead:offset option and if not set explicitly will use the current value of readahead:offset.</p>
<p>This module is stackable.</p> <h2>OPTIONS</h2>
<p>readahead:offset = BYTES</p>
<p>The offset multiple that causes readahead to be requested of the kernel buffer cache.</p>
<p>readahead:length = BYTES</p>
<p>The number of bytes requested to be read into the kernel buffer cache on each readahead call.</p>
<p>The following suffixes may be applied to BYTES:</p> 
<p>•K - BYTES is a number of kilobytes</p>

<p>•M - BYTES is a number of megabytes</p>

<p>•G - BYTES is a number of gigabytes</p> <h2>EXAMPLES</h2> <pre>	<i>[hypothetical]</i>
	<b>vfs objects = readahead</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
