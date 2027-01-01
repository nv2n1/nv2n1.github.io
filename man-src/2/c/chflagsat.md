---
title: "chflagsat(2)"
name: "chflagsat"
section: "2"
letter: "c"
url: "/docs/linux/man/2-chflagsat/"
description: "chflags, lchflags, fchflags, chflagsat – set file flags"
---

<p><code>chflags</code>, <code>lchflags</code>, <code>fchflags</code>, <code>chflagsat</code> – set file flags</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
#include &lt;unistd.h&gt;
int
chflags(const char *path, unsigned long flags);
int
lchflags(const char *path, unsigned long flags);
int
fchflags(int fd, unsigned long flags);
int
chflagsat(int fd, const char *path, unsigned long flags, int atflag);</code></pre><h2>DESCRIPTION</h2>
<p>The file whose name is given by <var>path</var> or referenced by the descriptor <var>fd</var> has its flags changed to <var>flags</var>.</p>
<p>The <code>lchflags</code>() system call is like <code>chflags</code>() except in the case where the named file is a symbolic link, in which case <code>lchflags</code>() will change the flags of the link itself, rather than the file it points to.</p>
<p>The <code>chflagsat</code>() is equivalent to either <code>chflags</code>() or <code>lchflags</code>() depending on the <var>atflag</var> except in the case where <var>path</var> specifies a relative path. In this case the file to be changed is determined relative to the directory associated with the file descriptor <var>fd</var> instead of the current working directory. The values for the <var>atflag</var> are constructed by a bitwise-inclusive OR of flags from the following list, defined in <code>&lt;fcntl.h&gt;</code>:</p>
<dl> 
<dt><code>AT_SYMLINK_NOFOLLOW</code></dt> 
<dd>If <var>path</var> names a symbolic link, then the flags of the symbolic link are changed.</dd>
</dl>
<p>If <code>chflagsat</code>() is passed the special value <code>AT_FDCWD</code> in the <var>fd</var> parameter, the current working directory is used. If also <var>atflag</var> is zero, the behavior is identical to a call to <code>chflags</code>().</p>
<p>The flags specified are formed by <i>or</i>'ing the following values</p>
 <dl> 
<dt><code>SF_APPEND</code></dt> 
<dd>The file may only be appended to.</dd> 
<dt><code>SF_ARCHIVED</code></dt> 
<dd>The file has been archived. This flag means the opposite of the DOS, Windows and CIFS FILE_ATTRIBUTE_ARCHIVE attribute. This flag has been deprecated, and may be removed in a future release.</dd> 
<dt><code>SF_IMMUTABLE</code></dt> 
<dd>The file may not be changed.</dd> 
<dt><code>SF_NOUNLINK</code></dt> 
<dd>The file may not be renamed or deleted.</dd> 
<dt><code>SF_SNAPSHOT</code></dt> 
<dd>The file is a snapshot file.</dd> 
<dt><code>UF_APPEND</code></dt> 
<dd>The file may only be appended to.</dd> 
<dt><code>UF_ARCHIVE</code></dt> 
<dd>The file needs to be archived. This flag has the same meaning as the DOS, Windows and CIFS FILE_ATTRIBUTE_ARCHIVE attribute. Filesystems in FreeBSD may or may not have special handling for this flag. For instance, ZFS tracks changes to files and will set this bit when a file is updated. UFS only stores the flag, and relies on the application to change it when needed.</dd> 
<dt><code>UF_HIDDEN</code></dt> 
<dd>The file may be hidden from directory listings at the application's discretion. The file has the DOS, Windows and CIFS FILE_ATTRIBUTE_HIDDEN attribute.</dd> 
<dt><code>UF_IMMUTABLE</code></dt> 
<dd>The file may not be changed.</dd> 
<dt><code>UF_NODUMP</code></dt> 
<dd>Do not dump the file.</dd> 
<dt><code>UF_NOUNLINK</code></dt> 
<dd>The file may not be renamed or deleted.</dd> 
<dt><code>UF_OFFLINE</code></dt> 
<dd>The file is offline, or has the Windows and CIFS FILE_ATTRIBUTE_OFFLINE attribute. Filesystems in FreeBSD store and display this flag, but do not provide any special handling when it is set.</dd> 
<dt><code>UF_OPAQUE</code></dt> 
<dd>The directory is opaque when viewed through a union stack.</dd> 
<dt><code>UF_READONLY</code></dt> 
<dd>The file is read only, and may not be written or appended. Filesystems may use this flag to maintain compatibility with the DOS, Windows and CIFS FILE_ATTRIBUTE_READONLY attribute.</dd> 
<dt><code>UF_REPARSE</code></dt> 
<dd>The file contains a Windows reparse point and has the Windows and CIFS FILE_ATTRIBUTE_REPARSE_POINT attribute.</dd> 
<dt><code>UF_SPARSE</code></dt> 
<dd>The file has the Windows FILE_ATTRIBUTE_SPARSE_FILE attribute. This may also be used by a filesystem to indicate a sparse file.</dd> 
<dt><code>UF_SYSTEM</code></dt> 
<dd>The file has the DOS, Windows and CIFS FILE_ATTRIBUTE_SYSTEM attribute. Filesystems in FreeBSD may store and display this flag, but do not provide any special handling when it is set.</dd>
</dl> <p>If one of <code>SF_IMMUTABLE</code>, <code>SF_APPEND</code>, or <code>SF_NOUNLINK</code> is set a non-super-user cannot change any flags and even the super-user can change flags only if securelevel is 0. (See <a href="/docs/linux/man/8-init/">init</a>(8) for details.)</p>
<p>The <code>UF_IMMUTABLE</code>, <code>UF_APPEND</code>, <code>UF_NOUNLINK</code>, <code>UF_NODUMP</code>, and <code>UF_OPAQUE</code> flags may be set or unset by either the owner of a file or the super-user.</p>
<p>The <code>SF_IMMUTABLE</code>, <code>SF_APPEND</code>, <code>SF_NOUNLINK</code>, and <code>SF_ARCHIVED</code> flags may only be set or unset by the super-user. Attempts to toggle these flags by non-super-users are rejected. These flags may be set at any time, but normally may only be unset when the system is in single-user mode. (See <a href="/docs/linux/man/8-init/">init</a>(8) for details.)</p>
<p>The implementation of all flags is filesystem-dependent. See the description of the <code>UF_ARCHIVE</code> flag above for one example of the differences in behavior. Care should be exercised when writing applications to account for support or lack of support of these flags in various filesystems.</p>
<p>The <code>SF_SNAPSHOT</code> flag is maintained by the system and cannot be toggled.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>chflags</code>() system call will fail if:</p>
<dl> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of a pathname exceeded 255 characters, or an entire path name exceeded 1023 characters.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The named file does not exist.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>Search permission is denied for a component of the path prefix.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating the pathname.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The effective user ID does not match the owner of the file and the effective user ID is not the super-user.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>One of <code>SF_IMMUTABLE</code>, <code>SF_APPEND</code>, or <code>SF_NOUNLINK</code> is set and the user is either not the super-user or securelevel is greater than 0.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>A non-super-user attempted to toggle one of <code>SF_ARCHIVED</code>, <code>SF_IMMUTABLE</code>, <code>SF_APPEND</code>, or <code>SF_NOUNLINK</code>.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>An attempt was made to toggle the <code>SF_SNAPSHOT</code> flag.</dd> 
<dt>[<code>EROFS</code>]</dt> 
<dd>The named file resides on a read-only file system.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>path</var> argument points outside the process's allocated address space.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd> 
<dt>[<code>EOPNOTSUPP</code>]</dt> 
<dd>The underlying file system does not support file flags, or does not support all of the flags set in <var>flags</var>.</dd>
</dl>
<p>The <code>fchflags</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The descriptor is not valid.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The <var>fd</var> argument refers to a socket, not to a file.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The effective user ID does not match the owner of the file and the effective user ID is not the super-user.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>One of <code>SF_IMMUTABLE</code>, <code>SF_APPEND</code>, or <code>SF_NOUNLINK</code> is set and the user is either not the super-user or securelevel is greater than 0.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>A non-super-user attempted to toggle one of <code>SF_ARCHIVED</code>, <code>SF_IMMUTABLE</code>, <code>SF_APPEND</code>, or <code>SF_NOUNLINK</code>.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>An attempt was made to toggle the <code>SF_SNAPSHOT</code> flag.</dd> 
<dt>[<code>EROFS</code>]</dt> 
<dd>The file resides on a read-only file system.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>Corrupted data was detected while reading from the file system.</dd> 
<dt>[<code>EOPNOTSUPP</code>]</dt> 
<dd>The underlying file system does not support file flags, or does not support all of the flags set in <var>flags</var>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>chflags(1), fflagstostr(3), strtofflags(3), <a href="/docs/linux/man/8-init/">init</a>(8), mount_unionfs(8)</p> <h2>HISTORY</h2>
<p>The <code>chflags</code>() and <code>fchflags</code>() system calls first appeared in 4.4BSD. The <code>lchflags</code>() system call first appeared in FreeBSD 5.0. The <code>chflagsat</code>() system call first appeared in FreeBSD 10.0.</p>
