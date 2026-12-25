---
title: "vfs_aio_pthread(8)"
name: "vfs_aio_pthread"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_aio_pthread/"
description: "vfs_aio_pthread – implement async open in Samba vfs using a pthread pool"
---

<p>vfs_aio_pthread – implement async open in Samba vfs using a pthread pool</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = aio_pthread</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The aio_pthread VFS module enables asynchronous opens (for new files) with <b>aio_pthread:aio open = yes</b> on platforms which have the pthreads API available, support the openat() syscall and support per thread credentials (modern Linux kernels).</p>
<p>The module makes use of the global thread pool which uses the <b>aio max threads</b> option.</p>
<p>This module MUST be listed last in any module stack as the Samba VFS open interface is not thread-safe. This module makes direct openat() system calls and does NOT call the Samba VFS open interfaces.</p> <h2>EXAMPLES</h2>
<p>Straight forward use:</p>
 <pre>        <i>[cooldata]</i>
	<b>path = /data/ice</b>
	<b>vfs objects = aio_pthread</b>
	<b>aio_pthread:aio open = yes</b></pre> <h2>OPTIONS</h2>
<p>aio_pthread:aio open = BOOL</p>
<p>Try async opens for creating new files.</p><p>The default is 'no'.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
