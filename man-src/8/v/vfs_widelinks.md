---
title: "vfs_widelinks(8)"
name: "vfs_widelinks"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_widelinks/"
description: "vfs_widelinks – make a Samba share ignore filesystem symbolic links inside a share"
---

<p>vfs_widelinks – make a Samba share ignore filesystem symbolic links inside a share</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = widelinks</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The vfs_widelinks VFS module hides the existence of symbolic links in the filesystem inside a share. It is used in Samba version 4.13 and above to implement the smb.conf&quot;wide links = yes&quot; functionality that used to be inside the core smbd code. The module should not be loaded explicitly by smb.conf as part of the &quot;vfs objects =&quot; parameter, but is loaded implicitly when &quot;wide links = yes&quot; is enabled. This is to prevent existing smb.conf files from having to be modified to keep the existing insecure &quot;wide links&quot; functionality on a share.</p>
<p>Please note that &quot;wide links = yes&quot; functionality is a deliberately insecure option, and should never be used in Samba installations. On Linux, bind mounts can be used instead to implement anything &quot;wide links = yes&quot; can enable. This module has been created to provide backwards compatibility with existing users of &quot;wide links = yes&quot; installations, but this use cannot be recommended and is not endorsed by the Samba developers.</p>
<p>Note that this implicit loading may become explicit in a later Samba release, and administrators wishing to keep the insecure &quot;wide links&quot; functionality may have to add this module into their &quot;vfs objects =&quot; module list. The Samba project release notes and this manpage will be updated to reflect this when this change is made.</p>
<p>This module is stackable.</p> <h2>EXAMPLES</h2>
<p>No examples listed. This module is implicitly loaded by smbd as needed.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
