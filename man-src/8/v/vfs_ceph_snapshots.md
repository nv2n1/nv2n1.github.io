---
title: "vfs_ceph_snapshots(8)"
name: "vfs_ceph_snapshots"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_ceph_snapshots/"
description: "vfs_ceph_snapshots – Expose CephFS snapshots as shadow-copies"
---

<p>vfs_ceph_snapshots – Expose CephFS snapshots as shadow-copies</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = ceph_snapshots</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/8-samba/">samba</a></b>(8) suite.</p>
<p>The vfs_ceph_snapshots VFS module exposes CephFS snapshots for use by Samba. When enabled, SMB clients such as Windows Explorer's Previous Versions dialog, can enumerate snapshots and access them via &quot;timewarp&quot; tokens.</p>
<p>This module can be combined with vfs_ceph, but vfs_ceph_snapshots must be listed first in the vfs objects parameter list.</p>
<p>CephFS support for ceph.snap.btime virtual extended attributes is required for this module to work properly. This support was added via https://tracker.ceph.com/issues/38838.</p> <h2>CONFIGURATION</h2>
<p>When used atop vfs_ceph, path refers to an absolute path within the Ceph filesystem and should not be mounted locally:</p>
 <pre>		<i>[share]</i>
		<b>vfs objects = ceph_snapshots ceph</b>
		<b>path = /non-mounted/cephfs/path</b>
		<b>kernel share modes = no</b></pre> <p>vfs_ceph_snapshots can also be used atop a kernel CephFS mounted share path, without vfs_ceph. In this case Samba's default VFS backend vfs_default is used:</p>
 <pre>		<i>[share]</i>
		<b>vfs objects = ceph_snapshots</b>
		<b>path = /mnt/cephfs/</b></pre> <h2>OPTIONS</h2>
<p>ceph:snapdir = subdirectory</p>
<p>Allows for the configuration of the special CephFS snapshot subdirectory name. This parameter should only be changed from the &quot;.snap&quot; default if the ceph.conf client snapdir or snapdirname mount option settings are changed from their matching &quot;.snap&quot; defaults.</p><p>Default: <b>ceph:snapdir = .snap</b></p>
<p>Example: <b>ceph:snapdir = .snapshots</b></p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
