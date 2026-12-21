---

title: "fstatvfs(3)"
name: "fstatvfs"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fstatvfs/"
description: "statvfs, fstatvfs – get filesystem statistics"
---

<p>statvfs, fstatvfs – get filesystem statistics</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/statvfs.h&gt;
int statvfs(const char *restrict path, struct statvfs *restrict buf);
int fstatvfs(int fd, struct statvfs *buf);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>statvfs</b>() returns information about a mounted filesystem. <i>path</i> is the pathname of any file within the mounted filesystem. <i>buf</i> is a pointer to a <i>statvfs</i> structure defined approximately as follows:</p>

<pre>struct statvfs {
    unsigned long  f_bsize;    /* Filesystem block size */
    unsigned long  f_frsize;   /* Fragment size */
    fsblkcnt_t     f_blocks;   /* Size of fs in f_frsize units */
    fsblkcnt_t     f_bfree;    /* Number of free blocks */
    fsblkcnt_t     f_bavail;   /* Number of free blocks for
                                  unprivileged users */
    fsfilcnt_t     f_files;    /* Number of inodes */
    fsfilcnt_t     f_ffree;    /* Number of free inodes */
    fsfilcnt_t     f_favail;   /* Number of free inodes for
                                  unprivileged users */
    unsigned long  f_fsid;     /* Filesystem ID */
    unsigned long  f_flag;     /* Mount flags */
    unsigned long  f_namemax;  /* Maximum filename length */
};
</pre><p>Here the types <i>fsblkcnt_t</i> and <i>fsfilcnt_t</i> are defined in <i>&lt;sys/types.h&gt;</i>. Both used to be <i>unsigned long</i>.</p>
<p>The field <i>f_flag</i> is a bit mask indicating various options that were employed when mounting this filesystem. It contains zero or more of the following flags:</p>
<dl> 
<dt><b>ST_MANDLOCK</b></dt> 
<dd>Mandatory locking is permitted on the filesystem (see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)).</dd> 
<dt><b>ST_NOATIME</b></dt> 
<dd>Do not update access times; see <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2).</dd> 
<dt><b>ST_NODEV</b></dt> 
<dd>Disallow access to device special files on this filesystem.</dd> 
<dt><b>ST_NODIRATIME</b></dt> 
<dd>Do not update directory access times; see <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2).</dd> 
<dt><b>ST_NOEXEC</b></dt> 
<dd>Execution of programs is disallowed on this filesystem.</dd> 
<dt><b>ST_NOSUID</b></dt> 
<dd>The set-user-ID and set-group-ID bits are ignored by <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3) for executable files on this filesystem</dd> 
<dt><b>ST_RDONLY</b></dt> 
<dd>This filesystem is mounted read-only.</dd> 
<dt><b>ST_RELATIME</b></dt> 
<dd>Update atime relative to mtime/ctime; see <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2).</dd> 
<dt><b>ST_SYNCHRONOUS</b></dt> 
<dd>Writes are synched to the filesystem immediately (see the description of <b>O_SYNC</b> in <b><a href="/docs/linux/man/2-open/">open</a></b>(2)).</dd>
</dl>
<p>It is unspecified whether all members of the returned struct have meaningful values on all filesystems.</p>
<p><b>fstatvfs</b>() returns the same information about an open file referenced by descriptor <i>fd</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>(<b>statvfs</b>()) Search permission is denied for a component of the path prefix of <i>path</i>. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EBADF</b></dt> 
<dd>(<b>fstatvfs</b>()) <i>fd</i> is not a valid open file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>Buf</i> or <i>path</i> points to an invalid address.</dd> 
<dt><b>EINTR</b></dt> 
<dd>This call was interrupted by a signal; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from the filesystem.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>(<b>statvfs</b>()) Too many symbolic links were encountered in translating <i>path</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>(<b>statvfs</b>()) <i>path</i> is too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>(<b>statvfs</b>()) The file referred to by <i>path</i> does not exist.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>The filesystem does not support this call.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>(<b>statvfs</b>()) A component of the path prefix of <i>path</i> is not a directory.</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd>Some values were too large to be represented in the returned struct.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>statvfs (), fstatvfs ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>Only the <b>ST_NOSUID</b> and <b>ST_RDONLY</b> flags of the <i>f_flag</i> field are specified in POSIX.1. To obtain definitions of the remaining flags, one must define <b>_GNU_SOURCE</b>.</p> <h2>NOTES</h2>
<p>The Linux kernel has system calls <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2) and <b><a href="/docs/linux/man/2-fstatfs/">fstatfs</a></b>(2) to support this library call.</p>
<p>The glibc implementations of</p>

<pre>pathconf(path, _PC_REC_XFER_ALIGN);
pathconf(path, _PC_ALLOC_SIZE_MIN);
pathconf(path, _PC_REC_MIN_XFER_SIZE);
</pre><p>respectively use the <i>f_frsize</i>, <i>f_frsize</i>, and <i>f_bsize</i> fields returned by a call to <b>statvfs</b>() with the argument <i>path</i>.</p>
<p>Under Linux, <i>f_favail</i> is always the same as <i>f_ffree</i>, and there's no way for a filesystem to report otherwise. This is not an issue, since no filesystems with an inode root reservation exist.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<p>Before glibc 2.13, <b>statvfs</b>() populated the bits of the <i>f_flag</i> field by scanning the mount options shown in <i>/proc/mounts</i>. However, starting with Linux 2.6.36, the underlying <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2) system call provides the necessary information via the <i>f_flags</i> field, and since glibc 2.13, the <b>statvfs</b>() function will use information from that field rather than scanning <i>/proc/mounts</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2)</p>
