---
title: "FS_IOC_SETFLAGS(2)"
name: "fs_ioc_setflags"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fs_ioc_setflags/"
description: "FS_IOC_GETFLAGS, FS_IOC_SETFLAGS – ioctl() operations for inode flags"
---

<p>FS_IOC_GETFLAGS, FS_IOC_SETFLAGS – ioctl() operations for inode flags</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/fs.h&gt;  /* Definition of FS_* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, FS_IOC_GETFLAGS, int *attr);
int ioctl(int fd, FS_IOC_SETFLAGS, const int *attr);</code></pre><h2>DESCRIPTION</h2>
<p>Various Linux filesystems support the notion of <i>inode flags</i>—attributes that modify the semantics of files and directories. These flags can be retrieved and modified using two <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations:</p>

<pre>int attr;
fd = open(&quot;pathname&quot;, ...);
ioctl(fd, FS_IOC_GETFLAGS, &amp;attr);  /* Place current flags
                                       in 'attr' */
attr |= FS_NOATIME_FL;              /* Tweak returned bit mask */
ioctl(fd, FS_IOC_SETFLAGS, &amp;attr);  /* Update flags for inode
                                       referred to by 'fd' */
</pre><p>The <b><a href="/docs/linux/man/1-lsattr/">lsattr</a></b>(1) and <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1) shell commands provide interfaces to these two operations, allowing a user to view and modify the inode flags associated with a file.</p>
<p>The following flags are supported (shown along with the corresponding letter used to indicate the flag by <b><a href="/docs/linux/man/1-lsattr/">lsattr</a></b>(1) and <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1)):</p>
<dl> 
<dt><b>FS_APPEND_FL</b> 'a'</dt> 
<dd>The file can be opened only with the <b>O_APPEND</b> flag. If applied to a directory, forbids removing files from the directory (via <b>unlink</b>(), <b>rename</b>(), and the like). (This restriction applies even to the superuser.) Only a privileged process (<b>CAP_LINUX_IMMUTABLE</b>) can set or clear this attribute.</dd> 
<dt><b>FS_COMPR_FL</b> 'c'</dt> 
<dd>Store the file in a compressed format on disk. This flag is <i>not</i> supported by most of the mainstream filesystem implementations; one exception is <b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5).</dd> 
<dt><b>FS_DIRSYNC_FL</b> 'D' (since Linux 2.6.0)</dt> 
<dd>Write directory changes synchronously to disk. This flag provides semantics equivalent to the <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2) <b>MS_DIRSYNC</b> option, but on a per-directory basis. This flag can be applied only to directories.</dd> 
<dt><b>FS_IMMUTABLE_FL</b> 'i'</dt> 
<dd>The file is immutable: no changes are permitted to the file contents or metadata (permissions, timestamps, ownership, link count, and so on). (This restriction applies even to the superuser.) Only a privileged process (<b>CAP_LINUX_IMMUTABLE</b>) can set or clear this attribute.</dd> 
<dt><b>FS_JOURNAL_DATA_FL</b> 'j'</dt> 
<dd>Enable journaling of file data on <b><a href="/docs/linux/man/5-ext3/">ext3</a></b>(5) and <b><a href="/docs/linux/man/5-ext4/">ext4</a></b>(5) filesystems. On a filesystem that is journaling in <i>ordered</i> or <i>writeback</i> mode, a privileged (<b>CAP_SYS_RESOURCE</b>) process can set this flag to enable journaling of data updates on a per-file basis.</dd> 
<dt><b>FS_NOATIME_FL</b> 'A'</dt> 
<dd>Don't update the file last access time when the file is accessed. This can provide I/O performance benefits for applications that do not care about the accuracy of this timestamp. This flag provides functionality similar to the <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2) <b>MS_NOATIME</b> flag, but on a per-file basis.</dd> 
<dt><b>FS_NOCOW_FL</b> 'C' (since Linux 2.6.39)</dt> 
<dd>The file will not be subject to copy-on-write updates. This flag has an effect only on filesystems that support copy-on-write semantics, such as Btrfs. See <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1) and <b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5).</dd> 
<dt><b>FS_NODUMP_FL</b> 'd'</dt> 
<dd>Don't include this file in backups made using <b><a href="/docs/linux/man/8-dump/">dump</a></b>(8).</dd> 
<dt><b>FS_NOTAIL_FL</b> 't'</dt> 
<dd>This flag is supported only on Reiserfs. It disables the Reiserfs tail-packing feature, which tries to pack small files (and the final fragment of larger files) into the same disk block as the file metadata.</dd> 
<dt><b>FS_PROJINHERIT_FL</b> 'P' (since Linux 4.5)</dt> 
<dd>Inherit the quota project ID. Files and subdirectories will inherit the project ID of the directory. This flag can be applied only to directories.</dd> 
<dt><b>FS_SECRM_FL</b> 's'</dt> 
<dd>Mark the file for secure deletion. This feature is not implemented by any filesystem, since the task of securely erasing a file from a recording medium is surprisingly difficult.</dd> 
<dt><b>FS_SYNC_FL</b> 'S'</dt> 
<dd>Make file updates synchronous. For files, this makes all writes synchronous (as though all opens of the file were with the <b>O_SYNC</b> flag). For directories, this has the same effect as the <b>FS_DIRSYNC_FL</b> flag.</dd> 
<dt><b>FS_TOPDIR_FL</b> 'T'</dt> 
<dd>Mark a directory for special treatment under the Orlov block-allocation strategy. See <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1) for details. This flag can be applied only to directories and has an effect only for ext2, ext3, and ext4.</dd> 
<dt><b>FS_UNRM_FL</b> 'u'</dt> 
<dd>Allow the file to be undeleted if it is deleted. This feature is not implemented by any filesystem, since it is possible to implement file-recovery mechanisms outside the kernel.</dd>
</dl>
<p>In most cases, when any of the above flags is set on a directory, the flag is inherited by files and subdirectories created inside that directory. Exceptions include <b>FS_TOPDIR_FL</b>, which is not inheritable, and <b>FS_DIRSYNC_FL</b>, which is inherited only by subdirectories.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>NOTES</h2>
<p>In order to change the inode flags of a file using the <b>FS_IOC_SETFLAGS</b> operation, the effective user ID of the caller must match the owner of the file, or the caller must have the <b>CAP_FOWNER</b> capability.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1), <b><a href="/docs/linux/man/1-lsattr/">lsattr</a></b>(1), <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2), <b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5), <b><a href="/docs/linux/man/5-ext4/">ext4</a></b>(5), <b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5), <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
