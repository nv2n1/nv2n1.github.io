---
title: "fanotify(7)"
name: "fanotify"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fanotify/"
description: "fanotify – monitoring filesystem events"
---

<p>fanotify – monitoring filesystem events</p> <h2>DESCRIPTION</h2>
<p>The fanotify API provides notification and interception of filesystem events. Use cases include virus scanning and hierarchical storage management. In the original fanotify API, only a limited set of events was supported. In particular, there was no support for create, delete, and move events. The support for those events was added in Linux 5.1. (See <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) for details of an API that did notify those events pre Linux 5.1.)</p>
<p>Additional capabilities compared to the <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) API include the ability to monitor all of the objects in a mounted filesystem, the ability to make access permission decisions, and the possibility to read or modify files before access by other applications.</p>
<p>The following system calls are used with this API: <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2), <b><a href="/docs/linux/man/2-fanotify_mark/">fanotify_mark</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), and <b><a href="/docs/linux/man/2-close/">close</a></b>(2).</p> <h3>fanotify_init(), fanotify_mark(), and notification groups</h3>
<p>The <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2) system call creates and initializes an fanotify notification group and returns a file descriptor referring to it.</p>
<p>An fanotify notification group is a kernel-internal object that holds a list of files, directories, filesystems, and mounts for which events shall be created.</p>
<p>For each entry in an fanotify notification group, two bit masks exist: the <i>mark</i> mask and the <i>ignore</i> mask. The mark mask defines file activities for which an event shall be created. The ignore mask defines activities for which no event shall be generated. Having these two types of masks permits a filesystem, mount, or directory to be marked for receiving events, while at the same time ignoring events for specific objects under a mount or directory.</p>
<p>The <b><a href="/docs/linux/man/2-fanotify_mark/">fanotify_mark</a></b>(2) system call adds a file, directory, filesystem, or mount to a notification group and specifies which events shall be reported (or ignored), or removes or modifies such an entry.</p>
<p>A possible usage of the ignore mask is for a file cache. Events of interest for a file cache are modification of a file and closing of the same. Hence, the cached directory or mount is to be marked to receive these events. After receiving the first event informing that a file has been modified, the corresponding cache entry will be invalidated. No further modification events for this file are of interest until the file is closed. Hence, the modify event can be added to the ignore mask. Upon receiving the close event, the modify event can be removed from the ignore mask and the file cache entry can be updated.</p>
<p>The entries in the fanotify notification groups refer to files and directories via their inode number and to mounts via their mount ID. If files or directories are renamed or moved within the same mount, the respective entries survive. If files or directories are deleted or moved to another mount or if filesystems or mounts are unmounted, the corresponding entries are deleted.</p> <h3>The event queue</h3>
<p>As events occur on the filesystem objects monitored by a notification group, the fanotify system generates events that are collected in a queue. These events can then be read (using <b><a href="/docs/linux/man/2-read/">read</a></b>(2) or similar) from the fanotify file descriptor returned by <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2).</p>
<p>Two types of events are generated: <i>notification</i> events and <i>permission</i> events. Notification events are merely informative and require no action to be taken by the receiving application with one exception: if a valid file descriptor is provided within a generic event, the file descriptor must be closed. Permission events are requests to the receiving application to decide whether permission for a file access shall be granted. For these events, the recipient must write a response which decides whether access is granted or not.</p>
<p>An event is removed from the event queue of the fanotify group when it has been read. Permission events that have been read are kept in an internal list of the fanotify group until either a permission decision has been taken by writing to the fanotify file descriptor or the fanotify file descriptor is closed.</p> <h3>Reading fanotify events</h3>
<p>Calling <b><a href="/docs/linux/man/2-read/">read</a></b>(2) for the file descriptor returned by <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2) blocks (if the flag <b>FAN_NONBLOCK</b> is not specified in the call to <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2)) until either a file event occurs or the call is interrupted by a signal (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)).</p>
<p>After a successful <b><a href="/docs/linux/man/2-read/">read</a></b>(2), the read buffer contains one or more of the following structures:</p>

<pre>struct fanotify_event_metadata {
    __u32 event_len;
    __u8 vers;
    __u8 reserved;
    __u16 metadata_len;
    __aligned_u64 mask;
    __s32 fd;
    __s32 pid;
};
</pre><p>Information records are supplemental pieces of information that may be provided alongside the generic <i>fanotify_event_metadata</i> structure. The <i>flags</i> passed to <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2) have influence over the type of information records that may be returned for an event. For example, if a notification group is initialized with <b>FAN_REPORT_FID</b> or <b>FAN_REPORT_DIR_FID</b>, then event listeners should also expect to receive a <i>fanotify_event_info_fid</i> structure alongside the <i>fanotify_event_metadata</i> structure, whereby file handles are used to identify filesystem objects rather than file descriptors. Information records may also be stacked, meaning that using the various <b>FAN_REPORT_*</b> flags in conjunction with one another is supported. In such cases, multiple information records can be returned for an event alongside the generic <i>fanotify_event_metadata</i> structure. For example, if a notification group is initialized with <b>FAN_REPORT_TARGET_FID</b> and <b>FAN_REPORT_PIDFD</b>, then an event listener should expect to receive up to two <i>fanotify_event_info_fid</i> information records and one <i>fanotify_event_info_pidfd</i> information record alongside the generic <i>fanotify_event_metadata</i> structure. Importantly, fanotify provides no guarantee around the ordering of information records when a notification group is initialized with a stacked based configuration. Each information record has a nested structure of type <i>fanotify_event_info_header</i>. It is imperative for event listeners to inspect the <i>info_type</i> field of this structure in order to determine the type of information record that had been received for a given event.</p>
<p>In cases where an fanotify group identifies filesystem objects by file handles, event listeners should also expect to receive one or more of the below information record objects alongside the generic <i>fanotify_event_metadata</i> structure within the read buffer:</p>

<pre>struct fanotify_event_info_fid {
    struct fanotify_event_info_header hdr;
    __kernel_fsid_t fsid;
    unsigned char handle[];
};
</pre><p>In cases where an fanotify group is initialized with <b>FAN_REPORT_PIDFD</b>, event listeners should expect to receive the below information record object alongside the generic <i>fanotify_event_metadata</i> structure within the read buffer:</p>

<pre>struct fanotify_event_info_pidfd {
        struct fanotify_event_info_header hdr;
        __s32 pidfd;
};
</pre><p>In cases where an fanotify group is initialized with <b>FAN_REPORT_MNT</b>, event listeners should expect to receive the below information record object alongside the generic <i>fanotify_event_metadata</i> structure within the read buffer. This structure is defined as follows:</p>

<pre>struct fanotify_event_info_mnt {
    struct fanotify_event_info_header hdr;
    __u64 mnt_id;
};
</pre><p>In case of a <b>FAN_FS_ERROR</b> event, an additional information record describing the error that occurred is returned alongside the generic <i>fanotify_event_metadata</i> structure within the read buffer. This structure is defined as follows:</p>

<pre>struct fanotify_event_info_error {
    struct fanotify_event_info_header hdr;
    __s32 error;
    __u32 error_count;
};
</pre><p>In case of <b>FAN_PRE_ACCESS</b> events, an additional information record describing the access range is returned alongside the generic <i>fanotify_event_metadata</i> structure within the read buffer. This structure is defined as follows:</p>

<pre>struct fanotify_event_info_range {
    struct fanotify_event_info_header hdr;
    __u32 pad;
    __u64 offset;
    __u64 count;
};
</pre><p>All information records contain a nested structure of type <i>fanotify_event_info_header</i>. This structure holds meta-information about the information record that may have been returned alongside the generic <i>fanotify_event_metadata</i> structure. This structure is defined as follows:</p>

<pre>struct fanotify_event_info_header {
	__u8 info_type;
	__u8 pad;
	__u16 len;
};
</pre><p>For performance reasons, it is recommended to use a large buffer size (for example, 4096 bytes), so that multiple events can be retrieved by a single <b><a href="/docs/linux/man/2-read/">read</a></b>(2).</p>
<p>The return value of <b><a href="/docs/linux/man/2-read/">read</a></b>(2) is the number of bytes placed in the buffer, or -1 in case of an error (but see BUGS).</p>
<p>The fields of the <i>fanotify_event_metadata</i> structure are as follows:</p>
<dl> 
<dt><i>event_len</i></dt> 
<dd>This is the size of the data for the current event and the offset to the next event in the buffer. Unless the group identifies filesystem objects by file handles, the value of <i>event_len</i> is always <b>FAN_EVENT_METADATA_LEN</b>. For a group that identifies filesystem objects by file handles, <i>event_len</i> also includes the variable size file identifier records.</dd> 
<dt><i>vers</i></dt> 
<dd>This field holds a version number for the structure. It must be compared to <b>FANOTIFY_METADATA_VERSION</b> to verify that the structures returned at run time match the structures defined at compile time. In case of a mismatch, the application should abandon trying to use the fanotify file descriptor.</dd> 
<dt><i>reserved</i></dt> 
<dd>This field is not used.</dd> 
<dt><i>metadata_len</i></dt> 
<dd>This is the size of the structure. The field was introduced to facilitate the implementation of optional headers per event type. No such optional headers exist in the current implementation.</dd> 
<dt><i>mask</i></dt> 
<dd>This is a bit mask describing the event (see below).</dd> 
<dt><i>fd</i></dt> 
<dd>This is an open file descriptor for the object being accessed, or <b>FAN_NOFD</b> if a queue overflow occurred. With an fanotify group that identifies filesystem objects by file handles, applications should expect this value to be set to <b>FAN_NOFD</b> for each event that is received. The file descriptor can be used to access the contents of the monitored file or directory. The reading application is responsible for closing this file descriptor.</dd>
<dd>When calling <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2), the caller may specify (via the <i>event_f_flags</i> argument) various file status flags that are to be set on the open file description that corresponds to this file descriptor. In addition, the (kernel-internal) <b>FMODE_NONOTIFY</b> file status flag is set on the open file description. This flag suppresses fanotify event generation. Hence, when the receiver of the fanotify event accesses the notified file or directory using this file descriptor, no additional events will be created.</dd> 
 
<dd>When an fanotify group is initialized using <b>FAN_REPORT_FD_ERROR</b>, this field will contain a negative error value in case a file descriptor could not be opened and in case of a queue overflow, the value will be <b>-EBADF</b>.</dd></dl>
<dl> 
<dt><i>pid</i></dt> 
<dd>If flag <b>FAN_REPORT_TID</b> was set in <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2), this is the TID of the thread that caused the event. Otherwise, this the PID of the process that caused the event.</dd>
</dl>
<p>A program listening to fanotify events can compare this PID to the PID returned by <b><a href="/docs/linux/man/2-getpid/">getpid</a></b>(2), to determine whether the event is caused by the listener itself, or is due to a file access by another process.</p>
<p>The bit mask in <i>mask</i> indicates which events have occurred for a single filesystem object. Multiple bits may be set in this mask, if more than one event occurred for the monitored filesystem object. In particular, consecutive events for the same filesystem object and originating from the same process may be merged into a single event, with the exception that two permission events are never merged into one queue entry.</p>
<p>The bits that may appear in <i>mask</i> are as follows:</p>
<dl> 
<dt><b>FAN_ACCESS</b></dt> 
<dd>A file or a directory (but see BUGS) was accessed (read).</dd> 
<dt><b>FAN_OPEN</b></dt> 
<dd>A file or a directory was opened.</dd> 
<dt><b>FAN_OPEN_EXEC</b></dt> 
<dd>A file was opened with the intent to be executed. See NOTES in <b><a href="/docs/linux/man/2-fanotify_mark/">fanotify_mark</a></b>(2) for additional details.</dd> 
<dt><b>FAN_ATTRIB</b></dt> 
<dd>A file or directory metadata was changed.</dd> 
<dt><b>FAN_CREATE</b></dt> 
<dd>A child file or directory was created in a watched parent.</dd> 
<dt><b>FAN_DELETE</b></dt> 
<dd>A child file or directory was deleted in a watched parent.</dd> 
<dt><b>FAN_DELETE_SELF</b></dt> 
<dd>A watched file or directory was deleted.</dd> 
<dt><b>FAN_RENAME</b></dt> 
<dd>A file or directory has been moved to or from a watched parent directory.</dd> 
<dt><b>FAN_MOVED_FROM</b></dt> 
<dd>A file or directory has been moved from a watched parent directory.</dd> 
<dt><b>FAN_MOVED_TO</b></dt> 
<dd>A file or directory has been moved to a watched parent directory.</dd> 
<dt><b>FAN_MOVE_SELF</b></dt> 
<dd>A watched file or directory was moved.</dd> 
<dt><b>FAN_MODIFY</b></dt> 
<dd>A file was modified.</dd> 
<dt><b>FAN_CLOSE_WRITE</b></dt> 
<dd>A file that was opened for writing (<b>O_WRONLY</b> or <b>O_RDWR</b>) was closed.</dd> 
<dt><b>FAN_CLOSE_NOWRITE</b></dt> 
<dd>A file or directory that was opened read-only (<b>O_RDONLY</b>) was closed.</dd> 
<dt><b>FAN_MNT_ATTACH</b></dt> 
<dd>A mount was attached to mount namespace.</dd> 
<dt><b>FAN_MNT_DETACH</b></dt> 
<dd>A mount was detached from mount namespace.</dd> 
<dt><b>FAN_FS_ERROR</b></dt> 
<dd>A filesystem error was detected.</dd> 
<dt><b>FAN_Q_OVERFLOW</b></dt> 
<dd>The event queue exceeded the limit on number of events. This limit can be overridden by specifying the <b>FAN_UNLIMITED_QUEUE</b> flag when calling <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2).</dd> 
<dt><b>FAN_ACCESS_PERM</b></dt> 
<dd>An application wants to read a file or directory, for example using <b><a href="/docs/linux/man/2-read/">read</a></b>(2) or <b><a href="/docs/linux/man/2-readdir/">readdir</a></b>(2). The reader must write a response (as described below) that determines whether the permission to access the filesystem object shall be granted.</dd> 
<dt><b>FAN_OPEN_PERM</b></dt> 
<dd>An application wants to open a file or directory. The reader must write a response that determines whether the permission to open the filesystem object shall be granted.</dd> 
<dt><b>FAN_OPEN_EXEC_PERM</b></dt> 
<dd>An application wants to open a file for execution. The reader must write a response that determines whether the permission to open the filesystem object for execution shall be granted. See NOTES in <b><a href="/docs/linux/man/2-fanotify_mark/">fanotify_mark</a></b>(2) for additional details.</dd>
</dl>
<p>To check for any close event, the following bit mask may be used:</p>
<dl> 
<dt><b>FAN_CLOSE</b></dt> 
<dd>A file was closed. This is a synonym for:</dd>
<dd><pre>FAN_CLOSE_WRITE | FAN_CLOSE_NOWRITE
    </pre> </dd></dl>
<p>To check for any move event, the following bit mask may be used:</p>
<dl> 
<dt><b>FAN_MOVE</b></dt> 
<dd>A file or directory was moved. This is a synonym for:</dd>
<dd><pre>FAN_MOVED_FROM | FAN_MOVED_TO
    </pre> </dd></dl>
<p>The following bits may appear in <i>mask</i> only in conjunction with other event type bits:</p>
<dl> 
<dt><b>FAN_ONDIR</b></dt> 
<dd>The events described in the <i>mask</i> have occurred on a directory object. Reporting events on directories requires setting this flag in the mark mask. See <b><a href="/docs/linux/man/2-fanotify_mark/">fanotify_mark</a></b>(2) for additional details. The <b>FAN_ONDIR</b> flag is reported in an event mask only if the fanotify group identifies filesystem objects by file handles.</dd>
</dl>
<p>Information records that are supplied alongside the generic <i>fanotify_event_metadata</i> structure will always contain a nested structure of type <i>fanotify_event_info_header</i>. The fields of the <i>fanotify_event_info_header</i> are as follows:</p>
<dl> 
<dt><i>info_type</i></dt> 
<dd>A unique integer value representing the type of information record object received for an event. The value of this field can be set to one of the following.</dd>
</dl> <dl> 
<dt><b>FAN_EVENT_INFO_TYPE_FID</b></dt> 
 
<dt><b>FAN_EVENT_INFO_TYPE_DFID</b></dt> 
 
<dt><b>FAN_EVENT_INFO_TYPE_DFID_NAME</b></dt> 
 
<dt><b>FAN_EVENT_INFO_TYPE_PIDFD</b></dt> 
 
<dt><b>FAN_EVENT_INFO_TYPE_ERROR</b></dt> 
 
<dt><b>FAN_EVENT_INFO_TYPE_RANGE</b></dt> 
 
<dt><b>FAN_EVENT_INFO_TYPE_MNT</b></dt> 

<dd>The value set for this field is dependent on the flags that have been supplied to <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2). Refer to the field details of each information record object type below to understand the different cases in which the <i>info_type</i> values can be set.</dd></dl>
<dl> 
<dt><i>pad</i></dt> 
<dd>This field is currently not used by any information record object type and therefore is set to zero.</dd> 
<dt><i>len</i></dt> 
<dd>The value of <i>len</i> is set to the size of the information record object, including the <i>fanotify_event_info_header</i>. The total size of all additional information records is not expected to be larger than (<i>event_len</i> - <i>metadata_len</i>).</dd>
</dl>
<p>The fields of the <i>fanotify_event_info_fid</i> structure are as follows:</p>
<dl> 
<dt><i>hdr</i></dt> 
<dd>This is a structure of type <i>fanotify_event_info_header</i>. For example, when an fanotify file descriptor is created using <b>FAN_REPORT_FID</b>, a single information record is expected to be attached to the event with <i>info_type</i> field value of <b>FAN_EVENT_INFO_TYPE_FID</b>. When an fanotify file descriptor is created using the combination of <b>FAN_REPORT_FID</b> and <b>FAN_REPORT_DIR_FID</b>, there may be two information records attached to the event: one with <i>info_type</i> field value of <b>FAN_EVENT_INFO_TYPE_DFID</b>, identifying a parent directory object, and one with <i>info_type</i> field value of <b>FAN_EVENT_INFO_TYPE_FID</b>, identifying a child object. Note that for the directory entry modification events <b>FAN_CREATE</b>, <b>FAN_DELETE</b>, <b>FAN_MOVE</b>, and <b>FAN_RENAME</b>, an information record identifying the created/deleted/moved child object is reported only if an fanotify group was initialized with the flag <b>FAN_REPORT_TARGET_FID</b>.</dd> 
<dt><i>fsid</i></dt> 
<dd>This is a unique identifier of the filesystem containing the object associated with the event. It is a structure of type <i>__kernel_fsid_t</i> and contains the same value as <i>f_fsid</i> when calling <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2). Note that some filesystems (e.g., <b><a href="/docs/linux/man/4-fuse/">fuse</a></b>(4)) report zero <i>fsid</i>. In these cases, it is not possible to use <i>fsid</i> to associate the event with a specific filesystem instance, so monitoring different filesystem instances that report zero <i>fsid</i> with the same fanotify group is not supported.</dd> 
<dt><i>handle</i></dt> 
<dd>This field contains a variable-size structure of type <i>struct file_handle</i>. It is an opaque handle that corresponds to a specified object on a filesystem as returned by <b><a href="/docs/linux/man/2-name_to_handle_at/">name_to_handle_at</a></b>(2). It can be used to uniquely identify a file on a filesystem and can be passed as an argument to <b><a href="/docs/linux/man/2-open_by_handle_at/">open_by_handle_at</a></b>(2). If the value of <i>info_type</i> field is <b>FAN_EVENT_INFO_TYPE_DFID_NAME</b>, the file handle is followed by a null terminated string that identifies the created/deleted/moved directory entry name. For other events such as <b>FAN_OPEN</b>, <b>FAN_ATTRIB</b>, <b>FAN_DELETE_SELF</b>, and <b>FAN_MOVE_SELF</b>, if the value of <i>info_type</i> field is <b>FAN_EVENT_INFO_TYPE_FID</b>, the <i>handle</i> identifies the object correlated to the event. If the value of <i>info_type</i> field is <b>FAN_EVENT_INFO_TYPE_DFID</b>, the <i>handle</i> identifies the directory object correlated to the event or the parent directory of a non-directory object correlated to the event. If the value of <i>info_type</i> field is <b>FAN_EVENT_INFO_TYPE_DFID_NAME</b>, the <i>handle</i> identifies the same directory object that would be reported with <b>FAN_EVENT_INFO_TYPE_DFID</b> and the file handle is followed by a null terminated string that identifies the name of a directory entry in that directory, or '.' to identify the directory object itself.</dd>
</dl>
<p>The fields of the <i>fanotify_event_info_pidfd</i> structure are as follows:</p>
<dl> 
<dt><i>hdr</i></dt> 
<dd>This is a structure of type <i>fanotify_event_info_header</i>. When an fanotify group is initialized using <b>FAN_REPORT_PIDFD</b>, the <i>info_type</i> field value of the <i>fanotify_event_info_header</i> is set to <b>FAN_EVENT_INFO_TYPE_PIDFD</b>.</dd> 
<dt><i>pidfd</i></dt> 
<dd>This is a process file descriptor that refers to the process responsible for generating the event. The returned process file descriptor is no different from one which could be obtained manually if <b><a href="/docs/linux/man/2-pidfd_open/">pidfd_open</a></b>(2) were to be called on <i>fanotify_event_metadata.pid</i>. In the instance that an error is encountered during pidfd creation, one of two possible error types represented by a negative integer value may be returned in this <i>pidfd</i> field. In cases where the process responsible for generating the event has terminated prior to the event listener being able to read events from the notification queue, <b>FAN_NOPIDFD</b> is returned. The pidfd creation for an event is only performed at the time the events are read from the notification queue. All other possible pidfd creation failures are represented by <b>FAN_EPIDFD</b>. Once the event listener has dealt with an event and the pidfd is no longer required, the pidfd should be closed via <b><a href="/docs/linux/man/2-close/">close</a></b>(2).</dd>
<dd>When an fanotify group is initialized using <b>FAN_REPORT_FD_ERROR</b>, this field will contain a negative error value in case a pidfd creation failure and in case of a terminated process, the value will be <b>-ESRCH</b>.</dd></dl>
<p>The fields of the <i>fanotify_event_info_mnt</i> structure are as follows:</p>
<dl> 
<dt><i>.hdr</i></dt> 
<dd>This is a structure of type <i>fanotify_event_info_header</i>. The <i>.info_type</i> field is set to <b>FAN_EVENT_INFO_TYPE_MNT</b>.</dd> 
<dt><i>.mnt_id</i></dt> 
<dd>Identifies the mount associated with the event. It is a 64-bit unique mount id as the one returned by <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2) with the <b>STATX_MNT_ID_UNIQUE</b> flag.</dd>
</dl>
<p>The fields of the <i>fanotify_event_info_error</i> structure are as follows:</p>
<dl> 
<dt><i>hdr</i></dt> 
<dd>This is a structure of type <i>fanotify_event_info_header</i>. The <i>info_type</i> field is set to <b>FAN_EVENT_INFO_TYPE_ERROR</b>.</dd> 
<dt><i>error</i></dt> 
<dd>Identifies the type of error that occurred.</dd> 
<dt><i>error_count</i></dt> 
<dd>This is a counter of the number of errors suppressed since the last error was read.</dd>
</dl>
<p>The fields of the <i>fanotify_event_info_range</i> structure are as follows:</p>
<dl> 
<dt><i>hdr</i></dt> 
<dd>This is a structure of type <i>fanotify_event_info_header</i>. The <i>info_type</i> field is set to <b>FAN_EVENT_INFO_TYPE_RANGE</b>.</dd> 
<dt><i>count</i></dt> 
<dd>The number of bytes being read or written to the file.</dd> 
<dt><i>offset</i></dt> 
<dd>The offset from which bytes are read or written to the file.</dd>
</dl>
<p>The following macros are provided to iterate over a buffer containing fanotify event metadata returned by a <b><a href="/docs/linux/man/2-read/">read</a></b>(2) from an fanotify file descriptor:</p>
<dl> 
<dt><b>FAN_EVENT_OK(meta, size)</b></dt> 
<dd>This macro checks the remaining size <i>size</i> of the buffer <i>meta</i> against the size of the metadata structure and the <i>event_len</i> field of the first metadata structure in the buffer.</dd> 
<dt><b>FAN_EVENT_NEXT(meta, size)</b></dt> 
<dd>This macro uses the size indicated in the <i>event_len</i> field of the metadata structure pointed to by <i>meta</i> to calculate the address of the next metadata structure that follows <i>meta</i>. <i>size</i> is the number of bytes of metadata that currently remain in the buffer. The macro returns a pointer to the next metadata structure that follows <i>meta</i>, and reduces <i>size</i> by the number of bytes in the metadata structure that has been skipped over (i.e., it subtracts <i>meta-&gt;event_len</i> from <i>size</i>).</dd>
</dl>
<p>In addition, there is:</p>
<dl> 
<dt><b>FAN_EVENT_METADATA_LEN</b></dt> 
<dd>This macro returns the size (in bytes) of the structure <i>fanotify_event_metadata</i>. This is the minimum size (and currently the only size) of any event metadata.</dd>
</dl> <h3>Monitoring an fanotify file descriptor for events</h3>
<p>When an fanotify event occurs, the fanotify file descriptor indicates as readable when passed to <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), or <b><a href="/docs/linux/man/2-select/">select</a></b>(2).</p> <h3>Dealing with permission events</h3>
<p>For permission events, the application must <b><a href="/docs/linux/man/2-write/">write</a></b>(2) a structure of the following form to the fanotify file descriptor:</p>

<pre>struct fanotify_response {
    __s32 fd;
    __u32 response;
};
</pre><p>The fields of this structure are as follows:</p>
<dl> 
<dt><i>fd</i></dt> 
<dd>This is the file descriptor from the structure <i>fanotify_event_metadata</i>.</dd> 
<dt><i>response</i></dt> 
<dd>This field indicates whether or not the permission is to be granted. Its value must contain either the flag <b>FAN_ALLOW</b> to allow the file operation or <b>FAN_DENY</b> to deny the file operation.</dd>
</dl>
<p>If access is denied, the requesting application call will receive an <b>EPERM</b> error. Since Linux 6.13, if a notification group is initialized with class <b>FAN_CLASS_PRE_CONTENT</b>, the file operation can be denied with errors other than <b>EPERM</b>. For example, for the requesting application to get the <b>EIO</b> error, the event listener can write the response <b>FAN_DENY_ERRNO</b>(<b>EIO</b>). At the time of writing, only the following error values could be returned to the application with <b>FAN_DENY_ERRNO</b>(<i>e</i>) macro: <b>EPERM</b>, <b>EIO</b>, <b>EBUSY</b>, <b>ETXTBSY</b>, <b>EAGAIN</b>, <b>ENOSPC</b>, <b>EDQUOT</b>.</p>
<p>Additionally, if the notification group has been created with the <b>FAN_ENABLE_AUDIT</b> flag, then the <b>FAN_AUDIT</b> flag can be set in the <i>response</i> field. In that case, the audit subsystem will log information about the access decision to the audit logs.</p>
<p>Since Linux 6.3, the <b>FAN_INFO</b> flag can be set in the <i>.response</i> field. It indicates that an extra variable-length response record follows the <i>fanotify_response</i> structure. Extra response records start with a common header:</p>

<pre>struct fanotify_response_info_header {
    __u8 type;
    __u8 pad;
    __u16 len;
};
</pre><p>The value of <i>.type</i> determines the format of the extra response record.</p>
<dl> 
<dt><b>FAN_RESPONSE_INFO_AUDIT_RULE</b></dt> 
<dd>The following response record is expected with extra details for the audit log:</dd>
<dd><pre>struct fanotify_response_info_audit_rule {
    struct fanotify_response_info_header hdr;
    __u32 rule_number;
    __u32 subj_trust;
    __u32 obj_trust;
};
    </pre> </dd></dl> <h3>Monitoring filesystems for errors</h3>
<p>A single <b>FAN_FS_ERROR</b> event is stored per filesystem at once. Extra error messages are suppressed and accounted for in the <i>error_count</i> field of the existing <b>FAN_FS_ERROR</b> event record, but details about the errors are lost.</p>
<p>Errors reported by <b>FAN_FS_ERROR</b> are generic <i>errno</i> values, but not all kinds of error types are reported by all filesystems.</p>
<p>Errors not directly related to a file (i.e., super block corruption) are reported with an invalid <i>handle</i>. For these errors, the <i>handle</i> will have the field <i>handle_type</i> set to <b>FILEID_INVALID</b>, and the handle buffer size set to <b>0</b>.</p> <h3>Closing the fanotify file descriptor</h3>
<p>When all file descriptors referring to the fanotify notification group are closed, the fanotify group is released and its resources are freed for reuse by the kernel. Upon <b><a href="/docs/linux/man/2-close/">close</a></b>(2), outstanding permission events will be set to allowed.</p> <h3>/proc interfaces</h3>
<p>The file <i>/proc/</i>pid<i>/fdinfo/</i>fd contains information about fanotify marks for file descriptor <i>fd</i> of process <i>pid</i>. See <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) for details.</p>
<p>Since Linux 5.13 (and 5.10.220), the following interfaces can be used to control the amount of kernel resources consumed by fanotify:</p>
<dl> 
<dt><i>/proc/sys/fs/fanotify/max_queued_events</i></dt> 
<dd>The value in this file is used when an application calls <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2) to set an upper limit on the number of events that can be queued to the corresponding fanotify group. Events in excess of this limit are dropped, but an <b>FAN_Q_OVERFLOW</b> event is always generated. Prior to Linux kernel 5.13, the hardcoded limit was 16384 events.</dd> 
<dt><i>/proc/sys/fs/fanotify/max_user_group</i></dt> 
<dd>This specifies an upper limit on the number of fanotify groups that can be created per real user ID. Prior to Linux kernel 5.13, the hardcoded limit was 128 groups per user.</dd> 
<dt><i>/proc/sys/fs/fanotify/max_user_marks</i></dt> 
<dd>This specifies an upper limit on the number of fanotify marks that can be created per real user ID. Prior to Linux kernel 5.13, the hardcoded limit was 8192 marks per group (not per user).</dd>
</dl> <h2>ERRORS</h2>
<p>In addition to the usual errors for <b><a href="/docs/linux/man/2-read/">read</a></b>(2), the following errors can occur when reading from the fanotify file descriptor:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The buffer is too small to hold the event.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open files has been reached. See the description of <b>RLIMIT_NOFILE</b> in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2).</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached. See <i>/proc/sys/fs/file-max</i> in <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5).</dd> 
<dt><b>ETXTBSY</b></dt> 
<dd>This error is returned by <b><a href="/docs/linux/man/2-read/">read</a></b>(2) if <b>O_RDWR</b> or <b>O_WRONLY</b> was specified in the <i>event_f_flags</i> argument when calling <b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2) and an event occurred for a monitored file that is currently being executed.</dd>
</dl>
<p>In addition to the usual errors for <b><a href="/docs/linux/man/2-write/">write</a></b>(2), the following errors can occur when writing to the fanotify file descriptor:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Fanotify access permissions are not enabled in the kernel configuration or the value of <i>response</i> in the response structure is not valid.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The file descriptor <i>fd</i> in the response structure is not valid. This may occur when a response for the permission event has already been written.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>The fanotify API was introduced in Linux 2.6.36 and enabled in Linux 2.6.37. fdinfo support was added in Linux 3.8.</p> <h2>NOTES</h2>
<p>The fanotify API is available only if the kernel was built with the <b>CONFIG_FANOTIFY</b> configuration option enabled. In addition, fanotify permission handling is available only if the <b>CONFIG_FANOTIFY_ACCESS_PERMISSIONS</b> configuration option is enabled.</p> <h3>Limitations and caveats</h3>
<p>Fanotify reports only events that a user-space program triggers through the filesystem API. As a result, it does not catch remote events that occur on network filesystems.</p>
<p>The fanotify API does not report file accesses and modifications that may occur because of <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-msync/">msync</a></b>(2), and <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2).</p>
<p>Events for directories are created only if the directory itself is opened, read, and closed. Adding, removing, or changing children of a marked directory does not create events for the monitored directory itself.</p>
<p>Fanotify monitoring of directories is not recursive: to monitor subdirectories under a directory, additional marks must be created. The <b>FAN_CREATE</b> event can be used for detecting when a subdirectory has been created under a marked directory. An additional mark must then be set on the newly created subdirectory. This approach is racy, because it can lose events that occurred inside the newly created subdirectory, before a mark is added on that subdirectory. Monitoring mounts offers the capability to monitor a whole directory tree in a race-free manner. Monitoring filesystems offers the capability to monitor changes made from any mount of a filesystem instance in a race-free manner.</p>
<p>The event queue can overflow. In this case, events are lost.</p> <h2>BUGS</h2>
<p>Before Linux 3.19, <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) did not generate fanotify events. Since Linux 3.19, calls to <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) generate <b>FAN_MODIFY</b> events.</p>
<p>As of Linux 3.17, the following bugs exist:</p>
<dl> 
<dt>•</dt> 
<dd>On Linux, a filesystem object may be accessible through multiple paths, for example, a part of a filesystem may be remounted using the <i>--bind</i> option of <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8). A listener that marked a mount will be notified only of events that were triggered for a filesystem object using the same mount. Any other event will pass unnoticed.</dd> 
<dt>•</dt> 
<dd>When an event is generated, no check is made to see whether the user ID of the receiving process has authorization to read or write the file before passing a file descriptor for that file. This poses a security risk, when the <b>CAP_SYS_ADMIN</b> capability is set for programs executed by unprivileged users.</dd> 
<dt>•</dt> 
<dd>If a call to <b><a href="/docs/linux/man/2-read/">read</a></b>(2) processes multiple events from the fanotify queue and an error occurs, the return value will be the total size of the events successfully copied to the user-space buffer before the error occurred. The return value will not be -1, and <i>errno</i> will not be set. Thus, the reading application has no way to detect the error.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The two example programs below demonstrate the usage of the fanotify API.</p> <h3>Example program: fanotify_example.c</h3>
<p>The first program is an example of fanotify being used with its event object information passed in the form of a file descriptor. The program marks the mount passed as a command-line argument and waits for events of type <b>FAN_OPEN_PERM</b> and <b>FAN_CLOSE_WRITE</b>. When a permission event occurs, a <b>FAN_ALLOW</b> response is given.</p>
<p>The following shell session shows an example of running this program. This session involved editing the file <i>/home/user/temp/notes</i>. Before the file was opened, a <b>FAN_OPEN_PERM</b> event occurred. After the file was closed, a <b>FAN_CLOSE_WRITE</b> event occurred. Execution of the program ends when the user presses the ENTER key.</p>

<pre>#<b> ./fanotify_example /home</b>;
Press enter key to terminate.
Listening for events.
FAN_OPEN_PERM: File /home/user/temp/notes
FAN_CLOSE_WRITE: File /home/user/temp/notes
Listening for events stopped.
</pre><h3>Program source: fanotify_example.c</h3>

<pre>#define _GNU_SOURCE     /* Needed to get O_LARGEFILE definition */
#include &lt;errno.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;limits.h&gt;
#include &lt;poll.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/fanotify.h&gt;
#include &lt;unistd.h&gt;
/* Read all available fanotify events from the file descriptor 'fd'.  */
static void
handle_events(int fd)
{
    const struct fanotify_event_metadata *metadata;
    struct fanotify_event_metadata buf[200];
    ssize_t size;
    char path[PATH_MAX];
    ssize_t path_len;
    char procfd_path[PATH_MAX];
    struct fanotify_response response;
    /* Loop while events can be read from fanotify file descriptor.  */
    for (;;) {
        /* Read some events.  */
        size = read(fd, buf, sizeof(buf));
        if (size == -1 &amp;&amp; errno != EAGAIN) {
            perror(&quot;read&quot;);
            exit(EXIT_FAILURE);
        }
        /* Check if end of available data reached.  */
        if (size &lt;= 0)
            break;
        /* Point to the first event in the buffer.  */
        metadata = buf;
        /* Loop over all events in the buffer.  */
        while (FAN_EVENT_OK(metadata, size)) {
            /* Check that run-time and compile-time structures match.  */
            if (metadata-&gt;vers != FANOTIFY_METADATA_VERSION) {
                fprintf(stderr,
                        &quot;Mismatch of fanotify metadata version.\n&quot;);
                exit(EXIT_FAILURE);
            }
            /* metadata-&gt;fd contains either FAN_NOFD, indicating a
               queue overflow, or a file descriptor (a nonnegative
               integer).  Here, we simply ignore queue overflow.  */
            if (metadata-&gt;fd &gt;= 0) {
                /* Handle open permission event.  */
                if (metadata-&gt;mask &amp; FAN_OPEN_PERM) {
                    printf(&quot;FAN_OPEN_PERM: &quot;);
                    /* Allow file to be opened.  */
                    response.fd = metadata-&gt;fd;
                    response.response = FAN_ALLOW;
                    write(fd, &amp;response, sizeof(response));
                }
                /* Handle closing of writable file event.  */
                if (metadata-&gt;mask &amp; FAN_CLOSE_WRITE)
                    printf(&quot;FAN_CLOSE_WRITE: &quot;);
                /* Retrieve and print pathname of the accessed file.  */
                snprintf(procfd_path, sizeof(procfd_path),
                         &quot;/proc/self/fd/%d&quot;, metadata-&gt;fd);
                path_len = readlink(procfd_path, path,
                                    sizeof(path) - 1);
                if (path_len == -1) {
                    perror(&quot;readlink&quot;);
                    exit(EXIT_FAILURE);
                }
                path[path_len] = '\0';
                printf(&quot;File %s\n&quot;, path);
                /* Close the file descriptor of the event.  */
                close(metadata-&gt;fd);
            }
            /* Advance to next event.  */
            metadata = FAN_EVENT_NEXT(metadata, size);
        }
    }
}
int
main(int argc, char *argv[])
{
    char buf;
    int fd, poll_num;
    nfds_t nfds;
    struct pollfd fds[2];
    /* Check mount point is supplied.  */
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s MOUNT\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    printf(&quot;Press enter key to terminate.\n&quot;);
    /* Create the file descriptor for accessing the fanotify API.  */
    fd = fanotify_init(FAN_CLOEXEC | FAN_CLASS_CONTENT | FAN_NONBLOCK,
                       O_RDONLY | O_LARGEFILE);
    if (fd == -1) {
        perror(&quot;fanotify_init&quot;);
        exit(EXIT_FAILURE);
    }
    /* Mark the mount for:
       - permission events before opening files
       - notification events after closing a write-enabled
         file descriptor.  */
    if (fanotify_mark(fd, FAN_MARK_ADD | FAN_MARK_MOUNT,
                      FAN_OPEN_PERM | FAN_CLOSE_WRITE, AT_FDCWD,
                      argv[1]) == -1) {
        perror(&quot;fanotify_mark&quot;);
        exit(EXIT_FAILURE);
    }
    /* Prepare for polling.  */
    nfds = 2;
    fds[0].fd = STDIN_FILENO;       /* Console input */
    fds[0].events = POLLIN;
    fds[1].fd = fd;                 /* Fanotify input */
    fds[1].events = POLLIN;
    /* This is the loop to wait for incoming events.  */
    printf(&quot;Listening for events.\n&quot;);
    for (;;) {
        poll_num = poll(fds, nfds, -1);
        if (poll_num == -1) {
            if (errno == EINTR)     /* Interrupted by a signal */
                continue;           /* Restart poll() */
            perror(&quot;poll&quot;);         /* Unexpected error */
            exit(EXIT_FAILURE);
        }
        if (poll_num &gt; 0) {
            if (fds[0].revents &amp; POLLIN) {
                /* Console input is available: empty stdin and quit.  */
                while (read(STDIN_FILENO, &amp;buf, 1) &gt; 0 &amp;&amp; buf != '\n')
                    continue;
                break;
            }
            if (fds[1].revents &amp; POLLIN) {
                /* Fanotify events are available.  */
                handle_events(fd);
            }
        }
    }
    printf(&quot;Listening for events stopped.\n&quot;);
    exit(EXIT_SUCCESS);
}
</pre> <h3>Example program: fanotify_fid.c</h3>
<p>The second program is an example of fanotify being used with a group that identifies objects by file handles. The program marks the filesystem object that is passed as a command-line argument and waits until an event of type <b>FAN_CREATE</b> has occurred. The event mask indicates which type of filesystem object—either a file or a directory—was created. Once all events have been read from the buffer and processed accordingly, the program simply terminates.</p>
<p>The following shell sessions show two different invocations of this program, with different actions performed on a watched object.</p>
<p>The first session shows a mark being placed on <i>/home/user</i>. This is followed by the creation of a regular file, <i>/home/user/testfile.txt</i>. This results in a <b>FAN_CREATE</b> event being generated and reported against the file's parent watched directory object and with the created file name. Program execution ends once all events captured within the buffer have been processed.</p>

<pre>#<b> ./fanotify_fid /home/user</b>;
Listening for events.
FAN_CREATE (file created):
        Directory /home/user has been modified.
        Entry 'testfile.txt' is not a subdirectory.
All events processed successfully.  Program exiting.
$<b> touch /home/user/testfile.txt</b>;              # In another terminal
</pre><p>The second session shows a mark being placed on <i>/home/user</i>. This is followed by the creation of a directory, <i>/home/user/testdir</i>. This specific action results in a <b>FAN_CREATE</b> event being generated and is reported with the <b>FAN_ONDIR</b> flag set and with the created directory name.</p>

<pre>#<b> ./fanotify_fid /home/user</b>;
Listening for events.
FAN_CREATE | FAN_ONDIR (subdirectory created):
        Directory /home/user has been modified.
        Entry 'testdir' is a subdirectory.
All events processed successfully.  Program exiting.
$<b> mkdir -p /home/user/testdir</b>;          # In another terminal
</pre><h3>Program source: fanotify_fid.c</h3>

<pre>#define _GNU_SOURCE
#include &lt;errno.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;limits.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;sys/fanotify.h&gt;
#include &lt;unistd.h&gt;
#define BUF_SIZE 256
int
main(int argc, char *argv[])
{
    int fd, ret, event_fd, mount_fd;
    ssize_t size, path_len;
    char path[PATH_MAX];
    char procfd_path[PATH_MAX];
    char events_buf[BUF_SIZE];
    struct file_handle *file_handle;
    struct fanotify_event_metadata *metadata;
    struct fanotify_event_info_fid *fid;
    const char *file_name;
    struct stat sb;
    if (argc != 2) {
        fprintf(stderr, &quot;Invalid number of command line arguments.\n&quot;);
        exit(EXIT_FAILURE);
    }
    mount_fd = open(argv[1], O_DIRECTORY | O_RDONLY);
    if (mount_fd == -1) {
        perror(argv[1]);
        exit(EXIT_FAILURE);
    }
    /* Create an fanotify file descriptor with FAN_REPORT_DFID_NAME as
       a flag so that program can receive fid events with directory
       entry name.  */
    fd = fanotify_init(FAN_CLASS_NOTIF | FAN_REPORT_DFID_NAME, 0);
    if (fd == -1) {
        perror(&quot;fanotify_init&quot;);
        exit(EXIT_FAILURE);
    }
    /* Place a mark on the filesystem object supplied in argv[1].  */
    ret = fanotify_mark(fd, FAN_MARK_ADD | FAN_MARK_ONLYDIR,
                        FAN_CREATE | FAN_ONDIR,
                        AT_FDCWD, argv[1]);
    if (ret == -1) {
        perror(&quot;fanotify_mark&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;Listening for events.\n&quot;);
    /* Read events from the event queue into a buffer.  */
    size = read(fd, events_buf, sizeof(events_buf));
    if (size == -1 &amp;&amp; errno != EAGAIN) {
        perror(&quot;read&quot;);
        exit(EXIT_FAILURE);
    }
    /* Process all events within the buffer.  */
    for (metadata = (struct fanotify_event_metadata *) events_buf;
            FAN_EVENT_OK(metadata, size);
            metadata = FAN_EVENT_NEXT(metadata, size)) {
        fid = (struct fanotify_event_info_fid *) (metadata + 1);
        file_handle = (struct file_handle *) fid-&gt;handle;
        /* Ensure that the event info is of the correct type.  */
        if (fid-&gt;hdr.info_type == FAN_EVENT_INFO_TYPE_FID ||
            fid-&gt;hdr.info_type == FAN_EVENT_INFO_TYPE_DFID) {
            file_name = NULL;
        } else if (fid-&gt;hdr.info_type == FAN_EVENT_INFO_TYPE_DFID_NAME) {
            file_name = file_handle-&gt;f_handle +
                        file_handle-&gt;handle_bytes;
        } else {
            fprintf(stderr, &quot;Received unexpected event info type.\n&quot;);
            exit(EXIT_FAILURE);
        }
        if (metadata-&gt;mask == FAN_CREATE)
            printf(&quot;FAN_CREATE (file created):\n&quot;);
        if (metadata-&gt;mask == (FAN_CREATE | FAN_ONDIR))
            printf(&quot;FAN_CREATE | FAN_ONDIR (subdirectory created):\n&quot;);
	/* metadata-&gt;fd is set to FAN_NOFD when the group identifies
	   objects by file handles.  To obtain a file descriptor for
	   the file object corresponding to an event you can use the
	   struct file_handle that's provided within the
	   fanotify_event_info_fid in conjunction with the
	   open_by_handle_at(2) system call.  A check for ESTALE is
	   done to accommodate for the situation where the file handle
	   for the object was deleted prior to this system call.  */
        event_fd = open_by_handle_at(mount_fd, file_handle, O_RDONLY);
        if (event_fd == -1) {
            if (errno == ESTALE) {
                printf(&quot;File handle is no longer valid.  &quot;
                        &quot;File has been deleted\n&quot;);
                continue;
            } else {
                perror(&quot;open_by_handle_at&quot;);
                exit(EXIT_FAILURE);
            }
        }
        snprintf(procfd_path, sizeof(procfd_path), &quot;/proc/self/fd/%d&quot;,
                event_fd);
        /* Retrieve and print the path of the modified dentry.  */
        path_len = readlink(procfd_path, path, sizeof(path) - 1);
        if (path_len == -1) {
            perror(&quot;readlink&quot;);
            exit(EXIT_FAILURE);
        }
        path[path_len] = '\0';
        printf(&quot;\tDirectory '%s' has been modified.\n&quot;, path);
        if (file_name) {
            ret = fstatat(event_fd, file_name, &amp;sb, 0);
            if (ret == -1) {
                if (errno != ENOENT) {
                    perror(&quot;fstatat&quot;);
                    exit(EXIT_FAILURE);
                }
                printf(&quot;\tEntry '%s' does not exist.\n&quot;, file_name);
            } else if ((sb.st_mode &amp; S_IFMT) == S_IFDIR) {
                printf(&quot;\tEntry '%s' is a subdirectory.\n&quot;, file_name);
            } else {
                printf(&quot;\tEntry '%s' is not a subdirectory.\n&quot;,
                        file_name);
            }
        }
        /* Close associated file descriptor for this event.  */
        close(event_fd);
    }
    printf(&quot;All events processed successfully.  Program exiting.\n&quot;);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fanotify_init/">fanotify_init</a></b>(2), <b><a href="/docs/linux/man/2-fanotify_mark/">fanotify_mark</a></b>(2), <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7)</p>
