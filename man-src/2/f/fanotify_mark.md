---

title: "fanotify_mark(2)"
name: "fanotify_mark"
section: "2"
letter: "f"
url: "/docs/linux/man/2-fanotify_mark/"
description: "fanotify_mark – add, remove, or modify an fanotify mark on a filesystem object"
---

<p>fanotify_mark – add, remove, or modify an fanotify mark on a filesystem object</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/fanotify.h&gt;
int fanotify_mark(int fanotify_fd, unsigned int flags,
                  uint64_t mask, int dirfd,
                  const char *_Nullable path);</code></pre><h2>DESCRIPTION</h2>
<p>For an overview of the fanotify API, see <b><a href="/docs/linux/man/7-fanotify/">fanotify</a></b>(7).</p>
<p><b>fanotify_mark</b>() adds, removes, or modifies an fanotify mark on a filesystem object. The caller must have read permission on the filesystem object that is to be marked.</p>
<p>The <i>fanotify_fd</i> argument is a file descriptor returned by <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2).</p>
<p><i>flags</i> is a bit mask describing the modification to perform. It must include exactly one of the following values:</p>
<dl> 
<dt><b>FAN_MARK_ADD</b></dt> 
<dd>The events in <i>mask</i> will be added to the mark mask (or to the ignore mask). <i>mask</i> must be nonempty or the error <b>EINVAL</b> will occur.</dd> 
<dt><b>FAN_MARK_REMOVE</b></dt> 
<dd>The events in argument <i>mask</i> will be removed from the mark mask (or from the ignore mask). <i>mask</i> must be nonempty or the error <b>EINVAL</b> will occur.</dd> 
<dt><b>FAN_MARK_FLUSH</b></dt> 
<dd>Remove either all marks for filesystems, all marks for mounts, or all marks for directories and files from the fanotify group. If <i>flags</i> contains <b>FAN_MARK_MOUNT</b>, all marks for mounts are removed from the group. If <i>flags</i> contains <b>FAN_MARK_FILESYSTEM</b>, all marks for filesystems are removed from the group. Otherwise, all marks for directories and files are removed. No flag other than, and at most one of, the flags <b>FAN_MARK_MNTNS</b>, <b>FAN_MARK_MOUNT</b>, or <b>FAN_MARK_FILESYSTEM</b> can be used in conjunction with <b>FAN_MARK_FLUSH</b>. <i>mask</i> is ignored.</dd>
</dl>
<p>If none of the values above is specified, or more than one is specified, the call fails with the error <b>EINVAL</b>.</p>
<p>In addition, zero or more of the following values may be ORed into <i>flags</i>:</p>
<dl> 
<dt><b>FAN_MARK_DONT_FOLLOW</b></dt> 
<dd>If <i>path</i> is a symbolic link, mark the link itself, rather than the file to which it refers. (By default, <b>fanotify_mark</b>() dereferences <i>path</i> if it is a symbolic link.)</dd> 
<dt><b>FAN_MARK_ONLYDIR</b></dt> 
<dd>If the filesystem object to be marked is not a directory, the error <b>ENOTDIR</b> shall be raised.</dd> 
<dt><b>FAN_MARK_MNTNS</b> (since Linux 6.14)</dt> 
<dd>Mark the mount namespace specified by <i>path</i>. If <i>path</i> does not represent a mount namespace (e.g. <i>/proc/</i>pid<i>/ns/mnt</i>), the call fails with the error <b>EINVAL</b>. An fanotify group that was initialized with flag <b>FAN_REPORT_MNT</b> is required.</dd> 
<dt><b>FAN_MARK_MOUNT</b></dt> 
<dd>Mark the mount specified by <i>path</i>. If <i>path</i> is not itself a mount point, the mount containing <i>path</i> will be marked. All directories, subdirectories, and the contained files of the mount will be monitored. The events which require that filesystem objects are identified by file handles, such as <b>FAN_CREATE</b>, <b>FAN_ATTRIB</b>, <b>FAN_MOVE</b>, and <b>FAN_DELETE_SELF</b>, cannot be provided as a <i>mask</i> when <i>flags</i> contains <b>FAN_MARK_MOUNT</b>. Attempting to do so will result in the error <b>EINVAL</b> being returned. Use of this flag requires the <b>CAP_SYS_ADMIN</b> capability.</dd> 
<dt><b>FAN_MARK_FILESYSTEM</b> (since Linux 4.20)</dt> 
<dd>Mark the filesystem specified by <i>path</i>. The filesystem containing <i>path</i> will be marked. All the contained files and directories of the filesystem from any mount point will be monitored. Use of this flag requires the <b>CAP_SYS_ADMIN</b> capability.</dd> 
<dt><b>FAN_MARK_IGNORED_MASK</b></dt> 
<dd>The events in <i>mask</i> shall be added to or removed from the ignore mask. Note that the flags <b>FAN_ONDIR</b>, and <b>FAN_EVENT_ON_CHILD</b> have no effect when provided with this flag. The effect of setting the flags <b>FAN_ONDIR</b>, and <b>FAN_EVENT_ON_CHILD</b> in the mark mask on the events that are set in the ignore mask is undefined and depends on the Linux kernel version. Specifically, prior to Linux 5.9, setting a mark mask on a file and a mark with ignore mask on its parent directory would not result in ignoring events on the file, regardless of the <b>FAN_EVENT_ON_CHILD</b> flag in the parent directory's mark mask. When the ignore mask is updated with the <b>FAN_MARK_IGNORED_MASK</b> flag on a mark that was previously updated with the <b>FAN_MARK_IGNORE</b> flag, the update fails with <b>EEXIST</b> error.</dd> 
<dt><b>FAN_MARK_IGNORE</b> (since Linux 6.0, 5.15.154, and 5.10.220)</dt> 
<dd>This flag has a similar effect as setting the <b>FAN_MARK_IGNORED_MASK</b> flag. The events in <i>mask</i> shall be added to or removed from the ignore mask. Unlike the <b>FAN_MARK_IGNORED_MASK</b> flag, this flag also has the effect that the <b>FAN_ONDIR</b>, and <b>FAN_EVENT_ON_CHILD</b> flags take effect on the ignore mask. Specifically, unless the <b>FAN_ONDIR</b> flag is set with <b>FAN_MARK_IGNORE</b>, events on directories will not be ignored. If the flag <b>FAN_EVENT_ON_CHILD</b> is set with <b>FAN_MARK_IGNORE</b>, events on children will be ignored. For example, a mark on a directory with combination of a mask with <b>FAN_CREATE</b> event and <b>FAN_ONDIR</b> flag and an ignore mask with <b>FAN_CREATE</b> event and without <b>FAN_ONDIR</b> flag, will result in getting only the events for creation of sub-directories. When using the <b>FAN_MARK_IGNORE</b> flag to add to an ignore mask of a mount, filesystem, or directory inode mark, the <b>FAN_MARK_IGNORED_SURV_MODIFY</b> flag must be specified. Failure to do so will results with <b>EINVAL</b> or <b>EISDIR</b> error.</dd> 
<dt><b>FAN_MARK_IGNORED_SURV_MODIFY</b></dt> 
<dd>The ignore mask shall survive modify events. If this flag is not set, the ignore mask is cleared when a modify event occurs on the marked object. Omitting this flag is typically used to suppress events (e.g., <b>FAN_OPEN</b>) for a specific file, until that specific file's content has been modified. It is far less useful to suppress events on an entire filesystem, or mount, or on all files inside a directory, until some file's content has been modified. For this reason, the <b>FAN_MARK_IGNORE</b> flag requires the <b>FAN_MARK_IGNORED_SURV_MODIFY</b> flag on a mount, filesystem, or directory inode mark. This flag cannot be removed from a mark once set. When the ignore mask is updated without this flag on a mark that was previously updated with the <b>FAN_MARK_IGNORE</b> and <b>FAN_MARK_IGNORED_SURV_MODIFY</b> flags, the update fails with <b>EEXIST</b> error.</dd> 
<dt><b>FAN_MARK_IGNORE_SURV</b></dt> 
<dd>This is a synonym for (<b>FAN_MARK_IGNORE</b>|<b>FAN_MARK_IGNORED_SURV_MODIFY</b>).</dd> 
<dt><b>FAN_MARK_EVICTABLE</b> (since Linux 5.19, 5.15.154, and 5.10.220)</dt> 
<dd>When an inode mark is created with this flag, the inode object will not be pinned to the inode cache, therefore, allowing the inode object to be evicted from the inode cache when the memory pressure on the system is high. The eviction of the inode object results in the evictable mark also being lost. When the mask of an evictable inode mark is updated without using the <b>FAN_MARK_EVICATBLE</b> flag, the marked inode is pinned to inode cache and the mark is no longer evictable. When the mask of a non-evictable inode mark is updated with the <b>FAN_MARK_EVICTABLE</b> flag, the inode mark remains non-evictable and the update fails with <b>EEXIST</b> error. Mounts and filesystems are not evictable objects, therefore, an attempt to create a mount mark or a filesystem mark with the <b>FAN_MARK_EVICTABLE</b> flag, will result in the error <b>EINVAL</b>. For example, inode marks can be used in combination with mount marks to reduce the amount of events from noninteresting paths. The event listener reads events, checks if the path reported in the event is of interest, and if it is not, the listener sets a mark with an ignore mask on the directory. Evictable inode marks allow using this method for a large number of directories without the concern of pinning all inodes and exhausting the system's memory.</dd>
</dl>
<p><i>mask</i> defines which events shall be listened for (or which shall be ignored). It is a bit mask composed of the following values:</p>
<dl> 
<dt><b>FAN_ACCESS</b></dt> 
<dd>Create an event when a file or directory (but see BUGS) is accessed (read).</dd> 
<dt><b>FAN_MODIFY</b></dt> 
<dd>Create an event when a file is modified (write).</dd> 
<dt><b>FAN_CLOSE_WRITE</b></dt> 
<dd>Create an event when a writable file is closed.</dd> 
<dt><b>FAN_CLOSE_NOWRITE</b></dt> 
<dd>Create an event when a read-only file or directory is closed.</dd> 
<dt><b>FAN_OPEN</b></dt> 
<dd>Create an event when a file or directory is opened.</dd> 
<dt><b>FAN_OPEN_EXEC</b> (since Linux 5.0)</dt> 
<dd>Create an event when a file is opened with the intent to be executed. See NOTES for additional details.</dd> 
<dt><b>FAN_ATTRIB</b> (since Linux 5.1)</dt> 
<dd>Create an event when the metadata for a file or directory has changed. An fanotify group that identifies filesystem objects by file handles is required.</dd> 
<dt><b>FAN_CREATE</b> (since Linux 5.1)</dt> 
<dd>Create an event when a file or directory has been created in a marked parent directory. An fanotify group that identifies filesystem objects by file handles is required.</dd> 
<dt><b>FAN_DELETE</b> (since Linux 5.1)</dt> 
<dd>Create an event when a file or directory has been deleted in a marked parent directory. An fanotify group that identifies filesystem objects by file handles is required.</dd> 
<dt><b>FAN_DELETE_SELF</b> (since Linux 5.1)</dt> 
<dd>Create an event when a marked file or directory itself is deleted. An fanotify group that identifies filesystem objects by file handles is required.</dd> 
<dt><b>FAN_MOVED_FROM</b> (since Linux 5.1)</dt> 
<dd>Create an event when a file or directory has been moved from a marked parent directory. An fanotify group that identifies filesystem objects by file handles is required.</dd> 
<dt><b>FAN_MOVED_TO</b> (since Linux 5.1)</dt> 
<dd>Create an event when a file or directory has been moved to a marked parent directory. An fanotify group that identifies filesystem objects by file handles is required.</dd> 
<dt><b>FAN_RENAME</b> (since Linux 5.17, 5.15.154, and 5.10.220)</dt> 
<dd>This event contains the same information provided by events <b>FAN_MOVED_FROM</b> and <b>FAN_MOVED_TO</b>, however is represented by a single event with up to two information records. An fanotify group that identifies filesystem objects by file handles is required. If the filesystem object to be marked is not a directory, the error <b>ENOTDIR</b> shall be raised.</dd> 
<dt><b>FAN_MOVE_SELF</b> (since Linux 5.1)</dt> 
<dd>Create an event when a marked file or directory itself has been moved. An fanotify group that identifies filesystem objects by file handles is required.</dd> 
<dt><b>FAN_MNT_ATTACH</b></dt> 
 
<dt><b>FAN_MNT_DETACH</b> (both since Linux 6.14)</dt> 
<dd>Create an event when a mount was attached to or detached from a marked mount namespace, respectively. An attempt to set this flag on an inode, mount, or filesystem mark will result in the error <b>EINVAL</b>. An fanotify group that was initialized with flag <b>FAN_REPORT_MNT</b> and the mark flag <b>FAN_MARK_MNTNS</b> are required. An additional information record of type <b>FAN_EVENT_INFO_TYPE_MNT</b> is returned with the event. See <b><a href="/docs/linux/man/7-fanotify/">fanotify</a></b>(7) for additional details.</dd> 
<dt><b>FAN_FS_ERROR</b> (since Linux 5.16, 5.15.154, and 5.10.220)</dt> 
<dd>Create an event when a filesystem error leading to inconsistent filesystem metadata is detected. An additional information record of type <b>FAN_EVENT_INFO_TYPE_ERROR</b> is returned for each event in the read buffer. An fanotify group that identifies filesystem objects by file handles is required. Events of such type are dependent on support from the underlying filesystem. At the time of writing, only the <b>ext4</b> filesystem reports <b>FAN_FS_ERROR</b> events. See <b><a href="/docs/linux/man/7-fanotify/">fanotify</a></b>(7) for additional details.</dd> 
<dt><b>FAN_OPEN_PERM</b></dt> 
<dd>Create an event when a permission to open a file or directory is requested. An fanotify file descriptor created with <b>FAN_CLASS_PRE_CONTENT</b> or <b>FAN_CLASS_CONTENT</b> is required.</dd> 
<dt><b>FAN_OPEN_EXEC_PERM</b> (since Linux 5.0)</dt> 
<dd>Create an event when a permission to open a file for execution is requested. An fanotify file descriptor created with <b>FAN_CLASS_PRE_CONTENT</b> or <b>FAN_CLASS_CONTENT</b> is required. See NOTES for additional details.</dd> 
<dt><b>FAN_ACCESS_PERM</b></dt> 
<dd>Create an event when a permission to read a file or directory is requested. An fanotify file descriptor created with <b>FAN_CLASS_PRE_CONTENT</b> or <b>FAN_CLASS_CONTENT</b> is required.</dd> 
<dt><b>FAN_PRE_ACCESS</b> (since Linux 6.14)</dt> 
<dd>Create an event before read or write access to a file range, that provides an opportunity for the event listener to modify the content of the file before access to the content in the specified range. An additional information record of type <b>FAN_EVENT_INFO_TYPE_RANGE</b> is returned for each event in the read buffer. An fanotify file descriptor created with <b>FAN_CLASS_PRE_CONTENT</b> is required.</dd> 
<dt><b>FAN_ONDIR</b></dt> 
<dd>Create events for directories—for example, when <b>opendir</b>(3), <b><a href="/docs/linux/man/3-readdir/">readdir</a></b>(3) (but see BUGS), and <b><a href="/docs/linux/man/3-closedir/">closedir</a></b>(3) are called. Without this flag, events are created only for files. In the context of directory entry events, such as <b>FAN_CREATE</b>, <b>FAN_DELETE</b>, <b>FAN_MOVED_FROM</b>, and <b>FAN_MOVED_TO</b>, specifying the flag <b>FAN_ONDIR</b> is required in order to create events when subdirectory entries are modified (i.e., <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2)/ <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2)).</dd> 
<dt><b>FAN_EVENT_ON_CHILD</b></dt> 
<dd>Events for the immediate children of marked directories shall be created. The flag has no effect when marking mounts and filesystems. Note that events are not generated for children of the subdirectories of marked directories. More specifically, the directory entry modification events <b>FAN_CREATE</b>, <b>FAN_DELETE</b>, <b>FAN_MOVED_FROM</b>, and <b>FAN_MOVED_TO</b> are not generated for any entry modifications performed inside subdirectories of marked directories. Note that the events <b>FAN_DELETE_SELF</b> and <b>FAN_MOVE_SELF</b> are not generated for children of marked directories. To monitor complete directory trees it is necessary to mark the relevant mount or filesystem.</dd>
</dl>
<p>The following composed values are defined:</p>
<dl> 
<dt><b>FAN_CLOSE</b></dt> 
<dd>A file is closed (<b>FAN_CLOSE_WRITE</b>|<b>FAN_CLOSE_NOWRITE</b>).</dd> 
<dt><b>FAN_MOVE</b></dt> 
<dd>A file or directory has been moved (<b>FAN_MOVED_FROM</b>|<b>FAN_MOVED_TO</b>).</dd>
</dl>
<p>The filesystem object to be marked is determined by the file descriptor <i>dirfd</i> and the pathname specified in <i>path</i>:</p>
<dl> 
<dt>•</dt> 
<dd>If <i>path</i> is NULL, <i>dirfd</i> defines the filesystem object to be marked.</dd> 
<dt>•</dt> 
<dd>If <i>path</i> is absolute, it defines the filesystem object to be marked, and <i>dirfd</i> is ignored.</dd> 
<dt>•</dt> 
<dd>If <i>path</i> is relative, and <i>dirfd</i> does not have the value <b>AT_FDCWD</b>, then the filesystem object to be marked is determined by interpreting <i>path</i> relative the directory referred to by <i>dirfd</i>.</dd> 
<dt>•</dt> 
<dd>If <i>path</i> is relative, and <i>dirfd</i> has the value <b>AT_FDCWD</b>, then the filesystem object to be marked is determined by interpreting <i>path</i> relative to the current working directory. (See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of why the <i>dirfd</i> argument is useful.)</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>fanotify_mark</b>() returns 0. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>An invalid file descriptor was passed in <i>fanotify_fd</i>.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>The filesystem object indicated by <i>dirfd</i> and <i>path</i> has a mark that was updated without the <b>FAN_MARK_EVICTABLE</b> flag, and the user attempted to update the mark with <b>FAN_MARK_EVICTABLE</b> flag.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>The filesystem object indicated by <i>dirfd</i> and <i>path</i> has a mark that was updated with the <b>FAN_MARK_IGNORE</b> flag, and the user attempted to update the mark with <b>FAN_MARK_IGNORED_MASK</b> flag.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>The filesystem object indicated by <i>dirfd</i> and <i>path</i> has a mark that was updated with the <b>FAN_MARK_IGNORE</b> and <b>FAN_MARK_IGNORED_SURV_MODIFY</b> flags, and the user attempted to update the mark only with <b>FAN_MARK_IGNORE</b> flag.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid value was passed in <i>flags</i> or <i>mask</i>, or <i>fanotify_fd</i> was not an fanotify file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The fanotify file descriptor was opened with <b>FAN_CLASS_NOTIF</b> or the fanotify group identifies filesystem objects by file handles and mask contains a flag for permission events (<b>FAN_OPEN_PERM</b> or <b>FAN_ACCESS_PERM</b>).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The group was initialized without <b>FAN_REPORT_FID</b> but one or more event types specified in the <i>mask</i> require it.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> contains <b>FAN_MARK_IGNORE</b>, and either <b>FAN_MARK_MOUNT</b> or <b>FAN_MARK_FILESYSTEM</b>, but does not contain <b>FAN_MARK_IGNORED_SURV_MODIFY</b>.</dd> 
<dt><b>EISDIR</b></dt> 
<dd><i>flags</i> contains <b>FAN_MARK_IGNORE</b>, but does not contain <b>FAN_MARK_IGNORED_SURV_MODIFY</b>, and <i>dirfd</i> and <i>path</i> specify a directory.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>The filesystem object indicated by <i>dirfd</i> and <i>path</i> is associated with a filesystem that reports zero <i>fsid</i> (e.g., <b><a href="/docs/linux/man/4-fuse/">fuse</a></b>(4)). This error can be returned only with an fanotify group that identifies filesystem objects by file handles. Since Linux 6.8, this error can be returned when trying to add a mount or filesystem mark.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The filesystem object indicated by <i>dirfd</i> and <i>path</i> does not exist. This error also occurs when trying to remove a mark from an object that is not marked.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The necessary memory could not be allocated.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The number of marks for this user exceeds the limit and the <b>FAN_UNLIMITED_MARKS</b> flag was not specified when the fanotify file descriptor was created with <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2). See <b><a href="/docs/linux/man/7-fanotify/">fanotify</a></b>(7) for details about this limit.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>This kernel does not implement <b>fanotify_mark</b>(). The fanotify API is available only if the kernel was configured with <b>CONFIG_FANOTIFY</b>.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>flags</i> contains <b>FAN_MARK_ONLYDIR</b>, and <i>dirfd</i> and <i>path</i> do not specify a directory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>mask</i> contains <b>FAN_RENAME</b>, and <i>dirfd</i> and <i>path</i> do not specify a directory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>flags</i> contains <b>FAN_MARK_IGNORE</b>, or the fanotify group was initialized with flag <b>FAN_REPORT_TARGET_FID</b>, and <i>mask</i> contains directory entry modification events (e.g., <b>FAN_CREATE</b>, <b>FAN_DELETE</b>), or directory event flags (e.g., <b>FAN_ONDIR</b>, <b>FAN_EVENT_ON_CHILD</b>), and <i>dirfd</i> and <i>path</i> do not specify a directory.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The object indicated by <i>path</i> is associated with a filesystem that does not support the encoding of file handles. This error can be returned only with an fanotify group that identifies filesystem objects by file handles. Calling <b><a href="/docs/linux/man/2-name_to_handle_at/">name_to_handle_at</a></b>(2) with the flag <b>AT_HANDLE_FID</b> (since Linux 6.5) can be used as a test to check if a filesystem supports reporting events with file handles.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The operation is not permitted because the caller lacks a required capability.</dd> 
<dt><b>EXDEV</b></dt> 
<dd>The filesystem object indicated by <i>path</i> resides within a filesystem subvolume (e.g., <b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5)) which uses a different <i>fsid</i> than its root superblock. This error can be returned only with an fanotify group that identifies filesystem objects by file handles. Since Linux 6.8, this error will be returned when trying to add a mount or filesystem mark on a subvolume, when trying to add inode marks in different subvolumes, or when trying to add inode marks in a <b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5) subvolume and in another filesystem. Since Linux 6.8, this error will also be returned when trying to add marks in different filesystems, where one of the filesystems reports zero <i>fsid</i> (e.g., <b><a href="/docs/linux/man/4-fuse/">fuse</a></b>(4)).</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.37.</p> <h2>NOTES</h2> <h3>FAN_OPEN_EXEC and FAN_OPEN_EXEC_PERM</h3>
<p>When using either <b>FAN_OPEN_EXEC</b> or <b>FAN_OPEN_EXEC_PERM</b> within the <i>mask</i>, events of these types will be returned only when the direct execution of a program occurs. More specifically, this means that events of these types will be generated for files that are opened using <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-execveat/">execveat</a></b>(2), or <b><a href="/docs/linux/man/2-uselib/">uselib</a></b>(2). Events of these types will not be raised in the situation where an interpreter is passed (or reads) a file for interpretation.</p>
<p>Additionally, if a mark has also been placed on the Linux dynamic linker, a user should also expect to receive an event for it when an ELF object has been successfully opened using <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) or <b><a href="/docs/linux/man/2-execveat/">execveat</a></b>(2).</p>
<p>For example, if the following ELF binary were to be invoked and a <b>FAN_OPEN_EXEC</b> mark has been placed on /:</p>

<pre>$ /bin/echo foo
</pre><p>The listening application in this case would receive <b>FAN_OPEN_EXEC</b> events for both the ELF binary and interpreter, respectively:</p>

<pre>/bin/echo
/lib64/ld-linux-x86-64.so.2
</pre><h2>BUGS</h2>
<p>The following bugs were present in before Linux 3.16:</p>
<dl> 
<dt>•</dt> 
<dd>If <i>flags</i> contains <b>FAN_MARK_FLUSH</b>, <i>dirfd</i>, and <i>path</i> must specify a valid filesystem object, even though this object is not used.</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/2-readdir/">readdir</a></b>(2) does not generate a <b>FAN_ACCESS</b> event.</dd> 
<dt>•</dt> 
<dd>If <b>fanotify_mark</b>() is called with <b>FAN_MARK_FLUSH</b>, <i>flags</i> is not checked for invalid values.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2), <b><a href="/docs/linux/man/7-fanotify/">fanotify</a></b>(7)</p>
