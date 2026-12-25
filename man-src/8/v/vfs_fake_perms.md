---
title: "vfs_fake_perms(8)"
name: "vfs_fake_perms"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_fake_perms/"
description: "vfs_fake_perms – enable read only Roaming Profiles"
---

<p>vfs_fake_perms – enable read only Roaming Profiles</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = fake_perms</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The vfs_fake_perms VFS module was created to allow Roaming Profile files and directories to be set (on the Samba server under UNIX) as read only. This module will, if installed on the Profiles share, report to the client that the Profile files and directories are writeable. This satisfies the client even though the files will never be overwritten as the client logs out or shuts down.</p>
<p>This module is stackable.</p> <h2>EXAMPLES</h2> <pre>        <i>[Profiles]</i>
	<b>path = /profiles</b>
	<b>vfs objects = fake_perms</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
