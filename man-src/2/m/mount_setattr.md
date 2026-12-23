---
title: "mount_setattr(2)"
name: "mount_setattr"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mount_setattr/"
description: "mount_setattr – change properties of a mount or mount tree"
---

<p>mount_setattr – change properties of a mount or mount tree</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;       /* Definition of AT_* constants */
#include &lt;sys/mount.h&gt;
int mount_setattr(int dirfd, const char *path, unsigned int flags,
                  struct mount_attr *attr, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mount_setattr</b>() system call is part of the suite of file-descriptor-based mount facilities in Linux.</p>
<p><b>mount_setattr</b>() changes the mount properties of a mount or an entire mount tree. If <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i>. If <i>dirfd</i> is the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the calling process. If <i>path</i> is the empty string and <b>AT_EMPTY_PATH</b> is specified in <i>flags</i>, then the mount properties of the mount identified by <i>dirfd</i> are changed. (See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of why the <i>dirfd</i> argument is useful.)</p>
<p>The <b>mount_setattr</b>() system call uses an extensible structure (<i>struct mount_attr</i>) to allow for future extensions. Any non-flag extensions to <b>mount_setattr</b>() will be implemented as new fields appended to the this structure, with a zero value in a new field resulting in the kernel behaving as though that extension field was not present. Therefore, the caller <i>must</i> zero-fill this structure on initialization. See the &quot;Extensibility&quot; subsection under <b>NOTES</b> for more details.</p>
<p>The <i>size</i> argument should usually be specified as <i>sizeof(struct mount_attr)</i>. However, if the caller is using a kernel that supports an extended <i>struct mount_attr</i>, but the caller does not intend to make use of these features, it is possible to pass the size of an earlier version of the structure together with the extended structure. This allows the kernel to not copy later parts of the structure that aren't used anyway. With each extension that changes the size of <i>struct mount_attr</i>, the kernel will expose a definition of the form <b>MOUNT_ATTR_SIZE_VER</b><i>number</i>. For example, the macro for the size of the initial version of <i>struct mount_attr</i> is <b>MOUNT_ATTR_SIZE_VER0</b>.</p>
<p>The <i>flags</i> argument can be used to alter the pathname resolution behavior. The supported values are:</p>
<dl> 
<dt><b>AT_EMPTY_PATH</b></dt> 
<dd>If <i>path</i> is the empty string, change the mount properties on <i>dirfd</i> itself.</dd> 
<dt><b>AT_RECURSIVE</b></dt> 
<dd>Change the mount properties of the entire mount tree.</dd> 
<dt><b>AT_SYMLINK_NOFOLLOW</b></dt> 
<dd>Don't follow trailing symbolic links.</dd> 
<dt><b>AT_NO_AUTOMOUNT</b></dt> 
<dd>Don't trigger automounts.</dd>
</dl>
<p>The <i>attr</i> argument of <b>mount_setattr</b>() is a pointer to a <i>mount_attr</i> structure, described in <b><a href="/docs/linux/man/2-mount_attr/">mount_attr</a></b>(2type).</p>
<p>The <i>attr_set</i> and <i>attr_clr</i> members are used to specify the mount properties that are supposed to be set or cleared for a mount or mount tree. Flags set in <i>attr_set</i> enable a property on a mount or mount tree, and flags set in <i>attr_clr</i> remove a property from a mount or mount tree.</p>
<p>When changing mount properties, the kernel will first clear the flags specified in the <i>attr_clr</i> field, and then set the flags specified in the <i>attr_set</i> field. For example, these settings:</p>

<pre>struct mount_attr attr = {
    .attr_clr = MOUNT_ATTR_NOEXEC | MOUNT_ATTR_NODEV,
    .attr_set = MOUNT_ATTR_RDONLY | MOUNT_ATTR_NOSUID,
};
</pre><p>are equivalent to the following steps:</p>

<pre>unsigned int current_mnt_flags = mnt-&gt;mnt_flags;
/*
 * Clear all flags set in .attr_clr,
 * clearing MOUNT_ATTR_NOEXEC and MOUNT_ATTR_NODEV.
 */
current_mnt_flags &amp;= ~attr-&gt;attr_clr;
/*
 * Now set all flags set in .attr_set,
 * applying MOUNT_ATTR_RDONLY and MOUNT_ATTR_NOSUID.
 */
current_mnt_flags |= attr-&gt;attr_set;
mnt-&gt;mnt_flags = current_mnt_flags;
</pre><p>As a result of this change, the mount or mount tree (a) is read-only; (b) blocks the execution of set-user-ID and set-group-ID programs; (c) allows execution of programs; and (d) allows access to devices.</p>
<p>Multiple changes with the same set of flags requested in <i>attr_clr</i> and <i>attr_set</i> are guaranteed to be idempotent after the changes have been applied.</p>
<p>The following mount attributes can be specified in the <i>attr_set</i> or <i>attr_clr</i> fields:</p>
<dl> 
<dt><b>MOUNT_ATTR_RDONLY</b></dt> 
<dd>If set in <i>attr_set</i>, makes the mount read-only. If set in <i>attr_clr</i>, removes the read-only setting if set on the mount.</dd> 
<dt><b>MOUNT_ATTR_NOSUID</b></dt> 
<dd>If set in <i>attr_set</i>, causes the mount not to honor the set-user-ID and set-group-ID mode bits and file capabilities when executing programs. If set in <i>attr_clr</i>, clears the set-user-ID, set-group-ID, and file capability restriction if set on this mount.</dd> 
<dt><b>MOUNT_ATTR_NODEV</b></dt> 
<dd>If set in <i>attr_set</i>, prevents access to devices on this mount. If set in <i>attr_clr</i>, removes the restriction that prevented accessing devices on this mount.</dd> 
<dt><b>MOUNT_ATTR_NOEXEC</b></dt> 
<dd>If set in <i>attr_set</i>, prevents executing programs on this mount. If set in <i>attr_clr</i>, removes the restriction that prevented executing programs on this mount.</dd> 
<dt><b>MOUNT_ATTR_NOSYMFOLLOW</b></dt> 
<dd>If set in <i>attr_set</i>, prevents following symbolic links on this mount. If set in <i>attr_clr</i>, removes the restriction that prevented following symbolic links on this mount.</dd> 
<dt><b>MOUNT_ATTR_NODIRATIME</b></dt> 
<dd>If set in <i>attr_set</i>, prevents updating access time for directories on this mount. If set in <i>attr_clr</i>, removes the restriction that prevented updating access time for directories. Note that <b>MOUNT_ATTR_NODIRATIME</b> can be combined with other access-time settings and is implied by the noatime setting. All other access-time settings are mutually exclusive.</dd> 
<dt><b>MOUNT_ATTR__ATIME</b> - changing access-time settings</dt> 
<dd>The access-time values listed below are an enumeration that includes the value zero, expressed in the bits defined by the mask <b>MOUNT_ATTR__ATIME</b>. Even though these bits are an enumeration (in contrast to the other mount flags such as <b>MOUNT_ATTR_NOEXEC</b>), they are nonetheless passed in <i>attr_set</i> and <i>attr_clr</i> for consistency with <b><a href="/docs/linux/man/2-fsmount/">fsmount</a></b>(2), which introduced this behavior.</dd>
<dd>Note that, since the access-time values are an enumeration rather than bit values, a caller wanting to transition to a different access-time setting cannot simply specify the access-time setting in <i>attr_set</i>, but must also include <b>MOUNT_ATTR__ATIME</b> in the <i>attr_clr</i> field. The kernel will verify that <b>MOUNT_ATTR__ATIME</b> isn't partially set in <i>attr_clr</i> (i.e., either all bits in the <b>MOUNT_ATTR__ATIME</b> bit field are either set or clear), and that <i>attr_set</i> doesn't have any access-time bits set if <b>MOUNT_ATTR__ATIME</b> isn't set in <i>attr_clr</i>.</dd></dl> <dl> 
<dt><b>MOUNT_ATTR_RELATIME</b></dt> 
<dd>When a file is accessed via this mount, update the file's last access time (atime) only if the current value of atime is less than or equal to the file's last modification time (mtime) or last status change time (ctime).</dd>
<dd>To enable this access-time setting on a mount or mount tree, <b>MOUNT_ATTR_RELATIME</b> must be set in <i>attr_set</i> and <b>MOUNT_ATTR__ATIME</b> must be set in the <i>attr_clr</i> field.</dd></dl>
<dl> 
<dt><b>MOUNT_ATTR_NOATIME</b></dt> 
<dd>Do not update access times for (all types of) files on this mount.</dd>
<dd>To enable this access-time setting on a mount or mount tree, <b>MOUNT_ATTR_NOATIME</b> must be set in <i>attr_set</i> and <b>MOUNT_ATTR__ATIME</b> must be set in the <i>attr_clr</i> field.</dd></dl>
<dl> 
<dt><b>MOUNT_ATTR_STRICTATIME</b></dt> 
<dd>Always update the last access time (atime) when files are accessed on this mount.</dd>
<dd>To enable this access-time setting on a mount or mount tree, <b>MOUNT_ATTR_STRICTATIME</b> must be set in <i>attr_set</i> and <b>MOUNT_ATTR__ATIME</b> must be set in the <i>attr_clr</i> field.</dd></dl> <dl> 
<dt><b>MOUNT_ATTR_IDMAP</b></dt> 
<dd>If set in <i>attr_set</i>, creates an ID-mapped mount. The ID mapping is taken from the user namespace specified in <i>userns_fd</i> and attached to the mount.</dd>
<dd>Since it is not supported to change the ID mapping of a mount after it has been ID mapped, it is invalid to specify <b>MOUNT_ATTR_IDMAP</b> in <i>attr_clr</i>.</dd> 
 
<dd>For further details, see the subsection &quot;ID-mapped mounts&quot; under NOTES.</dd></dl>
<p>The <i>propagation</i> field is used to specify the propagation type of the mount or mount tree. This field either has the value zero, meaning leave the propagation type unchanged, or it has one of the following values:</p>
<dl> 
<dt><b>MS_PRIVATE</b></dt> 
<dd>Turn all mounts into private mounts.</dd> 
<dt><b>MS_SHARED</b></dt> 
<dd>Turn all mounts into shared mounts.</dd> 
<dt><b>MS_SLAVE</b></dt> 
<dd>Turn all mounts into dependent mounts.</dd> 
<dt><b>MS_UNBINDABLE</b></dt> 
<dd>Turn all mounts into unbindable mounts.</dd>
</dl>
<p>For further details on the above propagation types, see <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>mount_setattr</b>() returns zero. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>userns_fd</i> is not a valid file descriptor.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>The caller tried to change the mount to <b>MOUNT_ATTR_RDONLY</b>, but the mount still holds files open for writing.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>The caller tried to create an ID-mapped mount raising <b>MOUNT_ATTR_IDMAP</b> and specifying <i>userns_fd</i> but the mount still holds files open for writing.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The pathname specified via the <i>dirfd</i> and <i>path</i> arguments to <b>mount_setattr</b>() isn't a mount point.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An unsupported value was set in <i>flags</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An unsupported value was specified in the <i>attr_set</i> field of <i>mount_attr</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An unsupported value was specified in the <i>attr_clr</i> field of <i>mount_attr</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An unsupported value was specified in the <i>propagation</i> field of <i>mount_attr</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>More than one of <b>MS_SHARED</b>, <b>MS_SLAVE</b>, <b>MS_PRIVATE</b>, or <b>MS_UNBINDABLE</b> was set in the <i>propagation</i> field of <i>mount_attr</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An access-time setting was specified in the <i>attr_set</i> field without <b>MOUNT_ATTR__ATIME</b> being set in the <i>attr_clr</i> field.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>MOUNT_ATTR_IDMAP</b> was specified in <i>attr_clr</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A file descriptor value was specified in <i>userns_fd</i> which exceeds <b>INT_MAX</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A valid file descriptor value was specified in <i>userns_fd</i>, but the file descriptor did not refer to a user namespace.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The underlying filesystem does not support ID-mapped mounts.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The mount that is to be ID mapped is not a detached mount; that is, the mount has not previously been visible in a mount namespace.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A partial access-time setting was specified in <i>attr_clr</i> instead of <b>MOUNT_ATTR__ATIME</b> being set.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The mount is located outside the caller's mount namespace.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The underlying filesystem has been mounted in a mount namespace that is owned by a noninitial user namespace</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A pathname was empty or had a nonexistent component.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>When changing mount propagation to <b>MS_SHARED</b>, a new peer group ID needs to be allocated for all mounts without a peer group ID set. This allocation failed because there was not enough memory to allocate the relevant internal structures.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>When changing mount propagation to <b>MS_SHARED</b>, a new peer group ID needs to be allocated for all mounts without a peer group ID set. This allocation failed because the kernel has run out of IDs.</dd> 
<dt><b>EPERM</b></dt> 
<dd>One of the mounts had at least one of <b>MOUNT_ATTR_NOATIME</b>, <b>MOUNT_ATTR_NODEV</b>, <b>MOUNT_ATTR_NODIRATIME</b>, <b>MOUNT_ATTR_NOEXEC</b>, <b>MOUNT_ATTR_NOSUID</b>, or <b>MOUNT_ATTR_RDONLY</b> set and the flag is locked. Mount attributes become locked on a mount if:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>A new mount or mount tree is created causing mount propagation across user namespaces (i.e., propagation to a mount namespace owned by a different user namespace). The kernel will lock the aforementioned flags to prevent these sensitive properties from being altered.</dd> 
<dt>•</dt> 
<dd>A new mount and user namespace pair is created. This happens for example when specifying <b>CLONE_NEWUSER | CLONE_NEWNS</b> in <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2), <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), or <b><a href="/docs/linux/man/2-clone3/">clone3</a></b>(2). The aforementioned flags become locked in the new mount namespace to prevent sensitive mount properties from being altered. Since the newly created mount namespace will be owned by the newly created user namespace, a calling process that is privileged in the new user namespace would—in the absence of such locking—be able to alter sensitive mount properties (e.g., to remount a mount that was marked read-only as read-write in the new mount namespace).</dd>
</dl> <dl> 
<dt><b>EPERM</b></dt> 
<dd>A valid file descriptor value was specified in <i>userns_fd</i>, but the file descriptor refers to the initial user namespace.</dd> 
<dt><b>EPERM</b></dt> 
<dd>An attempt was made to add an ID mapping to a mount that is already ID mapped.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have <b>CAP_SYS_ADMIN</b> in the initial user namespace.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.12, glibc 2.36.</p> <h2>NOTES</h2> <h3>ID-mapped mounts</h3>
<p>Creating an ID-mapped mount makes it possible to change the ownership of all files located under a mount. Thus, ID-mapped mounts make it possible to change ownership in a temporary and localized way. It is a localized change because the ownership changes are visible only via a specific mount. All other users and locations where the filesystem is exposed are unaffected. It is a temporary change because the ownership changes are tied to the lifetime of the mount.</p>
<p>Whenever callers interact with the filesystem through an ID-mapped mount, the ID mapping of the mount will be applied to user and group IDs associated with filesystem objects. This encompasses the user and group IDs associated with inodes and also the following <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7) keys:</p>
<dl> 
<dt>•</dt> 
<dd><i>security.capability</i>, whenever filesystem capabilities are stored or returned in the <b>VFS_CAP_REVISION_3</b> format, which stores a root user ID alongside the capabilities (see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)).</dd> 
<dt>•</dt> 
<dd><i>system.posix_acl_access</i> and <i>system.posix_acl_default</i>, whenever user IDs or group IDs are stored in <b>ACL_USER</b> or <b>ACL_GROUP</b> entries.</dd>
</dl>
<p>The following conditions must be met in order to create an ID-mapped mount:</p>
<dl> 
<dt>•</dt> 
<dd>The caller must have the <b>CAP_SYS_ADMIN</b> capability in the user namespace the filesystem was mounted in.</dd> 
<dt>•</dt> 
<dd>The underlying filesystem must support ID-mapped mounts. Currently, the following filesystems support ID-mapped mounts:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5) (since Linux 5.12)</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/5-ext4/">ext4</a></b>(5) (since Linux 5.12)</dd> 
<dt>•</dt> 
<dd><b>FAT</b> (since Linux 5.12)</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5) (since Linux 5.15)</dd> 
<dt>•</dt> 
<dd><b>ntfs3</b> (since Linux 5.15)</dd> 
<dt>•</dt> 
<dd><b>f2fs</b> (since Linux 5.18)</dd> 
<dt>•</dt> 
<dd><b>erofs</b> (since Linux 5.19)</dd> 
<dt>•</dt> 
<dd><b>overlayfs</b> (ID-mapped lower and upper layers supported since Linux 5.19)</dd> 
<dt>•</dt> 
<dd><b>squashfs</b> (since Linux 6.2)</dd> 
<dt>•</dt> 
<dd><b>tmpfs</b> (since Linux 6.3)</dd> 
<dt>•</dt> 
<dd><b>cephfs</b> (since Linux 6.7)</dd> 
<dt>•</dt> 
<dd><b>hugetlbfs</b> (since Linux 6.9)</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The mount must not already be ID-mapped. This also implies that the ID mapping of a mount cannot be altered.</dd> 
<dt>•</dt> 
<dd>The mount must not have any writers.</dd> 
<dt>•</dt> 
<dd>The mount must be a detached mount; that is, it must have been created by calling <b><a href="/docs/linux/man/2-open_tree/">open_tree</a></b>(2) with the <b>OPEN_TREE_CLONE</b> flag and it must not already have been visible in a mount namespace. (To put things another way: the mount must not have been attached to the filesystem hierarchy with a system call such as <b><a href="/docs/linux/man/2-move_mount/">move_mount</a></b>(2).)</dd>
</dl>
<p>ID mappings can be created for user IDs, group IDs, and project IDs. An ID mapping is essentially a mapping of a range of user or group IDs into another or the same range of user or group IDs. ID mappings are written to map files as three numbers separated by white space. The first two numbers specify the starting user or group ID in each of the two user namespaces. The third number specifies the range of the ID mapping. For example, a mapping for user IDs such as &quot;1000 1001 1&quot; would indicate that user ID 1000 in the caller's user namespace is mapped to user ID 1001 in its ancestor user namespace. Since the map range is 1, only user ID 1000 is mapped.</p>
<p>It is possible to specify up to 340 ID mappings for each ID mapping type. If any user IDs or group IDs are not mapped, all files owned by that unmapped user or group ID will appear as being owned by the overflow user ID or overflow group ID respectively.</p>
<p>Further details on setting up ID mappings can be found in <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7).</p>
<p>In the common case, the user namespace passed in <i>userns_fd</i> (together with <b>MOUNT_ATTR_IDMAP</b> in <i>attr_set</i>) to create an ID-mapped mount will be the user namespace of a container. In other scenarios it will be a dedicated user namespace associated with a user's login session as is the case for portable home directories in <b>systemd-homed.service</b>(8)). It is also perfectly fine to create a dedicated user namespace for the sake of ID mapping a mount.</p>
<p>ID-mapped mounts can be useful in the following and a variety of other scenarios:</p>
<dl> 
<dt>•</dt> 
<dd>Sharing files or filesystems between multiple users or multiple machines, especially in complex scenarios. For example, ID-mapped mounts are used to implement portable home directories in <b>systemd-homed.service</b>(8), where they allow users to move their home directory to an external storage device and use it on multiple computers where they are assigned different user IDs and group IDs. This effectively makes it possible to assign random user IDs and group IDs at login time.</dd> 
<dt>•</dt> 
<dd>Sharing files or filesystems from the host with unprivileged containers. This allows a user to avoid having to change ownership permanently through <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2).</dd> 
<dt>•</dt> 
<dd>ID mapping a container's root filesystem. Users don't need to change ownership permanently through <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2). Especially for large root filesystems, using <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2) can be prohibitively expensive.</dd> 
<dt>•</dt> 
<dd>Sharing files or filesystems between containers with non-overlapping ID mappings.</dd> 
<dt>•</dt> 
<dd>Implementing discretionary access (DAC) permission checking for filesystems lacking a concept of ownership.</dd> 
<dt>•</dt> 
<dd>Efficiently changing ownership on a per-mount basis. In contrast to <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), changing ownership of large sets of files is instantaneous with ID-mapped mounts. This is especially useful when ownership of an entire root filesystem of a virtual machine or container is to be changed as mentioned above. With ID-mapped mounts, a single <b>mount_setattr</b>() system call will be sufficient to change the ownership of all files.</dd> 
<dt>•</dt> 
<dd>Taking the current ownership into account. ID mappings specify precisely what a user or group ID is supposed to be mapped to. This contrasts with the <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2) system call which cannot by itself take the current ownership of the files it changes into account. It simply changes the ownership to the specified user ID and group ID.</dd> 
<dt>•</dt> 
<dd>Locally and temporarily restricted ownership changes. ID-mapped mounts make it possible to change ownership locally, restricting the ownership changes to specific mounts, and temporarily as the ownership changes only apply as long as the mount exists. By contrast, changing ownership via the <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2) system call changes the ownership globally and permanently.</dd>
</dl> <h3>Mount attributes and filesystem parameters</h3>
<p>Some mount attributes (traditionally associated with <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)-style options) have a sibling filesystem parameter with superficially similar user-facing behavior. For example, the <i>-o ro</i> option to <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) can refer to the &quot;read-only&quot; filesystem parameter, or the &quot;read-only&quot; mount attribute. Both of these result in mount objects becoming read-only, but they do have different behavior.</p>
<p>The distinction between these two kinds of option is that mount object attributes are applied per-mount-object (allowing different mount objects derived from a given filesystem instance to have different attributes), while filesystem instance parameters (&quot;superblock flags&quot; in kernel-developer parlance) apply to all mount objects derived from the same filesystem instance.</p>
<p>When using <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2), the line between these two types of mount options was blurred. However, with <b>mount_setattr</b>() and <b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2), the distinction is made much clearer. Mount attributes are configured with <b>mount_setattr</b>(), while filesystem parameters are configured using <b><a href="/docs/linux/man/2-fsconfig/">fsconfig</a></b>(2).</p> <h3>Extensibility</h3>
<p>In order to allow for future extensibility, <b>mount_setattr</b>() requires the user-space application to specify the size of the <i>mount_attr</i> structure that it is passing. By providing this information, it is possible for <b>mount_setattr</b>() to provide both forwards- and backwards-compatibility, with <i>size</i> acting as an implicit version number. (Because new extension fields will always be appended, the structure size will always increase.) This extensibility design is very similar to other system calls such as <b>perf_setattr</b>(2), <b><a href="/docs/linux/man/2-perf_event_open/">perf_event_open</a></b>(2), <b><a href="/docs/linux/man/2-clone3/">clone3</a></b>(2) and <b><a href="/docs/linux/man/2-openat2/">openat2</a></b>(2).</p>
<p>Let <i>usize</i> be the size of the structure as specified by the user-space application, and let <i>ksize</i> be the size of the structure which the kernel supports, then there are three cases to consider:</p>
<dl> 
<dt>•</dt> 
<dd>If <i>ksize</i> equals <i>usize</i>, then there is no version mismatch and <i>attr</i> can be used verbatim.</dd> 
<dt>•</dt> 
<dd>If <i>ksize</i> is larger than <i>usize</i>, then there are some extension fields that the kernel supports which the user-space application is unaware of. Because a zero value in any added extension field signifies a no-op, the kernel treats all of the extension fields not provided by the user-space application as having zero values. This provides backwards-compatibility.</dd> 
<dt>•</dt> 
<dd>If <i>ksize</i> is smaller than <i>usize</i>, then there are some extension fields which the user-space application is aware of but which the kernel does not support. Because any extension field must have its zero values signify a no-op, the kernel can safely ignore the unsupported extension fields if they are all zero. If any unsupported extension fields are non-zero, then -1 is returned and <i>errno</i> is set to <b>E2BIG</b>. This provides forwards-compatibility.</dd>
</dl>
<p>Because the definition of <i>struct mount_attr</i> may change in the future (with new fields being added when system headers are updated), user-space applications should zero-fill <i>struct mount_attr</i> to ensure that recompiling the program with new headers will not result in spurious errors at run time. The simplest way is to use a designated initializer:</p>

<pre>struct mount_attr attr = {
    .attr_set = MOUNT_ATTR_RDONLY,
    .attr_clr = MOUNT_ATTR_NODEV
};
</pre><p>Alternatively, the structure can be zero-filled using <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3) or similar functions:</p>

<pre>struct mount_attr attr;
memset(&amp;attr, 0, sizeof(attr));
attr.attr_set = MOUNT_ATTR_RDONLY;
attr.attr_clr = MOUNT_ATTR_NODEV;
</pre><p>A user-space application that wishes to determine which extensions the running kernel supports can do so by conducting a binary search on <i>size</i> with a structure which has every byte nonzero (to find the largest value which doesn't produce an error of <b>E2BIG</b>).</p> <h2>EXAMPLES</h2>
<pre>/*
 * This program allows the caller to create a new detached mount
 * and set various properties on it.
 */
#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;getopt.h&gt;
#include &lt;sys/mount.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;unistd.h&gt;
static const struct option longopts[] = {
    {&quot;map-mount&quot;,       required_argument,  NULL,  'a'},
    {&quot;recursive&quot;,       no_argument,        NULL,  'b'},
    {&quot;read-only&quot;,       no_argument,        NULL,  'c'},
    {&quot;block-setid&quot;,     no_argument,        NULL,  'd'},
    {&quot;block-devices&quot;,   no_argument,        NULL,  'e'},
    {&quot;block-exec&quot;,      no_argument,        NULL,  'f'},
    {&quot;no-access-time&quot;,  no_argument,        NULL,  'g'},
    { NULL,             0,                  NULL,   0 },
};
int
main(int argc, char *argv[])
{
    int                fd_userns = -1;
    int                fd_tree;
    int                index = 0;
    int                ret;
    bool               recursive = false;
    const char         *source;
    const char         *target;
    struct mount_attr  *attr = &amp;(struct mount_attr){};
    while ((ret = getopt_long_only(argc, argv, &quot;&quot;,
                                   longopts, &amp;index)) != -1) {
        switch (ret) {
        case 'a':
            fd_userns = open(optarg, O_RDONLY | O_CLOEXEC);
            if (fd_userns == -1)
                err(EXIT_FAILURE, &quot;open(%s)&quot;, optarg);
            break;
        case 'b':
            recursive = true;
            break;
        case 'c':
            attr-&gt;attr_set |= MOUNT_ATTR_RDONLY;
            break;
        case 'd':
            attr-&gt;attr_set |= MOUNT_ATTR_NOSUID;
            break;
        case 'e':
            attr-&gt;attr_set |= MOUNT_ATTR_NODEV;
            break;
        case 'f':
            attr-&gt;attr_set |= MOUNT_ATTR_NOEXEC;
            break;
        case 'g':
            attr-&gt;attr_set |= MOUNT_ATTR_NOATIME;
            attr-&gt;attr_clr |= MOUNT_ATTR__ATIME;
            break;
        default:
            errx(EXIT_FAILURE, &quot;Invalid argument specified&quot;);
        }
    }
    if ((argc - optind) &lt; 2)
        errx(EXIT_FAILURE, &quot;Missing source or target mount point&quot;);
    source = argv[optind];
    target = argv[optind + 1];
    /* In the following, -1 as the 'dirfd' argument ensures that
       open_tree() fails if 'source' is not an absolute pathname.  */
    fd_tree = open_tree(-1, source,
                        OPEN_TREE_CLONE | OPEN_TREE_CLOEXEC |
                        AT_EMPTY_PATH | (recursive ? AT_RECURSIVE : 0));
    if (fd_tree == -1)
        err(EXIT_FAILURE, &quot;open(%s)&quot;, source);
    if (fd_userns &gt;= 0) {
        attr-&gt;attr_set  |= MOUNT_ATTR_IDMAP;
        attr-&gt;userns_fd = fd_userns;
    }
    ret = mount_setattr(fd_tree, &quot;&quot;,
                        AT_EMPTY_PATH | (recursive ? AT_RECURSIVE : 0),
                        attr, sizeof(struct mount_attr));
    if (ret == -1)
        err(EXIT_FAILURE, &quot;mount_setattr&quot;);
    close(fd_userns);
    /* In the following, -1 as the 'to_dirfd' argument ensures that
       open_tree() fails if 'target' is not an absolute pathname.  */
    ret = move_mount(fd_tree, &quot;&quot;, -1, target,
                     MOVE_MOUNT_F_EMPTY_PATH);
    if (ret == -1)
        err(EXIT_FAILURE, &quot;move_mount() to %s&quot;, target);
    close(fd_tree);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-newgidmap/">newgidmap</a></b>(1), <b><a href="/docs/linux/man/1-newuidmap/">newuidmap</a></b>(1), <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2), <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2), <b><a href="/docs/linux/man/2-unshare/">unshare</a></b>(2), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7), <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7), <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7)</p>
