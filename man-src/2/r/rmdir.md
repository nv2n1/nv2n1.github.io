---

title: "rmdir(2)"
name: "rmdir"
section: "2"
letter: "r"
url: "/docs/linux/man/2-rmdir/"
description: "rmdir – delete a directory"
---

<p>rmdir – delete a directory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int rmdir(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p><b>rmdir</b>() deletes a directory, which must be empty.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Write access to the directory containing <i>path</i> was not allowed, or one of the directories in the path prefix of <i>path</i> did not allow search permission. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EBUSY</b></dt> 
<dd><i>path</i> is currently in use by the system or some process that prevents its removal. On Linux, this means <i>path</i> is currently used as a mount point or is the root directory of the calling process.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> points outside your accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>path</i> has <i>.</i> as last component.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many symbolic links were encountered in resolving <i>path</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>path</i> was too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A directory component in <i>path</i> does not exist or is a dangling symbolic link.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>path</i>, or a component used as a directory in <i>path</i>, is not, in fact, a directory.</dd> 
<dt><b>ENOTEMPTY</b></dt> 
<dd><i>path</i> contains entries other than <i>.</i> and <i>..</i>; or, <i>path</i> has <i>..</i> as its final component. POSIX.1 also allows <b>EEXIST</b> for this condition.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The directory containing <i>path</i> has the sticky bit (<b>S_ISVTX</b>) set and the process's effective user ID is neither the user ID of the file to be deleted nor that of the directory containing it, and the process is not privileged (Linux: does not have the <b>CAP_FOWNER</b> capability).</dd> 
<dt><b>EPERM</b></dt> 
<dd>The filesystem containing <i>path</i> does not support the removal of directories.</dd> 
<dt><b>EROFS</b></dt> 
<dd><i>path</i> refers to a directory on a read-only filesystem.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>BUGS</h2>
<p>Infelicities in the protocol underlying NFS can cause the unexpected disappearance of directories which are still being used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rm/">rm</a></b>(1), <b><a href="/docs/linux/man/1-rmdir/">rmdir</a></b>(1), <b><a href="/docs/linux/man/2-chdir/">chdir</a></b>(2), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2), <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2), <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2), <b><a href="/docs/linux/man/2-unlinkat/">unlinkat</a></b>(2)</p>
