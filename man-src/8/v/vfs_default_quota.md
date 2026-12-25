---
title: "vfs_default_quota(8)"
name: "vfs_default_quota"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_default_quota/"
description: "vfs_default_quota – store default quota records for Windows clients"
---

<p>vfs_default_quota – store default quota records for Windows clients</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = default_quota</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>Many common quota implementations only store quotas for users and groups, but do not store a default quota. The vfs_default_quota module allows Samba to store default quota values which can be examined using the Windows Explorer interface.</p>
<p>By default, Samba returns NO_LIMIT the default quota and refuses to update them. vfs_default_quota maps the default quota to the quota record of a user. By default the root user is taken because quota limits for root are typically not enforced.</p>
<p>This module is stackable.</p> <h2>OPTIONS</h2>
<p>default_quota:uid = UID</p>
<p>UID specifies the user ID of the quota record where the default user quota values are stored.</p>
<p>default_quota:gid = GID</p>
<p>GID specifies the group ID of the quota record where the default group quota values are stored.</p>
<p>default_quota:uid nolimit = BOOL</p>
<p>If this parameter is True, then the user whose quota record is storing the default user quota will be reported as having a quota of NO_LIMIT. Otherwise, the stored values will be reported.</p>
<p>default_quota:gid nolimit = BOOL</p>
<p>If this parameter is True, then the group whose quota record is storing the default group quota will be reported as having a quota of NO_LIMIT. Otherwise, the stored values will be reported.</p> <h2>EXAMPLES</h2>
<p>Store the default quota record in the quota record for the user with ID 65535 and report that user as having no quota limits:</p>
 <pre>        <i>[global]</i>
	<b>vfs objects = default_quota</b>
	<b>default_quota:uid = 65535</b>
	<b>default_quota:uid nolimit = yes</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
