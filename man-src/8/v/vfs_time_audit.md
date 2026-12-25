---
title: "vfs_time_audit(8)"
name: "vfs_time_audit"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_time_audit/"
description: "vfs_time_audit – samba vfs module to log slow VFS operations"
---

<p>vfs_time_audit – samba vfs module to log slow VFS operations</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = time_audit</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The time_audit VFS module logs system calls that take longer than the number of milliseconds defined by the variable time_audit:timeout. It will log the calls and the time spent in it.</p>
<p>It's kind of comparable with strace -T and is helpful to reveal performance problems with the underlying file and storage subsystems.</p>
<p>This module is stackable.</p> <h2>OPTIONS</h2>
<p>time_audit:timeout = number of milliseconds</p>
<p>VFS calls that take longer than the defined number of milliseconds that should be logged. The default is 10000 (10s).</p> <h2>EXAMPLES</h2>
<p>This would log VFS calls that take longer than 3 seconds:</p>
 <pre>        <i>[sample_share]</i>
	<b>path = /test/sample_share</b>
	<b>vfs objects = time_audit</b>
	<b>time_audit:timeout = 3000</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>The time_audit VFS module was created with contributions from Abhidnya Chirmule.</p>
