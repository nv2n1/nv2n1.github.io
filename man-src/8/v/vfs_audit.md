---
title: "vfs_audit(8)"
name: "vfs_audit"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_audit/"
description: "vfs_audit – record selected Samba VFS operations in the system log"
---

<p>vfs_audit – record selected Samba VFS operations in the system log</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = audit</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The vfs_audit VFS module records selected client operations to the system log using <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3).</p>
<p>The following Samba VFS operations are recorded:</p>
<p>connect</p>
<p>disconnect</p>
<p>opendir</p>
<p>mkdir</p>
<p>rmdir</p>
<p>open</p>
<p>close</p>
<p>rename</p>
<p>unlink</p>
<p>chmod</p>
<p>fchmod</p>
<p>This module is stackable.</p> <h2>OPTIONS</h2>
<p>audit:facility = FACILITY</p>
<p>Log messages to the named <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) facility.</p>
<p>audit:priority = PRIORITY</p>
<p>Log messages with the named <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) priority.</p> <h2>EXAMPLES</h2>
<p>Log operations on all shares using the LOCAL1 facility and NOTICE priority:</p>
 <pre>        <i>[global]</i>
	<b>vfs objects = audit</b>
	<b>audit:facility = LOCAL1</b>
	<b>audit:priority = NOTICE</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
