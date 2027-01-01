---
title: "eaccess(2)"
name: "eaccess"
section: "2"
letter: "e"
url: "/docs/linux/man/2-eaccess/"
description: "access, eaccess, faccessat – check accessibility of a file"
---

<p><code>access</code>, <code>eaccess</code>, <code>faccessat</code> – check accessibility of a file</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int
access(const char *path, int mode);
int
eaccess(const char *path, int mode);
int
faccessat(int fd, const char *path, int mode, int flag);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>access</code>() and <code>eaccess</code>() system calls check the accessibility of the file named by the <var>path</var> argument for the access permissions indicated by the <var>mode</var> argument. The value of <var>mode</var> is either the bitwise-inclusive OR of the access permissions to be checked (<code>R_OK</code> for read permission, <code>W_OK</code> for write permission, and <code>X_OK</code> for execute/search permission), or the existence test (<code>F_OK</code>).</p>
<p>For additional information, see the File Access Permission section of <a href="/docs/linux/man/2-intro/">intro</a>(2).</p>
<p>The <code>eaccess</code>() system call uses the effective user ID and the group access list to authorize the request; the <code>access</code>() system call uses the real user ID in place of the effective user ID, the real group ID in place of the effective group ID, and the rest of the group access list.</p>
<p>The <code>faccessat</code>() system call is equivalent to <code>access</code>() except in the case where <var>path</var> specifies a relative path. In this case the file whose accessibility is to be determined is located relative to the directory associated with the file descriptor <var>fd</var> instead of the current working directory. If <code>faccessat</code>() is passed the special value <code>AT_FDCWD</code> in the <var>fd</var> parameter, the current working directory is used and the behavior is identical to a call to <code>access</code>(). Values for <var>flag</var> are constructed by a bitwise-inclusive OR of flags from the following list, defined in <code>&lt;fcntl.h&gt;</code>:</p>
<dl> 
<dt><code>AT_EACCESS</code></dt> 
<dd>The checks for accessibility are performed using the effective user and group IDs instead of the real user and group ID as required in a call to <code>access</code>().</dd>
</dl>
<p>Even if a process's real or effective user has appropriate privileges and indicates success for <code>X_OK</code>, the file may not actually have execute permission bits set. Likewise for <code>R_OK</code> and <code>W_OK</code>.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>access</code>(), <code>eaccess</code>(), or <code>faccessat</code>() will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The value of the <var>mode</var> argument is invalid.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of a pathname exceeded 255 characters, or an entire path name exceeded 1023 characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named file does not exist.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt>[<code>EROFS</code>]</dt> 
<dd>Write access is requested for a file on a read-only file system.</dd> 
<dt>[<code>ETXTBSY</code>]</dt> 
<dd>Write access is requested for a pure procedure (shared text) file presently being executed.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Permission bits of the file mode do not permit the requested access, or search permission is denied on a component of the path prefix.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>path</var> argument points outside the process's allocated address space.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd>
</dl>
<p>Also, the <code>faccessat</code>() system call may fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>path</var> argument does not specify an absolute path and the <var>fd</var> argument is neither <code>AT_FDCWD</code> nor a valid file descriptor.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The value of the <var>flag</var> argument is not valid.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>The <var>path</var> argument is not an absolute path and <var>fd</var> is neither <code>AT_FDCWD</code> nor a file descriptor associated with a directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-chmod/">chmod</a>(2), <a href="/docs/linux/man/2-intro/">intro</a>(2), <a href="/docs/linux/man/2-stat/">stat</a>(2)</p> <h2>STANDARDS</h2>
<p>The <code>access</code>() system call is expected to conform to IEEE Std 1003.1-1990 (“POSIX.1”). The <code>faccessat</code>() system call follows The Open Group Extended API Set 2 specification.</p> <h2>HISTORY</h2>
<p>The <code>access</code>() function appeared in Version 7 AT&amp;T UNIX. The <code>faccessat</code>() system call appeared in FreeBSD 8.0.</p> <h2>SECURITY CONSIDERATIONS</h2>
<p>The <code>access</code>() system call is a potential security hole due to race conditions and should never be used. Set-user-ID and set-group-ID applications should restore the effective user or group ID, and perform actions directly rather than use <code>access</code>() to simulate access checks for the real user or group ID. The <code>eaccess</code>() system call likewise may be subject to races if used inappropriately.</p>
<p><code>access</code>() remains useful for providing clues to users as to whether operations make sense for particular filesystem objects (e.g. 'delete' menu item only highlighted in a writable folder ... avoiding interpretation of the st_mode bits that the application might not understand -- e.g. in the case of AFS). It also allows a cheaper file existence test than <a href="/docs/linux/man/2-stat/">stat</a>(2).</p>
