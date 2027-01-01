---
title: "unmount(2)"
name: "unmount"
section: "2"
letter: "u"
url: "/docs/linux/man/2-unmount/"
description: "mount, nmount, unmount – mount or dismount a file system"
---

<p><code>mount</code>, <code>nmount</code>, <code>unmount</code> – mount or dismount a file system</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/mount.h&gt;
int
mount(const char *type, const char *dir, int flags, void *data);
int
unmount(const char *dir, int flags);
#include &lt;sys/uio.h&gt;
int
nmount(struct iovec *iov, u_int niov, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mount</code>() system call grafts a file system object onto the system file tree at the point <var>dir</var>. The argument <var>data</var> describes the file system object to be mounted. The argument <var>type</var> tells the kernel how to interpret <var>data</var> (See <var>type</var> below). The contents of the file system become available through the new mount point <var>dir</var>. Any files in <var>dir</var> at the time of a successful mount are swept under the carpet so to speak, and are unavailable until the file system is unmounted.</p>
<p>The <code>nmount</code>() system call behaves similarly to <code>mount</code>(), except that the mount options (file system type name, device to mount, mount-point name, etc.) are passed as an array of name-value pairs in the array <var>iov</var>, containing <var>niov</var> elements. The following options are required by all file systems:</p>
<table> <tr> <td><code>fstype</code></td> <td>file system type name (e.g., “<code>procfs</code>”)</td> </tr> <tr> <td><code>fspath</code></td> <td>mount point pathname (e.g., “<code>/proc</code>”)</td> </tr>
</table>
<p>Depending on the file system type, other options may be recognized or required; for example, most disk-based file systems require a “<code>from</code>” option containing the pathname of a special device in addition to the options listed above.</p>
<p>By default only the super-user may call the <code>mount</code>() system call. This restriction can be removed by setting the <var>vfs.usermount</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable to a non-zero value; see the BUGS section for more information.</p>
<p>The following <var>flags</var> may be specified to suppress default semantics which affect file system access.</p>
<dl> 
<dt><code>MNT_RDONLY</code></dt> 
<dd>The file system should be treated as read-only; even the super-user may not write on it. Specifying MNT_UPDATE without this option will upgrade a read-only file system to read/write.</dd> 
<dt><code>MNT_NOEXEC</code></dt> 
<dd>Do not allow files to be executed from the file system.</dd> 
<dt><code>MNT_NOSUID</code></dt> 
<dd>Do not honor setuid or setgid bits on files when executing them. This flag is set automatically when the caller is not the super-user.</dd> 
<dt><code>MNT_NOATIME</code></dt> 
<dd>Disable update of file access times.</dd> 
<dt><code>MNT_SNAPSHOT</code></dt> 
<dd>Create a snapshot of the file system. This is currently only supported on UFS2 file systems, see mksnap_ffs(8) for more information.</dd> 
<dt><code>MNT_SUIDDIR</code></dt> 
<dd>Directories with the SUID bit set chown new files to their own owner. This flag requires the SUIDDIR option to have been compiled into the kernel to have any effect. See the <a href="/docs/linux/man/8-mount/">mount</a>(8) and <a href="/docs/linux/man/2-chmod/">chmod</a>(2) pages for more information.</dd> 
<dt><code>MNT_SYNCHRONOUS</code></dt> 
<dd>All I/O to the file system should be done synchronously.</dd> 
<dt><code>MNT_ASYNC</code></dt> 
<dd>All I/O to the file system should be done asynchronously.</dd> 
<dt><code>MNT_FORCE</code></dt> 
<dd>Force a read-write mount even if the file system appears to be unclean. Dangerous. Together with <code>MNT_UPDATE</code> and <code>MNT_RDONLY</code>, specify that the file system is to be forcibly downgraded to a read-only mount even if some files are open for writing.</dd> 
<dt><code>MNT_NOCLUSTERR</code></dt> 
<dd>Disable read clustering.</dd> 
<dt><code>MNT_NOCLUSTERW</code></dt> 
<dd>Disable write clustering.</dd>
</dl>
<p>The flag <code>MNT_UPDATE</code> indicates that the mount command is being applied to an already mounted file system. This allows the mount flags to be changed without requiring that the file system be unmounted and remounted. Some file systems may not allow all flags to be changed. For example, many file systems will not allow a change from read-write to read-only.</p>
<p>The flag <code>MNT_RELOAD</code> causes the vfs subsystem to update its data structures pertaining to the specified already mounted file system.</p>
<p>The <var>type</var> argument names the file system. The types of file systems known to the system can be obtained with lsvfs(1).</p>
<p>The <var>data</var> argument is a pointer to a structure that contains the type specific arguments to mount. The format for these argument structures is described in the manual page for each file system. By convention file system manual pages are named by prefixing ``mount_'' to the name of the file system as returned by lsvfs(1). Thus the NFS file system is described by the mount_nfs(8) manual page. It should be noted that a manual page for default file systems, known as UFS and UFS2, does not exist.</p>
<p>The <code>unmount</code>() system call disassociates the file system from the specified mount point <var>dir</var>.</p>
<p>The <var>flags</var> argument may include <code>MNT_FORCE</code> to specify that the file system should be forcibly unmounted even if files are still active. Active special devices continue to work, but any further accesses to any other active files result in errors even if the file system is later remounted.</p>
<p>If the <code>MNT_BYFSID</code> flag is specified, <var>dir</var> should instead be a file system ID encoded as “<code>FSID</code>:<var>val0</var>:<var>val1</var>”, where <var>val0</var> and <var>val1</var> are the contents of the <var>fsid_t</var> <var>val[]</var> array in decimal. The file system that has the specified file system ID will be unmounted.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the value 0 is returned; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>mount</code>() and <code>nmount</code>() system calls will fail when one of the following occurs:</p>
<dl> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The caller is neither the super-user nor the owner of <var>dir</var>.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A component of a pathname exceeded 255 characters, or the entire length of a path name exceeded 1023 characters.</dd> 
<dt>[<code>ELOOP</code>]</dt> 
<dd>Too many symbolic links were encountered in translating a pathname.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>A component of <var>dir</var> does not exist.</dd> 
<dt>[<code>ENOTDIR</code>]</dt> 
<dd>A component of <var>name</var> is not a directory, or a path prefix of <var>special</var> is not a directory.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>Another process currently holds a reference to <var>dir</var>.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>dir</var> argument points outside the process's allocated address space.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading data from <var>special</var>.</dd> 
<dt>[<code>EINTEGRITY</code>]</dt> 
<dd>The backing store for <var>special</var> detected corrupted data while reading.</dd>
</dl>
<p>The following errors can occur for a <i>ufs</i> file system mount:</p>
<dl> 
<dt>[<code>ENODEV</code>]</dt> 
<dd>A component of ufs_args <var>fspec</var> does not exist.</dd> 
<dt>[<code>ENOTBLK</code>]</dt> 
<dd>The <var>fspec</var> argument is not a block device.</dd> 
<dt>[<code>ENXIO</code>]</dt> 
<dd>The major device number of <var>fspec</var> is out of range (this indicates no device driver exists for the associated hardware).</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd><var>fspec</var> is already mounted.</dd> 
<dt>[<code>EMFILE</code>]</dt> 
<dd>No space remains in the mount table.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The super block for the file system had a bad magic number or an out of range block size.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>Not enough memory was available to read the cylinder group information for the file system.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while reading the super block or cylinder group information.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>fspec</var> argument points outside the process's allocated address space.</dd>
</dl>
<p>The following errors can occur for a <i>nfs</i> file system mount:</p>
<dl> 
<dt>[<code>ETIMEDOUT</code>]</dt> 
<dd><i>Nfs</i> timed out trying to contact the server.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>Some part of the information described by nfs_args points outside the process's allocated address space.</dd>
</dl>
<p>The <code>unmount</code>() system call may fail with one of the following errors:</p>
<dl> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The caller is neither the super-user nor the user who issued the corresponding <code>mount</code>() call.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>The length of the path name exceeded 1023 characters.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The requested directory is not in the mount table.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The file system ID specified using <code>MNT_BYFSID</code> was not found in the mount table.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The file system ID specified using <code>MNT_BYFSID</code> could not be decoded.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The specified file system is the root file system.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>A process is holding a reference to a file located on the file system.</dd> 
<dt>[<code>EIO</code>]</dt> 
<dd>An I/O error occurred while writing cached file system information.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The <var>dir</var> argument points outside the process's allocated address space.</dd>
</dl> <h2>SEE ALSO</h2>
<p>lsvfs(1), mksnap_ffs(8), <a href="/docs/linux/man/8-mount/">mount</a>(8), <a href="/docs/linux/man/8-umount/">umount</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>mount</code>() and <code>unmount</code>() functions appeared in Version 1 AT&amp;T UNIX. The <code>nmount</code>() system call first appeared in FreeBSD 5.0.</p> <h2>BUGS</h2>
<p>Some of the error codes need translation to more obvious messages.</p>
<p>Allowing untrusted users to mount arbitrary media, e.g. by enabling <var>vfs.usermount</var>, should not be considered safe. Most file systems in FreeBSD were not built to safeguard against malicious devices.</p>
