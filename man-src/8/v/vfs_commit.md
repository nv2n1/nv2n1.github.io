---
title: "vfs_commit(8)"
name: "vfs_commit"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_commit/"
description: "vfs_commit – flush dirty data at specified intervals"
---

<p>vfs_commit – flush dirty data at specified intervals</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = commit</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The vfs_commit VFS module keeps track of the amount of data written to a file and synchronizes it to disk when a specified amount accumulates.</p>
<p>vfs_commit is useful in two circumstances. First, if you have very precious data, the impact of unexpected power loss can be minimized by a small commit:dthresh value. Secondly, write performance can be improved on some systems by flushing file data early and at regular intervals.</p>
<p>This module is stackable.</p> <h2>OPTIONS</h2>
<p>commit:dthresh = BYTES</p>
<p>Synchronize file data each time the specified number of bytes has been written.</p><p>The following suffixes may be applied to BYTES:</p> 
<p>•K - BYTES is a number of kilobytes</p>

<p>•M - BYTES is a number of megabytes</p>

<p>•G - BYTES is a number of gigabytes</p>
 <h2>EXAMPLES</h2>
<p>Synchronize the file data on the [precious] share after every 512 kilobytes (524288 bytes) of data is written:</p>
 <pre>        <i>[precious]</i>
	<b>path = /data/precious</b>
	<b>vfs objects = commit</b>
	<b>commit:dthresh = 512K</b></pre> <h2>CAVEATS</h2>
<p>On some systems, the data synchronization performed by commit may reduce performance.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
