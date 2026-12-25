---
title: "vfs_dirsort(8)"
name: "vfs_dirsort"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_dirsort/"
description: "vfs_dirsort – Sort directory contents"
---

<p>vfs_dirsort – Sort directory contents</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = dirsort</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The vfs_dirsort module sorts directory entries alphabetically before sending them to the client.</p>
<p>Please be aware that adding this module might have negative performance implications for large directories.</p> <h2>EXAMPLES</h2>
<p>Sort directories for all shares:</p>
 <pre>        <i>[global]</i>
	<b>vfs objects = dirsort</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
