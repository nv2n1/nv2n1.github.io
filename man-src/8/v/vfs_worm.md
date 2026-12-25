---
title: "vfs_worm(8)"
name: "vfs_worm"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_worm/"
description: "vfs_worm – disallows writes for older file"
---

<p>vfs_worm – disallows writes for older file</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = worm</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The vfs_worm module controls the writability of files and folders depending on their change time and a adjustable grace period.</p>
<p>If the change time of a file or directory is older than the specified grace period, the write access will be denied, independent of further access controls (e.g. by the filesystem).</p>
<p>In the case that the grace period is not exceed, the worm module will not impact any access controls.</p> <h2>OPTIONS</h2>
<p>worm:grace_period = SECONDS</p>
<p>Period in seconds which defines the time how long the write access should be handled by the normal access controls. After this grace period the file or directory becomes read only.</p> <h2>EXAMPLES</h2>
<p>Deny the write access to files and folders, which are older than five minutes (300 seconds):</p>
 <pre>	<i>[wormshare]</i>
	<b>vfs objects = worm</b>
	<b>worm:grace_period = 300</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
