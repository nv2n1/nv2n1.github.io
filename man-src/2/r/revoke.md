---
title: "revoke(2)"
name: "revoke"
section: "2"
letter: "r"
url: "/docs/linux/man/2-revoke/"
description: "revoke – revoke file access"
---

<p><code>revoke</code> – revoke file access</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int
revoke(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>revoke</code>() system call invalidates all current open file descriptors in the system for the file named by <var>path</var>. Subsequent operations on any such descriptors fail, with the exceptions that a <code>read</code>() from a character device file which has been revoked returns a count of zero (end of file), and a <code>close</code>() system call will succeed. If the file is a special file for a device which is open, the device close function is called as if all open references to the file had been closed using a special close method which does not block.</p>
<p>Access to a file may be revoked only by its owner or the super user. The <code>revoke</code>() system call is currently supported only for block and character special device files. It is normally used to prepare a terminal device for a new login session, preventing any access by a previous user of the terminal.</p> <h2>RETURN VALUES</h2>
<p>The <code>revoke</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Access to the named file is revoked unless one of the following:</p>
<dl> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of a pathname exceeded 255 characters, or an entire path name exceeded 1024 characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named file or a component of the path name does not exist.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>path</var> argument points outside the process's allocated address space.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The implementation does not support the <code>revoke</code>() operation on the named file.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The caller is neither the owner of the file nor the super user.</dd>
</dl> <h2>SEE ALSO</h2>
<p>revoke(1), <a href="/docs/linux/man/2-close/">close</a>(2)</p> <h2>HISTORY</h2>
<p>The <code>revoke</code>() system call first appeared in 4.3BSD-Reno.</p> <h2>BUGS</h2>
<p>The non-blocking close method is only correctly implemented for terminal devices.</p>
