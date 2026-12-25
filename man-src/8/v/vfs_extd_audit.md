---
title: "vfs_extd_audit(8)"
name: "vfs_extd_audit"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_extd_audit/"
description: "vfs_extd_audit – record selected Samba VFS operations"
---

<p>vfs_extd_audit – record selected Samba VFS operations</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = extd_audit</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The extd_audit VFS module records selected client operations to both the <b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8) log and system log (using <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3)).</p>
<p>Other than logging to the <b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8) log, vfs_extd_audit is identical to <b><a href="/docs/linux/man/8-vfs_audit/">vfs_audit</a></b>(8).</p>
<p>This module is stackable.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
