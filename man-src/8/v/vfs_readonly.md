---
title: "vfs_readonly(8)"
name: "vfs_readonly"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_readonly/"
description: "vfs_readonly – make a Samba share read only for a specified time period"
---

<p>vfs_readonly – make a Samba share read only for a specified time period</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = readonly</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The vfs_readonly VFS module marks a share as read only for all clients connecting within the configured time period. Clients connecting during this time will be denied write access to all files in the share, irrespective of their actual access privileges.</p>
<p>This module is stackable.</p> <h2>OPTIONS</h2>
<p>readonly:period = BEGIN, END</p>
<p>Only mark the share as read only if the client connection was made between the times marked by the BEGIN and END date specifiers. The syntax of these date specifiers is the same as that accepted by the -d option of GNU <b><a href="/docs/linux/man/1-date/">date</a></b>(1).</p> <h2>EXAMPLES</h2>
<p>Mark all shares read only:</p>
 <pre>        <i>[global]</i>
	<b>vfs objects = readonly</b></pre> <p>Mark the [backup] share as read only during business hours:</p>
 <pre>        <i>[backup]</i>
	<b>path = /readonly</b>
	<b>vfs objects = readonly</b>
	<b>readonly:period = readonly:period = &quot;today 9:00&quot;,&quot;today 17:00&quot;</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
