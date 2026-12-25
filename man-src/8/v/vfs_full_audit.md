---
title: "vfs_full_audit(8)"
name: "vfs_full_audit"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_full_audit/"
description: "vfs_full_audit – record Samba VFS operations in the system log"
---

<p>vfs_full_audit – record Samba VFS operations in the system log</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = full_audit</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The vfs_full_audit VFS module records selected client operations to the system log using <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3).</p>
<p>vfs_full_audit is able to record the complete set of Samba VFS operations:</p>
<p>aio_force</p>
<p>brl_lock_windows</p>
<p>brl_unlock_windows</p>
<p>chdir</p>
<p>close</p>
<p>closedir</p>
<p>connect</p>
<p>create_dfs_pathat</p>
<p>create_file</p>
<p>disconnect</p>
<p>disk_free</p>
<p>durable_cookie</p>
<p>durable_disconnect</p>
<p>durable_reconnect</p>
<p>fallocate</p>
<p>fchflags</p>
<p>fchmod</p>
<p>fchown</p>
<p>fcntl</p>
<p>fdopendir</p>
<p>fget_compression</p>
<p>fget_dos_attributes</p>
<p>fget_nt_acl</p>
<p>fgetxattr</p>
<p>file_id_create</p>
<p>filesystem_sharemode</p>
<p>flistxattr</p>
<p>fntimes</p>
<p>freaddir_attr</p>
<p>fremovexattr</p>
<p>fs_capabilities</p>
<p>fsctl</p>
<p>fset_dos_attributes</p>
<p>fset_nt_acl</p>
<p>fsetxattr</p>
<p>fs_file_id</p>
<p>fstat</p>
<p>fstatat</p>
<p>fstreaminfo</p>
<p>fsync_recv</p>
<p>fsync_send</p>
<p>ftruncate</p>
<p>get_alloc_size</p>
<p>get_dfs_referrals</p>
<p>get_dos_attributes_recv</p>
<p>get_dos_attributes_send</p>
<p>getlock</p>
<p>get_quota</p>
<p>get_real_filename</p>
<p>get_real_filename_at</p>
<p>get_shadow_copy_data</p>
<p>getwd</p>
<p>getxattrat_recv</p>
<p>getxattrat_send</p>
<p>is_offline</p>
<p>lchown</p>
<p>linkat</p>
<p>linux_setlease</p>
<p>lock</p>
<p>lseek</p>
<p>lstat</p>
<p>mkdirat</p>
<p>mknodat</p>
<p>ntimes</p>
<p>offload_read_recv</p>
<p>offload_read_send</p>
<p>offload_write_recv</p>
<p>offload_write_send</p>
<p>open</p>
<p>openat</p>
<p>parent_pathname</p>
<p>pread</p>
<p>pread_recv</p>
<p>pread_send</p>
<p>pwrite</p>
<p>pwrite_recv</p>
<p>pwrite_send</p>
<p>read</p>
<p>read_dfs_pathat</p>
<p>readdir</p>
<p>readlinkat</p>
<p>realpath</p>
<p>recvfile</p>
<p>removexattr</p>
<p>renameat</p>
<p>rewinddir</p>
<p>sendfile</p>
<p>set_compression</p>
<p>set_offline</p>
<p>set_quota</p>
<p>snap_check_path</p>
<p>snap_create</p>
<p>snap_delete</p>
<p>stat</p>
<p>statvfs</p>
<p>strict_lock_check</p>
<p>symlinkat</p>
<p>sys_acl_blob_get_fd</p>
<p>sys_acl_delete_def_fd</p>
<p>sys_acl_get_fd</p>
<p>sys_acl_set_fd</p>
<p>translate_name</p>
<p>unlinkat</p>
<p>write</p>
<p>In addition to these operations, vfs_full_audit recognizes the special operation names &quot;all&quot; and &quot;none &quot;, which refer to all the VFS operations and none of the VFS operations respectively.</p>
<p>If an unknown operation name is used (for example an operation name is miss-spelled), the module will fail to load and clients will be refused connections to a share using this module.</p>
<p>vfs_full_audit records operations in fixed format consisting of fields separated by '|' characters. The format is:</p>
 <pre>		smbd_audit: PREFIX|OPERATION|RESULT|FILE</pre> <p>The record fields are:</p> 
<p>•PREFIX - the result of the full_audit:prefix string after variable substitutions</p>

<p>•OPERATION - the name of the VFS operation</p>

<p>•RESULT - whether the operation succeeded or failed</p>

<p>•FILE - the name of the file or directory the operation was performed on</p>
 <p>This module is stackable.</p> <h2>OPTIONS</h2>
<p>full_audit:prefix = STRING</p>
<p>Prepend audit messages with STRING. STRING is processed for standard substitution variables listed in <b>smb.conf</b>(5). The default prefix is &quot;%u|%I&quot;.</p>
<p>full_audit:success = LIST</p>
<p>LIST is a list of VFS operations that should be recorded if they succeed. Operations are specified using the names listed above. Operations can be unset by prefixing the names with &quot;!&quot;. The default is none operations.</p>
<p>full_audit:failure = LIST</p>
<p>LIST is a list of VFS operations that should be recorded if they failed. Operations are specified using the names listed above. Operations can be unset by prefixing the names with &quot;!&quot;. The default is none operations.</p>
<p>full_audit:facility = FACILITY</p>
<p>Log messages to the named <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) facility.</p>
<p>full_audit:priority = PRIORITY</p>
<p>Log messages with the named <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) priority.</p>
<p>full_audit:syslog = true/false</p>
<p>Log messages to syslog (default) or as a debug level 1 message.</p>
<p>full_audit:log_secdesc = true/false</p>
<p>Log an sddl form of the security descriptor coming in when a client sets an acl. Defaults to false.</p> <h2>EXAMPLES</h2>
<p>Log file and directory open operations on the [records] share using the LOCAL7 facility and ALERT priority, including the username and IP address. Logging excludes the open VFS function on failures:</p>
 <pre>        <i>[records]</i>
	<b>path = /data/records</b>
	<b>vfs objects = full_audit</b>
	<b>full_audit:prefix = %u|%I</b>
	<b>full_audit:success = open opendir</b>
	<b>full_audit:failure = all !open</b>
	<b>full_audit:facility = LOCAL7</b>
	<b>full_audit:priority = ALERT</b></pre> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
