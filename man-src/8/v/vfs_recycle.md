---
title: "vfs_recycle(8)"
name: "vfs_recycle"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_recycle/"
description: "vfs_recycle – Samba VFS recycle bin"
---

<p>vfs_recycle – Samba VFS recycle bin</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = recycle</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The vfs_recycle intercepts file deletion requests and moves the affected files to a temporary repository rather than deleting them immediately. This gives the same effect as the Recycle Bin on Windows computers.</p>
<p>The Recycle Bin will not appear in Windows Explorer views of the network file system (share) nor on any mapped drive. Instead, a directory called .recycle will be automatically created when the first file is deleted and recycle:repository is not configured. If recycle:repository is configured, the name of the created directory depends on recycle:repository. Users can recover files from the recycle bin. If the recycle:keeptree option has been specified, deleted files will be found in a path identical with that from which the file was deleted.</p>
<p>This module is stackable.</p> <h2>OPTIONS</h2>
<p>recycle:repository = PATH</p>
<p>Path of the directory where deleted files should be moved.</p><p>If this option is not set, the default path .recycle is used.</p> <p>recycle:directory_mode = MODE</p>
<p>Set MODE to the octal mode the recycle repository should be created with. The recycle repository will be created when first file is deleted. If recycle:subdir_mode is not set, MODE also applies to subdirectories.</p><p>If this option is not set, the default mode 0700 is used.</p> <p>recycle:subdir_mode = MODE</p>
<p>Set MODE to the octal mode with which sub directories of the recycle repository should be created.</p><p>If this option is not set, subdirectories will be created with the mode from recycle:directory_mode.</p> <p>recycle:keeptree = BOOL</p>
<p>Specifies whether the directory structure should be preserved or whether the files in a directory that is being deleted should be kept separately in the repository.</p>
<p>recycle:versions = BOOL</p>
<p>If this option is True, two files with the same name that are deleted will both be kept in the repository. Newer deleted versions of a file will be called &quot;Copy #x of filename&quot;.</p>
<p>recycle:touch = BOOL</p>
<p>Specifies whether a file's access date should be updated when the file is moved to the repository.</p>
<p>recycle:touch_mtime = BOOL</p>
<p>Specifies whether a file's last modified date should be updated when the file is moved to the repository.</p>
<p>recycle:minsize = BYTES</p>
<p>Files that are smaller than the number of bytes specified by this parameter will not be put into the repository.</p>
<p>recycle:maxsize = BYTES</p>
<p>Files that are larger than the number of bytes specified by this parameter will not be put into the repository.</p>
<p>recycle:exclude = LIST</p>
<p>List of files that should not be put into the repository when deleted, but deleted in the normal way. Wildcards such as * and ? are supported.</p>
<p>recycle:exclude_dir = LIST</p>
<p>List of directories whose files should not be put into the repository when deleted, but deleted in the normal way. Wildcards such as * and ? are supported.</p>
<p>recycle:noversions = LIST</p>
<p>Specifies a list of paths (wildcards such as * and ? are supported) for which no versioning should be used. Only useful when recycle:versions is enabled.</p> <h2>EXAMPLES</h2>
<p>Move files &quot;deleted&quot; on <i>share</i> to <i>/data/share/.recycle</i> instead of deleting them:</p>
 <pre>        <i>[share]</i>
	<b>path = /data/share</b>
	<b>vfs objects = recycle</b>
	<b>recycle:repository = .recycle</b>
	<b>recycle:keeptree = yes</b>
	<b>recycle:versions = yes</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
