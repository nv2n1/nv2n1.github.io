---
title: "fpathconf(2)"
name: "fpathconf"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fpathconf/"
description: "pathconf, lpathconf, fpathconf – get configurable pathname variables"
---

<p><code>pathconf</code>, <code>lpathconf</code>, <code>fpathconf</code> – get configurable pathname variables</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
long
pathconf(const char *path, int name);
long
lpathconf(const char *path, int name);
long
fpathconf(int fd, int name);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pathconf</code>(), <code>lpathconf</code>() and <code>fpathconf</code>() system calls provide a method for applications to determine the current value of a configurable system limit or option variable associated with a pathname or file descriptor.</p>
<p>For <code>pathconf</code>() and <code>lpathconf</code>(), the <var>path</var> argument is the name of a file or directory. For <code>fpathconf</code>(), the <var>fd</var> argument is an open file descriptor. The <var>name</var> argument specifies the system variable to be queried. Symbolic constants for each name value are found in the include file <code>&lt;unistd.h&gt;</code>.</p>
<p>The <code>lpathconf</code>() system call is like <code>pathconf</code>() except in the case where the named file is a symbolic link, in which case <code>lpathconf</code>() returns information about the link, while <code>pathconf</code>() returns information about the file the link references.</p>
<p>The available values are as follows:</p>
<dl> 
<dt><code>_PC_LINK_MAX</code></dt> 
<dd>The maximum file link count.</dd> 
<dt><code>_PC_MAX_CANON</code></dt> 
<dd>The maximum number of bytes in terminal canonical input line.</dd> 
<dt><code>_PC_MAX_INPUT</code></dt> 
<dd>The minimum maximum number of bytes for which space is available in a terminal input queue.</dd> 
<dt><code>_PC_NAME_MAX</code></dt> 
<dd>The maximum number of bytes in a file name.</dd> 
<dt><code>_PC_PATH_MAX</code></dt> 
<dd>The maximum number of bytes in a pathname.</dd> 
<dt><code>_PC_PIPE_BUF</code></dt> 
<dd>The maximum number of bytes which will be written atomically to a pipe.</dd> 
<dt><code>_PC_CHOWN_RESTRICTED</code></dt> 
<dd>Return 1 if appropriate privilege is required for the <a href="/docs/linux/man/2-chown/">chown</a>(2) system call, otherwise 0. IEEE Std 1003.1-2001 (“POSIX.1”) requires appropriate privilege in all cases, but this behavior was optional in prior editions of the standard.</dd> 
<dt><code>_PC_NO_TRUNC</code></dt> 
<dd>Return greater than zero if attempts to use pathname components longer than {<code>NAME_MAX</code>} will result in an [<code>ENAMETOOLONG</code>] error; otherwise, such components will be truncated to {<code>NAME_MAX</code>}. IEEE Std 1003.1-2001 (“POSIX.1”) requires the error in all cases, but this behavior was optional in prior editions of the standard, and some non-POSIX-compliant file systems do not support this behavior.</dd> 
<dt><code>_PC_VDISABLE</code></dt> 
<dd>Returns the terminal character disabling value.</dd> 
<dt><code>_PC_ASYNC_IO</code></dt> 
<dd>Return 1 if asynchronous I/O is supported, otherwise 0.</dd> 
<dt><code>_PC_PRIO_IO</code></dt> 
<dd>Returns 1 if prioritised I/O is supported for this file, otherwise 0.</dd> 
<dt><code>_PC_SYNC_IO</code></dt> 
<dd>Returns 1 if synchronised I/O is supported for this file, otherwise 0.</dd> 
<dt><code>_PC_ALLOC_SIZE_MIN</code></dt> 
<dd>Minimum number of bytes of storage allocated for any portion of a file.</dd> 
<dt><code>_PC_FILESIZEBITS</code></dt> 
<dd>Number of bits needed to represent the maximum file size.</dd> 
<dt><code>_PC_REC_INCR_XFER_SIZE</code></dt> 
<dd>Recommended increment for file transfer sizes between <code>_PC_REC_MIN_XFER_SIZE</code> and <code>_PC_REC_MAX_XFER_SIZE</code>.</dd> 
<dt><code>_PC_REC_MAX_XFER_SIZE</code></dt> 
<dd>Maximum recommended file transfer size.</dd> 
<dt><code>_PC_REC_MIN_XFER_SIZE</code></dt> 
<dd>Minimum recommended file transfer size.</dd> 
<dt><code>_PC_REC_XFER_ALIGN</code></dt> 
<dd>Recommended file transfer buffer alignment.</dd> 
<dt><code>_PC_SYMLINK_MAX</code></dt> 
<dd>Maximum number of bytes in a symbolic link.</dd> 
<dt><code>_PC_ACL_EXTENDED</code></dt> 
<dd>Returns 1 if an Access Control List (ACL) can be set on the specified file, otherwise 0.</dd> 
<dt><code>_PC_ACL_NFS4</code></dt> 
<dd>Returns 1 if an NFSv4 ACLs can be set on the specified file, otherwise 0.</dd> 
<dt><code>_PC_ACL_PATH_MAX</code></dt> 
<dd>Maximum number of ACL entries per file.</dd> 
<dt><code>_PC_CAP_PRESENT</code></dt> 
<dd>Returns 1 if a capability state can be set on the specified file, otherwise 0.</dd> 
<dt><code>_PC_INF_PRESENT</code></dt> 
<dd>Returns 1 if an information label can be set on the specified file, otherwise 0.</dd> 
<dt><code>_PC_MAC_PRESENT</code></dt> 
<dd>Returns 1 if a Mandatory Access Control (MAC) label can be set on the specified file, otherwise 0.</dd> 
<dt><code>_PC_MIN_HOLE_SIZE</code></dt> 
<dd>If a file system supports the reporting of holes (see <a href="/docs/linux/man/2-lseek/">lseek</a>(2)), <code>pathconf</code>() and <code>fpathconf</code>() return a positive number that represents the minimum hole size returned in bytes. The offsets of holes returned will be aligned to this same value. A special value of 1 is returned if the file system does not specify the minimum hole size but still reports holes.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>If the call to <code>pathconf</code>() or <code>fpathconf</code>() is not successful, -1 is returned and <var>errno</var> is set appropriately. Otherwise, if the variable is associated with functionality that does not have a limit in the system, -1 is returned and <var>errno</var> is not modified. Otherwise, the current variable value is returned.</p> <h2>ERRORS</h2>
<p>If any of the following conditions occur, the <code>pathconf</code>() and <code>fpathconf</code>() system calls shall return -1 and set <var>errno</var> to the corresponding value.</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The value of the <var>name</var> argument is invalid.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The implementation does not support an association of the variable name with the associated file.</dd>
</dl>
<p>The <code>pathconf</code>() system call will fail if:</p>
<dl> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of a pathname exceeded {<code>NAME_MAX</code>} characters (but see <code>_PC_NO_TRUNC</code> above), or an entire path name exceeded {<code>PATH_MAX</code>} characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named file does not exist.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd>
</dl>
<p>The <code>fpathconf</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The <var>fd</var> argument is not a valid open file descriptor.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-lseek/">lseek</a>(2), sysctl(3)</p> <h2>HISTORY</h2>
<p>The <code>pathconf</code>() and <code>fpathconf</code>() system calls first appeared in 4.4BSD. The <code>lpathconf</code>() system call first appeared in FreeBSD 8.0.</p>
