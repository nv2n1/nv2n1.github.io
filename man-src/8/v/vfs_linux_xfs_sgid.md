---
title: "vfs_linux_xfs_sgid(8)"
name: "vfs_linux_xfs_sgid"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_linux_xfs_sgid/"
description: "vfs_linux_xfs_sgid – Workaround XFS sgid bit not inherited"
---

<p>vfs_linux_xfs_sgid – Workaround XFS sgid bit not inherited</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = linux_xfs_sgid</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>vfs_linux_xfs_sgid is a VFS module to work around an old Linux XFS bug fixed in 3.11: the SGID bit is not inherited during mkdir when a default ACL is set (https://web.archive.org/web/20160320180937/http://oss.sgi.com/bugzilla/show_bug.cgi?id=280 fixed by https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=42c49d7f249c2487f36d3314753d5d8ebcee8249). The vfs_linux_xfs_sgid VFS module will work around this bug by manually setting the SGID bit after a mkdir if the parent directory had the SGID bit set.</p>
<p>This module is stackable.</p> <h2>EXAMPLES</h2>
<p>Add linux_xfs_sgid functionality for [share]:</p>
 <pre>        <i>[share]</i>
	<b>vfs objects = linux_xfs_sgid</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
