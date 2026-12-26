---

title: "sshfs(1)"
name: "sshfs"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sshfs/"
description: "SSHFS – filesystem client based on SSH"
---

<p>SSHFS - filesystem client based on SSH</p> <h2>Synopsis</h2>
<p>To mount a filesystem:</p><pre><code>sshfs [user@]host:[dir] mountpoint [options]</code></pre><p>If host is a numeric IPv6 address, it needs to be enclosed in square brackets.</p><p>To unmount it:</p><pre><code>fusermount3 -u mountpoint   # Linux
umount mountpoint           # OS X, FreeBSD</code></pre><h2>Description</h2>
<p>SSHFS allows you to mount a remote filesystem using SSH (more precisely, the SFTP subsystem). Most SSH servers support and enable this SFTP access by default, so SSHFS is very simple to use - there's nothing to do on the server-side.</p>
<p>By default, file permissions are ignored by SSHFS. Any user that can access the filesystem will be able to perform any operation that the remote server permits - based on the credentials that were used to connect to the server. If this is undesired, local permission checking can be enabled with <b>-o default_permissions</b>.</p>
<p>By default, only the mounting user will be able to access the filesystem. Access for other users can be enabled by passing <b>-o allow_other</b>. In this case you most likely also want to use <b>-o default_permissions</b>.</p>
<p>It is recommended to run SSHFS as regular user (not as root). For this to work the mountpoint must be owned by the user. If username is omitted SSHFS will use the local username. If the directory is omitted, SSHFS will mount the (remote) home directory. If you need to enter a password sshfs will ask for it (actually it just runs ssh which ask for the password if needed).</p> <h2>Options</h2> <dl> 
<dt><b>-o opt,[opt...]</b></dt> 
<dd>mount options, see below for details. A a variety of SSH options can be given here as well, see the manual pages for <i><a href="/docs/linux/man/1-sftp/">sftp</a>(1)</i> and <i><a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5)</i>.</dd>
</dl><dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>print help and exit.</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>print version information and exit.</dd> 
<dt><b>-d<b>,</b><b> --debug</b></b></dt> 
<dd>print debugging information.</dd> 
<dt><b>-p</b><i> PORT</i></dt> 
<dd>equivalent to '-o port=PORT'</dd> 
<dt><b>-f</b></dt> 
<dd>do not daemonize, stay in foreground.</dd> 
<dt><b>-s</b></dt> 
<dd>Single threaded operation.</dd> 
<dt><b>-C</b></dt> 
<dd>equivalent to '-o compression=yes'</dd> 
<dt><b>-F</b><i> ssh_configfile</i></dt> 
<dd>specifies alternative ssh configuration file</dd> 
<dt><b>-1</b></dt> 
<dd>equivalent to '-o ssh_protocol=1'</dd> 
<dt><b>-o</b><i> reconnect</i></dt> 
<dd>automatically reconnect to server if connection is interrupted. Attempts to access files that were opened before the reconnection will give errors and need to be re-opened.</dd> 
<dt><b>-o</b><i> delay_connect</i></dt> 
<dd>Don't immediately connect to server, wait until mountpoint is first accessed.</dd> 
<dt><b>-o</b><i> sshfs_sync</i></dt> 
<dd>synchronous writes. This will slow things down, but may be useful in some situations.</dd> 
<dt><b>-o</b><i> no_readahead</i></dt> 
<dd>Only read exactly the data that was requested, instead of speculatively reading more to anticipate the next read request.</dd> 
<dt><b>-o</b><i> sync_readdir</i></dt> 
<dd>synchronous readdir. This will slow things down, but may be useful in some situations.</dd>
</dl><dl> 
<dt><b>-o workaround=LIST</b></dt> 
<dd>Enable the specified workaround. See the <i>Caveats</i> section below for some additional information. Possible values are:</dd>
</dl> <dl> 
<dt><b>rename</b></dt> 
<dd>Emulate overwriting an existing file by deleting and renaming.</dd> 
<dt><b>renamexdev</b></dt> 
<dd>Make rename fail with EXDEV instead of the default EPERM to allow moving files across remote filesystems.</dd> 
<dt><b>truncate</b></dt> 
<dd>Work around servers that don't support truncate by coping the whole file, truncating it locally, and sending it back.</dd> 
<dt><b>fstat</b></dt> 
<dd>Work around broken servers that don't support <i>fstat()</i> by using <i>stat</i> instead.</dd> 
<dt><b>buflimit</b></dt> 
<dd>Work around OpenSSH &quot;buffer fillup&quot; bug.</dd> 
<dt><b>createmode</b></dt> 
<dd>Work around broken servers that produce an error when passing a non-zero mode to create, by always passing a mode of 0.</dd>
</dl>
<dl> 
<dt><b>-o idmap=TYPE</b></dt> 
<dd>How to map remote UID/GIDs to local values. Possible values are:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>no translation of the ID space (default).</dd> 
<dt><b>user</b></dt> 
<dd>map the UID/GID of the remote user to UID/GID of the mounting user.</dd> 
<dt><b>file</b></dt> 
<dd>translate UIDs/GIDs based upon the contents of <i>--uidfile</i> and <i>--gidfile</i>.</dd>
</dl>
<dl> 
<dt><b>-o uidfile=FILE</b></dt> 
<dd>file containing <b>username:uid</b> mappings for <i>-o idmap=file</i></dd> 
<dt><b>-o gidfile=FILE</b></dt> 
<dd>file containing <b>groupname:gid</b> mappings for <i>-o idmap=file</i></dd> 
<dt><b>-o nomap=TYPE</b></dt> 
<dd>with idmap=file, how to handle missing mappings:</dd>
</dl> <dl> 
<dt><b>ignore</b></dt> 
<dd>don't do any re-mapping</dd> 
<dt><b>error</b></dt> 
<dd>return an error (default)</dd>
</dl>
<dl> 
<dt><b>-o ssh_command=CMD</b></dt> 
<dd>execute CMD instead of 'ssh'</dd> 
<dt><b>-o ssh_protocol=N</b></dt> 
<dd>ssh protocol to use (default: 2)</dd> 
<dt><b>-o sftp_server=SERV</b></dt> 
<dd>path to sftp server or subsystem (default: sftp)</dd> 
<dt><b>-o directport=PORT</b></dt> 
<dd>directly connect to PORT bypassing ssh</dd>
</dl><dl> 
<dt><b>-o</b><i> passive</i></dt> 
<dd>communicate over stdin and stdout bypassing network. Useful for mounting local filesystem on the remote side. An example using dpipe command would be <b>dpipe /usr/lib/openssh/sftp-server = ssh</b> <b>RemoteHostname sshfs :/directory/to/be/shared ~/mnt/src -o passive</b></dd> 
<dt><b>-o</b><i> disable_hardlink</i></dt> 
<dd>With this option set, attempts to call <i><a href="/docs/linux/man/2-link/">link</a>(2)</i> will fail with error code ENOSYS.</dd> 
<dt><b>-o</b><i> transform_symlinks</i></dt> 
<dd>transform absolute symlinks on remote side to relative symlinks. This means that if e.g. on the server side <b>/foo/bar/com</b> is a symlink to <b>/foo/blub</b>, SSHFS will transform the link target to <b>../blub</b> on the client side.</dd> 
<dt><b>-o</b><i> contain_symlinks</i></dt> 
<dd>reject symlink targets that are absolute or contain <b>..</b> components. When a blocked symlink is encountered, readlink returns EPERM. This is enabled by default to prevent a malicious server from inducing local file reads or writes through crafted symlink targets. Note that this is stricter than <b>transform_symlinks</b>: the two options should not normally be combined, since transformed results often contain <b>..</b> and would be rejected by containment.</dd> 
<dt><b>-o</b><i> no_contain_symlinks</i></dt> 
<dd>disable symlink containment and allow all symlink targets through unchanged, including absolute paths and paths containing <b>..</b>. Only use this with fully trusted servers.</dd> 
<dt><b>-o</b><i> follow_symlinks</i></dt> 
<dd>follow symlinks on the server, i.e. present them as regular files on the client. If a symlink is dangling (i.e, the target does not exist) the behavior depends on the remote server - the entry may appear as a symlink on the client, or it may appear as a regular file that cannot be accessed.</dd> 
<dt><b>-o</b><i> no_check_root</i></dt> 
<dd>don't check for existence of 'dir' on server</dd> 
<dt><b>-o</b><i> password_stdin</i></dt> 
<dd>read password from stdin (only for pam_mount!)</dd>
</dl><dl> 
<dt><b>-o dir_cache=BOOL</b></dt> 
<dd>Enables (<i>yes</i>) or disables (<i>no</i>) the SSHFS directory cache. The directory cache holds the names of directory entries. Enabling it allows <i><a href="/docs/linux/man/3-readdir/">readdir</a>(3)</i> system calls to be processed without network access.</dd> 
<dt><b>-o dcache_max_size=N</b></dt> 
<dd>sets the maximum size of the directory cache.</dd> 
<dt><b>-o dcache_timeout=N</b></dt> 
<dd>sets timeout for directory cache in seconds.</dd> 
<dt><b>-o dcache_{stat,link,dir}_timeout=N</b></dt> 
<dd>sets separate timeout for {attributes, symlinks, names} in the directory cache.</dd> 
<dt><b>-o dcache_clean_interval=N</b></dt> 
<dd>sets the interval for automatic cleaning of the directory cache.</dd> 
<dt><b>-o dcache_min_clean_interval=N</b></dt> 
<dd>sets the interval for forced cleaning of the directory cache when full.</dd>
</dl><dl> 
<dt><b>-o</b><i> direct_io</i></dt> 
<dd>This option disables the use of page cache (file content cache) in the kernel for this filesystem. This has several affects:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Each read() or write() system call will initiate one or more read or write operations, data will not be cached in the kernel.</dd> 
<dt>2.</dt> 
<dd>The return value of the read() and write() system calls will correspond to the return values of the read and write operations. This is useful for example if the file size is not known in advance (before reading it). e.g. /proc filesystem</dd>
</dl>
<dl> 
<dt><b>-o max_conns=N</b></dt> 
<dd>sets the maximum number of simultaneous SSH connections to use. Each connection is established with a separate SSH process. The primary purpose of this feature is to improve the responsiveness of the file system during large file transfers. When using more than once connection, the <i>password_stdin</i> and <i>passive</i> options can not be used, and the <i>buflimit</i> workaround is not supported.</dd>
</dl><p>In addition, SSHFS accepts several options common to all FUSE file systems. These are described in the <i>mount.fuse</i> manpage (look for &quot;general&quot;, &quot;libfuse specific&quot;, and &quot;high-level API&quot; options).</p> <h2>Caveats / Workarounds</h2> <h3>Hardlinks</h3>
<p>If the SSH server supports the <i>hardlinks</i> extension, SSHFS will allow you to create hardlinks. However, hardlinks will always appear as individual files when seen through an SSHFS mount, i.e. they will appear to have different inodes and an <i>st_nlink</i> value of 1.</p> <h3>Rename</h3>
<p>Some SSH servers do not support atomically overwriting the destination when renaming a file. In this case you will get an error when you attempt to rename a file and the destination already exists. A workaround is to first remove the destination file, and then do the rename. SSHFS can do this automatically if you call it with <i>-o</i> <i>workaround=rename</i>. However, in this case it is still possible that someone (or something) recreates the destination file after SSHFS has removed it, but before SSHFS had the time to rename the old file. In this case, the rename will still fail.</p> <h3>Permission denied when moving files across remote filesystems</h3>
<p>Most SFTP servers return only a generic &quot;failure&quot; when failing to rename across filesystem boundaries (EXDEV). sshfs normally converts this generic failure to a permission denied error (EPERM). If the option <b>-o</b> <b>workaround=renamexdev</b> is given, generic failures will be considered EXDEV errors which will make programs like <i><a href="/docs/linux/man/1-mv/">mv</a>(1)</i> attempt to actually move the file after the failed rename.</p> <h3>SSHFS hangs for no apparent reason</h3>
<p>In some cases, attempts to access the SSHFS mountpoint may freeze if no filesystem activity has occurred for some time. This is typically caused by the SSH connection being dropped because of inactivity without SSHFS being informed about that. As a workaround, you can try to mount with <b>-o ServerAliveInterval=15</b>. This will force the SSH connection to stay alive even if you have no activity.</p> <h3>SSHFS hangs after the connection was interrupted</h3>
<p>By default, network operations in SSHFS run without timeouts, mirroring the default behavior of SSH itself. As a consequence, if the connection to the remote host is interrupted (e.g. because a network cable was removed), operations on files or directories under the mountpoint will block until the connection is either restored or closed altogether (e.g. manually). Applications that try to access such files or directories will generally appear to &quot;freeze&quot; when this happens.</p>
<p>If it is acceptable to discard data being read or written, a quick workaround is to kill the responsible <b>sshfs</b> process, which will make any blocking operations on the mounted filesystem error out and thereby &quot;unfreeze&quot; the relevant applications. Note that force unmounting with <b>fusermount -zu</b>, on the other hand, does not help in this case and will leave read/write operations in the blocking state.</p>
<p>For a more automatic solution, one can use the <b>-o ServerAliveInterval=15</b> option mentioned above, which will drop the connection after not receiving a response for 3 * 15 = 45 seconds from the remote host. By also supplying <b>-o</b> <b>reconnect</b>, one can ensure that the connection is re-established as soon as possible afterwards. As before, this will naturally lead to loss of data that was in the process of being read or written at the time when the connection was interrupted.</p> <h2>Mounting from /etc/fstab</h2>
<p>To mount an SSHFS filesystem from <b>/etc/fstab</b>, simply use <b>sshfs</b> as the file system type. (For backwards compatibility, you may also use <b>fuse.sshfs</b>).</p> <h2>See also</h2>
<p>The <i><a href="/docs/linux/man/8-mount-fuse/">mount.fuse</a>(8)</i> manpage.</p> <h2>Getting Help</h2>
<p>If you need help, please ask on the &lt;&lt;fuse-sshfs@lists.sourceforge.net&gt;&gt; mailing list (subscribe at &lt;https://lists.sourceforge.net/lists/listinfo/fuse-sshfs&gt;).</p>
<p>Please report any bugs on the GitHub issue tracker at &lt;https://github.com/libfuse/libfuse/issues&gt;.</p> <h2>Authors</h2>
<p>SSHFS is currently maintained by Nikolaus Rath &lt;&lt;Nikolaus@rath.org&gt;&gt;, and was created by Miklos Szeredi &lt;&lt;miklos@szeredi.hu&gt;&gt;.</p>
<p>This man page was originally written by Bartosz Fenski &lt;&lt;fenio@debian.org&gt;&gt; for the Debian GNU/Linux distribution (but it may be used by others).</p>
