---
title: "vfs_shell_snap(8)"
name: "vfs_shell_snap"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_shell_snap/"
description: "vfs_shell_snap – Shell script callouts for snapshot creation and deletion"
---

<p>vfs_shell_snap – Shell script callouts for snapshot creation and deletion</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = shell_snap</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/8-samba/">samba</a></b>(8) suite.</p>
<p>The vfs_shell_snap VFS provides shell-script callouts for snapshot creation and deletion operations issued by remote clients using the File Server Remote VSS Protocol (FSRVP).</p>
<p>The following shell callouts may be configured in smb.conf:</p>
<p><b>shell_snap:check path command</b></p> 
<p>•Called when an FSRVP client wishes to check whether a given share supports snapshot create/delete requests.</p>

<p>•The command is called with a single <i>share_path</i> argument.</p>

<p>•The command must return 0 if <i>share_path</i> is capable of being snapshotted.</p>
 <p><b>shell_snap:create command</b></p> 
<p>•Called when an FSRVP client wishes to create a snapshot.</p>

<p>•The command is called with a single <i>share_path</i> argument.</p>

<p>•The command must return 0 status if the snapshot was successfully taken.</p>

<p>•The command must output the path of the newly created snapshot to stdout.</p>
 <p><b>shell_snap:delete command</b></p> 
<p>•Called when an FSRVP client wishes to delete a snapshot.</p>

<p>•The command is called with <i>base_share_path</i> and <i>snapshot_share_path</i> arguments.</p>

<p>•The command must return 0 status if the snapshot was successfully removed.</p>
<p>All commands are executed as the authenticated FSRVP client user.</p><p>This module is stackable.</p> <h2>CONFIGURATION</h2> <pre>		<i>[share]</i>
		<b>vfs objects = shell_snap</b>
		<b>shell_snap:check path command = snap_check_path.sh</b>
		<b>shell_snap:create command = snap_create.sh</b>
		<b>shell_snap:delete command = snap_delete.sh</b></pre> <p>Samba's FSRVP server must be configured in the [global] section:</p>
 <pre>		<i>[global]</i>
		<b>registry shares = yes</b>
		<b>include = registry</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
