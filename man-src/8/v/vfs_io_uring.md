---
title: "vfs_io_uring(8)"
name: "vfs_io_uring"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_io_uring/"
description: "vfs_io_uring – Implement async io in Samba vfs using io_uring of Linux (>= 5.1)."
---

<p>vfs_io_uring – Implement async io in Samba vfs using io_uring of Linux (&gt;= 5.1).</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = io_uring</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The io_uring VFS module enables asynchronous pread, pwrite and fsync using the io_uring infrastructure of Linux (&gt;= 5.1). This provides much less overhead compared to the usage of the pthreadpool for async io.</p>
<p>This module SHOULD be listed last in any module stack as it requires real kernel file descriptors.</p> <h2>EXAMPLES</h2>
<p>Straight forward use:</p>
 <pre>        <i>[cooldata]</i>
	<b>path = /data/ice</b>
	<b>vfs objects = io_uring</b></pre> <h2>OPTIONS</h2>
<p>io_uring:num_entries = NUMBER_OF_QUEUE_ENTRIES</p>
<p>The number of entries in the submission queue. The maximum allowed value depends on the kernel version and the kernel will roundup the value to a power of 2.</p><p>The default is '128'.</p> <p>io_uring:sqpoll = BOOL</p>
<p>Use the IORING_SETUP_SQPOLL feature.</p><p>The default is 'no'.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_setup</b>(2).</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
