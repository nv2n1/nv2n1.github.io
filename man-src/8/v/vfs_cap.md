---
title: "vfs_cap(8)"
name: "vfs_cap"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_cap/"
description: "vfs_cap – CAP encode filenames"
---

<p>vfs_cap – CAP encode filenames</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = cap</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>CAP (Columbia Appletalk Protocol) encoding is a technique for representing non-ASCII filenames in ASCII. The vfs_cap VFS module translates filenames to and from CAP format, allowing users to name files in their native encoding.</p>
<p>CAP encoding is most commonly used in Japanese language environments.</p>
<p>This module is stackable.</p> <h2>EXAMPLES</h2>
<p>On a system using GNU libiconv, use CAP encoding to support users in the Shift_JIS locale:</p>
 <pre>        <i>[global]</i>
	<b>dos charset = CP932</b>
	<b>dos charset = CP932</b>
	<b>vfs objects = cap</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
