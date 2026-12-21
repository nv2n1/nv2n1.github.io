---

title: "mount(2)"
name: "mount"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mount/"
description: "mount – mount filesystem"
---

<p>mount – mount filesystem</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mount.h&gt;
int mount(const char *source, const char *target,
          const char *filesystemtype, unsigned long mountflags,
          const void *_Nullable data);</code></pre><h2>DESCRIPTION</h2>
<p><b>mount</b>() attaches the filesystem specified by <i>source</i> (which is often a pathname referring to a device, but can also be the pathname of a directory or file, or a dummy string) to the location (a directory or file) specified by the pathname in <i>target</i>.</p>
<p>Appropriate privilege (Linux: the <b>CAP_SYS_ADMIN</b> capability) is required to mount filesystems.</p>
<p>Values for the <i>filesystemtype</i> argument supported by the kernel are listed in <i>/proc/filesystems</i> (e.g., &quot;btrfs&quot;, &quot;ext4&quot;, &quot;jfs&quot;, &quot;xfs&quot;, &quot;vfat&quot;, &quot;fuse&quot;, &quot;tmpfs&quot;, &quot;cgroup&quot;, &quot;proc&quot;, &quot;mqueue&quot;, &quot;nfs&quot;, &quot;cifs&quot;, &quot;iso9660&quot;). Further types may become available when the appropriate modules are loaded.</p>
<p>The <i>data</i> argument is interpreted by the different filesystems. Typically it is a string of comma-separated options understood by this filesystem. See <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) for details of the options available for each filesystem type. This argument may be specified as NULL, if there are no options.</p>
<p>A call to <b>mount</b>() performs one of a number of general types of operation, depending on the bits specified in <i>mountflags</i>. The choice of which operation to perform is determined by testing the bits set in <i>mountflags</i>, with the tests being conducted in the order listed here:</p>
<dl> 
<dt>•</dt> 
<dd>Remount an existing mount: <i>mountflags</i> includes <b>MS_REMOUNT</b>.</dd> 
<dt>•</dt> 
<dd>Create a bind mount: <i>mountflags</i> includes <b>MS_BIND</b>.</dd> 
<dt>•</dt> 
<dd>Change the propagation type of an existing mount: <i>mountflags</i> includes one of <b>MS_SHARED</b>, <b>MS_PRIVATE</b>, <b>MS_SLAVE</b>, or <b>MS_UNBINDABLE</b>.</dd> 
<dt>•</dt> 
<dd>Move an existing mount to a new location: <i>mountflags</i> includes <b>MS_MOVE</b>.</dd> 
<dt>•</dt> 
<dd>Create a new mount: <i>mountflags</i> includes none of the above flags.</dd>
</dl>
<p>Each of these operations is detailed later in this page. Further flags may be specified in <i>mountflags</i> to modify the behavior of <b>mount</b>(), as described below.</p> <h3>Additional mount flags</h3>
<p>The list below describes the additional flags that can be specified in <i>mountflags</i>. Note that some operation types ignore some or all of these flags, as described later in this page.</p>
<dl> 
<dt><b>MS_DIRSYNC</b> (since Linux 2.5.19)</dt> 
<dd>Make directory changes on this filesystem synchronous. (This property can be obtained for individual directories or subtrees using <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1).)</dd> 
<dt><b>MS_LAZYTIME</b> (since Linux 4.0)</dt> 
<dd>Reduce on-disk updates of inode timestamps (atime, mtime, ctime) by maintaining these changes only in memory. The on-disk timestamps are updated only when:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>the inode needs to be updated for some change unrelated to file timestamps;</dd> 
<dt>•</dt> 
<dd>the application employs <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2), <b><a href="/docs/linux/man/2-syncfs/">syncfs</a></b>(2), or <b><a href="/docs/linux/man/2-sync/">sync</a></b>(2);</dd> 
<dt>•</dt> 
<dd>an undeleted inode is evicted from memory; or</dd> 
<dt>•</dt> 
<dd>more than 24 hours have passed since the inode was written to disk.</dd>
<dd>This mount option significantly reduces writes needed to update the inode's timestamps, especially mtime and atime. However, in the event of a system crash, the atime and mtime fields on disk might be out of date by up to 24 hours.</dd> 
 
<dd>Examples of workloads where this option could be of significant benefit include frequent random writes to preallocated files, as well as cases where the <b>MS_STRICTATIME</b> mount option is also enabled. (The advantage of combining <b>MS_STRICTATIME</b> and <b>MS_LAZYTIME</b> is that <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) will return the correctly updated atime, but the atime updates will be flushed to disk only in the cases listed above.)</dd></dl>
<dl> 
<dt><b>MS_MANDLOCK</b></dt> 
<dd>Permit mandatory locking on files in this filesystem. (Mandatory locking must still be enabled on a per-file basis, as described in <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).) Since Linux 4.5, this mount option requires the <b>CAP_SYS_ADMIN</b> capability and a kernel configured with the <b>CONFIG_MANDATORY_FILE_LOCKING</b> option. Mandatory locking has been fully deprecated in Linux 5.15, so this flag should be considered deprecated.</dd> 
<dt><b>MS_NOATIME</b></dt> 
<dd>Do not update access times for (all types of) files on this filesystem.</dd> 
<dt><b>MS_NODEV</b></dt> 
<dd>Do not allow access to devices (special files) on this filesystem.</dd> 
<dt><b>MS_NODIRATIME</b></dt> 
<dd>Do not update access times for directories on this filesystem. This flag provides a subset of the functionality provided by <b>MS_NOATIME</b>; that is, <b>MS_NOATIME</b> implies <b>MS_NODIRATIME</b>.</dd> 
<dt><b>MS_NOEXEC</b></dt> 
<dd>Do not allow programs to be executed from this filesystem.</dd> 
<dt><b>MS_NOSUID</b></dt> 
<dd>Do not honor set-user-ID and set-group-ID bits or file capabilities when executing programs from this filesystem. In addition, SELinux domain transitions require the permission <i>nosuid_transition</i>, which in turn needs also the policy capability <i>nnp_nosuid_transition</i>.</dd> 
<dt><b>MS_RDONLY</b></dt> 
<dd>Mount filesystem read-only.</dd> 
<dt><b>MS_REC</b> (since Linux 2.4.11)</dt> 
<dd>Used in conjunction with <b>MS_BIND</b> to create a recursive bind mount, and in conjunction with the propagation type flags to recursively change the propagation type of all of the mounts in a subtree. See below for further details.</dd> 
<dt><b>MS_RELATIME</b> (since Linux 2.6.20)</dt> 
<dd>When a file on this filesystem is accessed, update the file's last access time (atime) only if the current value of atime is less than or equal to the file's last modification time (mtime) or last status change time (ctime). This option is useful for programs, such as <b><a href="/docs/linux/man/1-mutt/">mutt</a></b>(1), that need to know when a file has been read since it was last modified. Since Linux 2.6.30, the kernel defaults to the behavior provided by this flag (unless <b>MS_NOATIME</b> was specified), and the <b>MS_STRICTATIME</b> flag is required to obtain traditional semantics. In addition, since Linux 2.6.30, the file's last access time is always updated if it is more than 1 day old.</dd> 
<dt><b>MS_SILENT</b> (since Linux 2.6.17)</dt> 
<dd>Suppress the display of certain (<i>printk</i>()) warning messages in the kernel log. This flag supersedes the misnamed and obsolete <b>MS_VERBOSE</b> flag (available since Linux 2.4.12), which has the same meaning.</dd> 
<dt><b>MS_STRICTATIME</b> (since Linux 2.6.30)</dt> 
<dd>Always update the last access time (atime) when files on this filesystem are accessed. (This was the default behavior before Linux 2.6.30.) Specifying this flag overrides the effect of setting the <b>MS_NOATIME</b> and <b>MS_RELATIME</b> flags.</dd> 
<dt><b>MS_SYNCHRONOUS</b></dt> 
<dd>Make writes on this filesystem synchronous (as though the <b>O_SYNC</b> flag to <b><a href="/docs/linux/man/2-open/">open</a></b>(2) was specified for all file opens to this filesystem).</dd> 
<dt><b>MS_NOSYMFOLLOW</b> (since Linux 5.10)</dt> 
<dd>Do not follow symbolic links when resolving paths. Symbolic links can still be created, and <b><a href="/docs/linux/man/1-readlink/">readlink</a></b>(1), <b><a href="/docs/linux/man/2-readlink/">readlink</a></b>(2), <b><a href="/docs/linux/man/1-realpath/">realpath</a></b>(1), and <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3) all still work properly.</dd>
</dl>
<p>From Linux 2.4 onward, some of the above flags are settable on a per-mount basis, while others apply to the superblock of the mounted filesystem, meaning that all mounts of the same filesystem share those flags. (Previously, all of the flags were per-superblock.)</p>
<p>The per-mount-point flags are as follows:</p>
<dl> 
<dt>•</dt> 
<dd>Since Linux 2.4: <b>MS_NODEV</b>, <b>MS_NOEXEC</b>, and <b>MS_NOSUID</b> flags are settable on a per-mount-point basis.</dd> 
<dt>•</dt> 
<dd>Additionally, since Linux 2.6.16: <b>MS_NOATIME</b> and <b>MS_NODIRATIME</b>.</dd> 
<dt>•</dt> 
<dd>Additionally, since Linux 2.6.20: <b>MS_RELATIME</b>.</dd>
</dl>
<p>The following flags are per-superblock: <b>MS_DIRSYNC</b>, <b>MS_LAZYTIME</b>, <b>MS_MANDLOCK</b>, <b>MS_SILENT</b>, and <b>MS_SYNCHRONOUS</b>. The initial settings of these flags are determined on the first mount of the filesystem, and will be shared by all subsequent mounts of the same filesystem. Subsequently, the settings of the flags can be changed via a remount operation (see below). Such changes will be visible via all mounts associated with the filesystem.</p>
<p>Since Linux 2.6.16, <b>MS_RDONLY</b> can be set or cleared on a per-mount-point basis as well as on the underlying filesystem superblock. The mounted filesystem will be writable only if neither the filesystem nor the mount point are flagged as read-only.</p> <h3>Remounting an existing mount</h3>
<p>An existing mount may be remounted by specifying <b>MS_REMOUNT</b> in <i>mountflags</i>. This allows you to change the <i>mountflags</i> and <i>data</i> of an existing mount without having to unmount and remount the filesystem. <i>target</i> should be the same value specified in the initial <b>mount</b>() call.</p>
<p>The <i>source</i> and <i>filesystemtype</i> arguments are ignored.</p>
<p>The <i>mountflags</i> and <i>data</i> arguments should match the values used in the original <b>mount</b>() call, except for those parameters that are being deliberately changed.</p>
<p>The following <i>mountflags</i> can be changed: <b>MS_LAZYTIME</b>, <b>MS_MANDLOCK</b>, <b>MS_NOATIME</b>, <b>MS_NODEV</b>, <b>MS_NODIRATIME</b>, <b>MS_NOEXEC</b>, <b>MS_NOSUID</b>, <b>MS_RELATIME</b>, <b>MS_RDONLY</b>, <b>MS_STRICTATIME</b> (whose effect is to clear the <b>MS_NOATIME</b> and <b>MS_RELATIME</b> flags), and <b>MS_SYNCHRONOUS</b>. Attempts to change the setting of the <b>MS_DIRSYNC</b> and <b>MS_SILENT</b> flags during a remount are silently ignored. Note that changes to per-superblock flags are visible via all mounts of the associated filesystem (because the per-superblock flags are shared by all mounts).</p>
<p>Since Linux 3.17, if none of <b>MS_NOATIME</b>, <b>MS_NODIRATIME</b>, <b>MS_RELATIME</b>, or <b>MS_STRICTATIME</b> is specified in <i>mountflags</i>, then the remount operation preserves the existing values of these flags (rather than defaulting to <b>MS_RELATIME</b>).</p>
<p>Since Linux 2.6.26, the <b>MS_REMOUNT</b> flag can be used with <b>MS_BIND</b> to modify only the per-mount-point flags. This is particularly useful for setting or clearing the &quot;read-only&quot; flag on a mount without changing the filesystem parameters of the underlying filesystem. The <i>data</i> argument is ignored. The existing per-mount-point flags of the mount point are cleared and replaced with those in <i>mountflags</i>. This means that if you wish to preserve any existing per-mount-point flags, you need to include them in <i>mountflags</i>, along with the per-mount-point flags you wish to set (or with the flags you wish to clear missing). Specifying <i>mountflags</i> as:</p>

<pre>MS_REMOUNT | MS_BIND | MS_RDONLY
</pre><p>will make access through this mount point read-only (clearing all other per-mount-point flags), without affecting other mounts of this filesystem.</p> <h3>Creating a bind mount</h3>
<p>If <i>mountflags</i> includes <b>MS_BIND</b> (available since Linux 2.4), then perform a bind mount. A bind mount makes a file or a directory subtree visible at another point within the single directory hierarchy. Bind mounts may cross filesystem boundaries and span <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) jails.</p>
<p>The <i>filesystemtype</i> and <i>data</i> arguments are ignored.</p>
<p>The remaining bits (other than <b>MS_REC</b>, described below) in the <i>mountflags</i> argument are also ignored. (The bind mount has the same mount options as the underlying mount.) However, see the discussion of remounting above, for a method of making an existing bind mount read-only.</p>
<p>By default, when a directory is bind mounted, only that directory is mounted; if there are any submounts under the directory tree, they are not bind mounted. If the <b>MS_REC</b> flag is also specified, then a recursive bind mount operation is performed: all submounts under the <i>source</i> subtree (other than unbindable mounts) are also bind mounted at the corresponding location in the <i>target</i> subtree.</p> <h3>Changing the propagation type of an existing mount</h3>
<p>If <i>mountflags</i> includes one of <b>MS_SHARED</b>, <b>MS_PRIVATE</b>, <b>MS_SLAVE</b>, or <b>MS_UNBINDABLE</b> (all available since Linux 2.6.15), then the propagation type of an existing mount is changed. If more than one of these flags is specified, an error results.</p>
<p>The only other flags that can be specified while changing the propagation type are <b>MS_REC</b> (described below) and <b>MS_SILENT</b> (which is ignored).</p>
<p>The <i>source</i>, <i>filesystemtype</i>, and <i>data</i> arguments are ignored.</p>
<p>The meanings of the propagation type flags are as follows:</p>
<dl> 
<dt><b>MS_SHARED</b></dt> 
<dd>Make this mount shared. Mount and unmount events immediately under this mount will propagate to the other mounts that are members of this mount's peer group. Propagation here means that the same mount or unmount will automatically occur under all of the other mounts in the peer group. Conversely, mount and unmount events that take place under peer mounts will propagate to this mount.</dd> 
<dt><b>MS_PRIVATE</b></dt> 
<dd>Make this mount private. Mount and unmount events do not propagate into or out of this mount.</dd> 
<dt><b>MS_SLAVE</b></dt> 
<dd>If this is a shared mount that is a member of a peer group that contains other members, convert it to a slave mount. If this is a shared mount that is a member of a peer group that contains no other members, convert it to a private mount. Otherwise, the propagation type of the mount is left unchanged.</dd>
<dd>When a mount is a slave, mount and unmount events propagate into this mount from the (master) shared peer group of which it was formerly a member. Mount and unmount events under this mount do not propagate to any peer.</dd> 
 
<dd>A mount can be the slave of another peer group while at the same time sharing mount and unmount events with a peer group of which it is a member.</dd></dl>
<dl> 
<dt><b>MS_UNBINDABLE</b></dt> 
<dd>Make this mount unbindable. This is like a private mount, and in addition this mount can't be bind mounted. When a recursive bind mount (<b>mount</b>() with the <b>MS_BIND</b> and <b>MS_REC</b> flags) is performed on a directory subtree, any unbindable mounts within the subtree are automatically pruned (i.e., not replicated) when replicating that subtree to produce the target subtree.</dd>
</dl>
<p>By default, changing the propagation type affects only the <i>target</i> mount. If the <b>MS_REC</b> flag is also specified in <i>mountflags</i>, then the propagation type of all mounts under <i>target</i> is also changed.</p>
<p>For further details regarding mount propagation types (including the default propagation type assigned to new mounts), see <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7).</p> <h3>Moving a mount</h3>
<p>If <i>mountflags</i> contains the flag <b>MS_MOVE</b> (available since Linux 2.4.18), then move a subtree: <i>source</i> specifies an existing mount and <i>target</i> specifies the new location to which that mount is to be relocated. The move is atomic: at no point is the subtree unmounted.</p>
<p>The remaining bits in the <i>mountflags</i> argument are ignored, as are the <i>filesystemtype</i> and <i>data</i> arguments.</p> <h3>Creating a new mount</h3>
<p>If none of <b>MS_REMOUNT</b>, <b>MS_BIND</b>, <b>MS_MOVE</b>, <b>MS_SHARED</b>, <b>MS_PRIVATE</b>, <b>MS_SLAVE</b>, or <b>MS_UNBINDABLE</b> is specified in <i>mountflags</i>, then <b>mount</b>() performs its default action: creating a new mount. <i>source</i> specifies the source for the new mount, and <i>target</i> specifies the directory at which to create the mount point.</p>
<p>The <i>filesystemtype</i> and <i>data</i> arguments are employed, and further bits may be specified in <i>mountflags</i> to modify the behavior of the call.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The error values given below result from filesystem type independent errors. Each filesystem type may have its own special errors and its own special behavior. See the Linux kernel source code for details.</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>A component of a path was not searchable. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EACCES</b></dt> 
<dd>Mounting a read-only filesystem was attempted without giving the <b>MS_RDONLY</b> flag.</dd>
<dd>The filesystem may be read-only for various reasons, including: it resides on a read-only optical disk; it is resides on a device with a physical switch that has been set to mark the device read-only; the filesystem implementation was compiled with read-only support; or errors were detected when initially mounting the filesystem, so that it was marked read-only and can't be remounted as read-write (until the errors are fixed).</dd> 
 
<dd>Some filesystems instead return the error <b>EROFS</b> on an attempt to mount a read-only filesystem.</dd></dl>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The block device <i>source</i> is located on a filesystem mounted with the <b>MS_NODEV</b> option.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>An attempt was made to stack a new mount directly on top of an existing mount point that was created in this mount namespace with the same <i>source</i> and <i>target</i>.</dd> 
<dt><b>EBUSY</b></dt> 
<dd><i>source</i> cannot be remounted read-only, because it still holds files open for writing.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>One of the pointer arguments points outside the user address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>source</i> had an invalid superblock.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A remount operation (<b>MS_REMOUNT</b>) was attempted, but <i>source</i> was not already mounted on <i>target</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A move operation (<b>MS_MOVE</b>) was attempted, but the mount tree under <i>source</i> includes unbindable mounts and <i>target</i> is a mount that has propagation type <b>MS_SHARED</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A move operation (<b>MS_MOVE</b>) was attempted, but the parent mount of <i>source</i> mount has propagation type <b>MS_SHARED</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A move operation (<b>MS_MOVE</b>) was attempted, but <i>source</i> was not a mount, or was '/'.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A bind operation (<b>MS_BIND</b>) was requested where <i>source</i> referred a mount namespace magic link (i.e., a <i>/proc/</i>pid<i>/ns/mnt</i> magic link or a bind mount to such a link) and the propagation type of the parent mount of <i>target</i> was <b>MS_SHARED</b>, but propagation of the requested bind mount could lead to a circular dependency that might prevent the mount namespace from ever being freed.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mountflags</i> includes more than one of <b>MS_SHARED</b>, <b>MS_PRIVATE</b>, <b>MS_SLAVE</b>, or <b>MS_UNBINDABLE</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>mountflags</i> includes <b>MS_SHARED</b>, <b>MS_PRIVATE</b>, <b>MS_SLAVE</b>, or <b>MS_UNBINDABLE</b> and also includes a flag other than <b>MS_REC</b> or <b>MS_SILENT</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An attempt was made to bind mount an unbindable mount.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>In an unprivileged mount namespace (i.e., a mount namespace owned by a user namespace that was created by an unprivileged user), a bind mount operation (<b>MS_BIND</b>) was attempted without specifying (<b>MS_REC</b>), which would have revealed the filesystem tree underneath one of the submounts of the directory being bound.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many links encountered during pathname resolution.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A move operation was attempted, and <i>target</i> is a descendant of <i>source</i>.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>(In case no block device is required:) Table of dummy devices is full.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>A pathname was longer than <b>MAXPATHLEN</b>.</dd> 
<dt><b>ENODEV</b></dt> 
<dd><i>filesystemtype</i> not configured in the kernel.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A pathname was empty or had a nonexistent component.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The kernel could not allocate a free page to copy filenames or data into.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>Number of mounts will exceed the limit after this syscall in some mount namespaces. This limit is controlled by <i>/proc/sys/fs/mount-max</i>, see <b>proc_sys_fs</b>(5) for details of this limit. that this limit applies both to the mount namespace where the mount operation occurs and to any mount namespaces to which the mount will propagate. See <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7) for details of mount namespaces and mount propagation.</dd> 
<dt><b>ENOTBLK</b></dt> 
<dd><i>source</i> is not a block device (and a device was required).</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>target</i>, or a prefix of <i>source</i>, is not a directory.</dd> 
<dt><b>ENXIO</b></dt> 
<dd>The major number of the block device <i>source</i> is out of range.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have the required privileges.</dd> 
<dt><b>EPERM</b></dt> 
<dd>An attempt was made to modify (<b>MS_REMOUNT</b>) the <b>MS_RDONLY</b>, <b>MS_NOSUID</b>, or <b>MS_NOEXEC</b> flag, or one of the &quot;atime&quot; flags (<b>MS_NOATIME</b>, <b>MS_NODIRATIME</b>, <b>MS_RELATIME</b>) of an existing mount, but the mount is locked; see <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7).</dd> 
<dt><b>EROFS</b></dt> 
<dd>Mounting a read-only filesystem was attempted without giving the <b>MS_RDONLY</b> flag. See <b>EACCES</b>, above.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>The definitions of <b>MS_DIRSYNC</b>, <b>MS_MOVE</b>, <b>MS_PRIVATE</b>, <b>MS_REC</b>, <b>MS_RELATIME</b>, <b>MS_SHARED</b>, <b>MS_SLAVE</b>, <b>MS_STRICTATIME</b>, and <b>MS_UNBINDABLE</b> were added to glibc headers in glibc 2.12.</p>
<p>Since Linux 2.4 a single filesystem can be mounted at multiple mount points, and multiple mounts can be stacked on the same mount point.</p>
<p>The <i>mountflags</i> argument may have the magic number 0xC0ED (<b>MS_MGC_VAL</b>) in the top 16 bits. (All of the other flags discussed in DESCRIPTION occupy the low order 16 bits of <i>mountflags</i>.) Specifying <b>MS_MGC_VAL</b> was required before Linux 2.4, but since Linux 2.4 is no longer required and is ignored if specified.</p>
<p>The original <b>MS_SYNC</b> flag was renamed <b>MS_SYNCHRONOUS</b> in 1.1.69 when a different <b>MS_SYNC</b> was added to <i>&lt;mman.h&gt;</i>.</p>
<p>Before Linux 2.4 an attempt to execute a set-user-ID or set-group-ID program on a filesystem mounted with <b>MS_NOSUID</b> would fail with <b>EPERM</b>. Since Linux 2.4 the set-user-ID and set-group-ID bits are just silently ignored in this case.</p> <h2>NOTES</h2> <h3>Mount namespaces</h3>
<p>Starting with Linux 2.4.19, Linux provides mount namespaces. A mount namespace is the set of filesystem mounts that are visible to a process. Mount namespaces can be (and usually are) shared between multiple processes, and changes to the namespace (i.e., mounts and unmounts) by one process are visible to all other processes sharing the same namespace. (The pre-2.4.19 Linux situation can be considered as one in which a single namespace was shared by every process on the system.)</p>
<p>A child process created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) shares its parent's mount namespace; the mount namespace is preserved across an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>A process can obtain a private mount namespace if: it was created using the <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) <b>CLONE_NEWNS</b> flag, in which case its new namespace is initialized to be a <i>copy</i> of the namespace of the process that called <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2); or it calls <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2) with the <b>CLONE_NEWNS</b> flag, which causes the caller's mount namespace to obtain a private copy of the namespace that it was previously sharing with other processes, so that future mounts and unmounts by the caller are invisible to other processes (except child processes that the caller subsequently creates) and vice versa.</p>
<p>For further details on mount namespaces, see <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7).</p> <h3>Parental relationship between mounts</h3>
<p>Each mount has a parent mount. The overall parental relationship of all mounts defines the single directory hierarchy seen by the processes within a mount namespace.</p>
<p>The parent of a new mount is defined when the mount is created. In the usual case, the parent of a new mount is the mount of the filesystem containing the directory or file at which the new mount is attached. In the case where a new mount is stacked on top of an existing mount, the parent of the new mount is the previous mount that was stacked at that location.</p>
<p>The parental relationship between mounts can be discovered via the <i>/proc/</i>pid<i>/mountinfo</i> file (see below).</p> <h3><i>/proc/</i>pid<i>/mounts</i> and <i>/proc/</i>pid<i>/mountinfo</i></h3>
<p>The Linux-specific <i>/proc/</i>pid<i>/mounts</i> file exposes the list of mounts in the mount namespace of the process with the specified ID. The <i>/proc/</i>pid<i>/mountinfo</i> file exposes even more information about mounts, including the propagation type and mount ID information that makes it possible to discover the parental relationship between mounts. See <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) and <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7) for details of this file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mountpoint/">mountpoint</a></b>(1), <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2), <b><a href="/docs/linux/man/2-fs_ioc_setflags/">FS_IOC_SETFLAGS</a></b>(2const), <b>mount_setattr</b>(2), <b><a href="/docs/linux/man/2-pivot_root/">pivot_root</a></b>(2), <b><a href="/docs/linux/man/2-umount/">umount</a></b>(2), <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/8-findmnt/">findmnt</a></b>(8), <b><a href="/docs/linux/man/8-lsblk/">lsblk</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8)</p>
