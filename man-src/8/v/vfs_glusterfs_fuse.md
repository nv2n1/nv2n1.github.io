---
title: "vfs_glusterfs_fuse(8)"
name: "vfs_glusterfs_fuse"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_glusterfs_fuse/"
description: "vfs_glusterfs_fuse – Utilize features provided by GlusterFS"
---

<p>vfs_glusterfs_fuse – Utilize features provided by GlusterFS</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = glusterfs_fuse</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/8-samba/">samba</a></b>(8) suite.</p>
<p>GlusterFS (http://www.gluster.org) is an Open Source clustered file system capable of scaling to several peta-bytes. With its FUSE based native client, GlusterFS is available as a POSIX compliant file system and can hence be shared by Samba without additional steps.</p>
<p>The vfs_glusterfs_fuse VFS module provides an enhanced way to access a Gluster filesystem using a Gluster FUSE mount. It provides support for the get_real_filename VFS call which enhances file access performance by avoiding multiple expensive case folding lookup calls to detect the appropriate case of an existing filename.</p>
<p>Furthermore, this module implements a substitute file-id mechanism. The default file-id mechanism is not working correctly for gluster fuse mount re-exports, so in order to avoid data loss, users exporting gluster fuse mounts with Samba should enable this module.</p>
<p>This module can be combined with other modules, but it should be the last module in the vfs objects list. Modules added to this list to the right of the glusterfs entry may not have any effect at all.</p> <h2>CONFIGURATION</h2>
<p>A basic configuration looks like this.</p>
 <pre>		<i>[share]</i>
		<b>vfs objects = glusterfs_fuse</b>
		<b>path = /absolute/path_of_fusemount</b></pre> <p>Note that vfs_glusterfs_fuse requires a Gluster mount. For accessing glusterfs directly over the GFAPI library please use the vfs_glusterfs module.</p> <h2>OPTIONS</h2>
<p>This module does currently have no further options.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
