---
title: "vfs_unityed_media(8)"
name: "vfs_unityed_media"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_unityed_media/"
description: "vfs_unityed_media – Allow multiple Avid clients to share a network drive."
---

<p>vfs_unityed_media – Allow multiple Avid clients to share a network drive.</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = unityed_media</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>Unityed Media is related with Media Harmony VFS, the main difference between Unityed Media and Media Harmony is that Unityed Media doesn't need manual refreshing of media directories. Unityed Media handles your media files in a similar way to the way Unity, ISIS, EditShare or another dedicated solution does. Without client-side application and on hardware of your choice.</p>
<p>This module is stackable.</p> <h2>CONFIGURATION</h2>
<p>If Mac and Windows Avid clients will be accessing the same folder, they should be given separate share definitions, with hidden Mac files vetoed on the Windows share. See EXAMPLES.</p> <h2>OPTIONS</h2>
<p>unityed_media:clientid = user | hostname | ip</p>
<p>Controls what client related identifier is appended to user specific paths:</p>

<p>•user (default) - use the username.</p>

<p>•hostname - use the hostname. Note this will not work with OS X clients as these always send a generic string (&quot;workstation&quot;) to the server..</p>

<p>•ip - use the client's IP address. NOTE: this is untested and may not work at all.</p>
 <h2>EXAMPLES</h2>
<p>Enable unityed_media for Mac and Windows clients:</p>
 <pre>        <i>[avid_mac]</i>
	<b>path = /avid</b>
	<b>vfs objects = unityed_media</b>
        <i>[avid_win]</i>
	<b>path = /avid</b>
	<b>vfs objects = unityed_media</b>
	<b>veto files = /.DS_Store/._@/.Trash@/.Spotlight@/.hidden/.hotfiles@/.vol/</b>
	<b>delete veto files = yes</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
