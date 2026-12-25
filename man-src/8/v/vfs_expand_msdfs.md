---
title: "vfs_expand_msdfs(8)"
name: "vfs_expand_msdfs"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_expand_msdfs/"
description: "vfs_expand_msdfs – Expand msdfs links depending on client IP"
---

<p>vfs_expand_msdfs – Expand msdfs links depending on client IP</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = expand_msdfs</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>With this module, the link target is not directly a server and share, but this module expects the target to reference a file, containing a table. The file is referenced by means of the msdfs symlink target according to msdfs:@table-filename@/share. The file table-filename is supposed to contain a list of destinations that are looked at from top to bottom:</p>
 <pre>192.168.234 local.samba.org
192.168 remote.samba.org
 default.samba.org</pre> <p>With this, clients from network 192.168.234/24 are redirected to host local.samba.org, clients from 192.168/16 are redirected to remote.samba.org and all other clients go to default.samba.org.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
