---
title: "vfs_shadow_copy(8)"
name: "vfs_shadow_copy"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_shadow_copy/"
description: "vfs_shadow_copy – Expose snapshots to Windows clients as shadow copies."
---

<p>vfs_shadow_copy – Expose snapshots to Windows clients as shadow copies.</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = shadow_copy</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The vfs_shadow_copy VFS module functionality that is similar to Microsoft Shadow Copy services. When setup properly, this module allows Microsoft Shadow Copy clients to browse &quot;shadow copies&quot; on Samba shares.</p>
<p>This module is stackable.</p> <h2>CONFIGURATION</h2>
<p>vfs_shadow_copy relies on a filesystem snapshot implementation. Many common filesystems have native support for this.</p>
<p>Filesystem snapshots must be mounted on specially named directories in order to be recognized by vfs_shadow_copy. The snapshot mount points must be immediate children of the directory being shared.</p>
<p>The snapshot naming convention is @GMT-YYYY.MM.DD-hh.mm.ss, where:</p> 
<p>•YYYY is the 4 digit year</p>

<p>•MM is the 2 digit month</p>

<p>•DD is the 2 digit day</p>

<p>•hh is the 2 digit hour</p>

<p>•mm is the 2 digit minute</p>

<p>•ss is the 2 digit second.</p>
 <p>The vfs_shadow_copy snapshot naming convention can be produced with the following <b><a href="/docs/linux/man/1-date/">date</a></b>(1) command:</p>
 <pre>	TZ=GMT date +@GMT-%Y.%m.%d-%H.%M.%S</pre> <h2>EXAMPLES</h2>
<p>Add shadow copy support to user home directories:</p>
 <pre>        <i>[homes]</i>
	<b>vfs objects = shadow_copy</b></pre> <h2>CAVEATS</h2>
<p>This is not a backup, archival, or version control solution.</p>
<p>With Samba or Windows servers, vfs_shadow_copy is designed to be an end-user tool only. It does not replace or enhance your backup and archival solutions and should in no way be considered as such. Additionally, if you need version control, implement a version control system.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
