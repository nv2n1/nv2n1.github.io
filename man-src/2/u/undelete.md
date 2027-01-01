---
title: "undelete(2)"
name: "undelete"
section: "2"
letter: "u"
url: "/docs/linux/man/2-undelete/"
description: "undelete – attempt to recover a deleted file"
---

<p><code>undelete</code> – attempt to recover a deleted file</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int
undelete(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>undelete</code>() system call attempts to recover the deleted file named by <var>path</var>. Currently, this works only when the named object is a whiteout in a union file system. The system call removes the whiteout causing any objects in a lower layer of the union stack to become visible once more.</p>
<p>Eventually, the <code>undelete</code>() functionality may be expanded to other file systems able to recover deleted files such as the log-structured file system.</p> <h2>RETURN VALUES</h2>
<p>The <code>undelete</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>undelete</code>() succeeds unless:</p>
<dl> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of a pathname exceeded 255 characters, or an entire path name exceeded 1023 characters.</dd> 
<dt>[<code>EEXIST</code>]</dt> 
<dd>The path does not reference a whiteout.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named whiteout does not exist.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Write permission is denied on the directory containing the name to be undeleted.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The directory containing the name is marked sticky, and the containing directory is not owned by the effective user ID.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The last component of the path is ‘<code>..</code>’.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while updating the directory entry.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd> 
<dt>[<code>EROFS</code>]</dt> 
<dd>The name resides on a read-only file system.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>path</var> argument points outside the process's allocated address space.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-unlink/">unlink</a>(2), mount_unionfs(8)</p> <h2>HISTORY</h2>
<p>The <code>undelete</code>() system call first appeared in 4.4BSD-Lite.</p>
