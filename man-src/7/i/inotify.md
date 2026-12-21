---
title: "inotify(7)"
name: "inotify"
section: "7"
letter: "i"
url: "/docs/linux/man/7-inotify/"
description: "inotify – monitoring filesystem events"
---

<p>inotify – monitoring filesystem events</p> <h2>DESCRIPTION</h2>
<p>The <i>inotify</i> API provides a mechanism for monitoring filesystem events. Inotify can be used to monitor individual files, or to monitor directories. When a directory is monitored, inotify will return events for the directory itself, and for files inside the directory.</p>
<p>The following system calls are used with this API:</p>
<dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/2-inotify_init/">inotify_init</a></b>(2) creates an inotify instance and returns a file descriptor referring to the inotify instance. The more recent <b><a href="/docs/linux/man/2-inotify_init1/">inotify_init1</a></b>(2) is like <b><a href="/docs/linux/man/2-inotify_init/">inotify_init</a></b>(2), but has a <i>flags</i> argument that provides access to some extra functionality.</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/2-inotify_add_watch/">inotify_add_watch</a></b>(2) manipulates the &quot;watch list&quot; associated with an inotify instance. Each item (&quot;watch&quot;) in the watch list specifies the pathname of a file or directory, along with some set of events that the kernel should monitor for the file referred to by that pathname. <b><a href="/docs/linux/man/2-inotify_add_watch/">inotify_add_watch</a></b>(2) either creates a new watch item, or modifies an existing watch. Each watch has a unique &quot;watch descriptor&quot;, an integer returned by <b><a href="/docs/linux/man/2-inotify_add_watch/">inotify_add_watch</a></b>(2) when the watch is created.</dd> 
<dt>•</dt> 
<dd>When events occur for monitored files and directories, those events are made available to the application as structured data that can be read from the inotify file descriptor using <b><a href="/docs/linux/man/2-read/">read</a></b>(2) (see below).</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/2-inotify_rm_watch/">inotify_rm_watch</a></b>(2) removes an item from an inotify watch list.</dd> 
<dt>•</dt> 
<dd>When all file descriptors referring to an inotify instance have been closed (using <b><a href="/docs/linux/man/2-close/">close</a></b>(2)), the underlying object and its resources are freed for reuse by the kernel; all associated watches are automatically freed.</dd>
</dl>
<p>With careful programming, an application can use inotify to efficiently monitor and cache the state of a set of filesystem objects. However, robust applications should allow for the fact that bugs in the monitoring logic or races of the kind described below may leave the cache inconsistent with the filesystem state. It is probably wise to do some consistency checking, and rebuild the cache when inconsistencies are detected.</p> <h3>Reading events from an inotify file descriptor</h3>
<p>To determine what events have occurred, an application <b><a href="/docs/linux/man/2-read/">read</a></b>(2)s from the inotify file descriptor. If no events have so far occurred, then, assuming a blocking file descriptor, <b><a href="/docs/linux/man/2-read/">read</a></b>(2) will block until at least one event occurs (unless interrupted by a signal, in which case the call fails with the error <b>EINTR</b>; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)).</p>
<p>Each successful <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns a buffer containing one or more of the following structures:</p>

<pre>struct inotify_event {
    int      wd;       /* Watch descriptor */
    uint32_t mask;     /* Mask describing event */
    uint32_t cookie;   /* Unique cookie associating related
                          events (for rename(2)) */
    uint32_t len;      /* Size of <i>name</i> field */
    char     name[];   /* Optional null-terminated name */
};
</pre><p><i>wd</i> identifies the watch for which this event occurs. It is one of the watch descriptors returned by a previous call to <b><a href="/docs/linux/man/2-inotify_add_watch/">inotify_add_watch</a></b>(2).</p>
<p><i>mask</i> contains bits that describe the event that occurred (see below).</p>
<p><i>cookie</i> is a unique integer that connects related events. Currently, this is used only for rename events, and allows the resulting pair of <b>IN_MOVED_FROM</b> and <b>IN_MOVED_TO</b> events to be connected by the application. For all other event types, <i>cookie</i> is set to 0.</p>
<p>The <i>name</i> field is present only when an event is returned for a file inside a watched directory; it identifies the filename within the watched directory. This filename is null-terminated, and may include further null bytes ('\0') to align subsequent reads to a suitable address boundary.</p>
<p>The <i>len</i> field counts all of the bytes in <i>name</i>, including the null bytes; the size of each <i>inotify_event</i> structure is thus <i>sizeof(struct inotify_event)+size</i>.</p>
<p>The behavior when the buffer given to <b><a href="/docs/linux/man/2-read/">read</a></b>(2) is too small to return information about the next event depends on the kernel version: before Linux 2.6.21, <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns 0; since Linux 2.6.21, <b><a href="/docs/linux/man/2-read/">read</a></b>(2) fails with the error <b>EINVAL</b>. Specifying a buffer of size</p>

<pre>sizeof(struct inotify_event) + NAME_MAX + 1
</pre><p>will be sufficient to read at least one event.</p> <h3>inotify events</h3>
<p>The <b><a href="/docs/linux/man/2-inotify_add_watch/">inotify_add_watch</a></b>(2) <i>mask</i> argument and the <i>mask</i> field of the <i>inotify_event</i> structure returned when <b><a href="/docs/linux/man/2-read/">read</a></b>(2)ing an inotify file descriptor are both bit masks identifying inotify events. The following bits can be specified in <i>mask</i> when calling <b><a href="/docs/linux/man/2-inotify_add_watch/">inotify_add_watch</a></b>(2) and may be returned in the <i>mask</i> field returned by <b><a href="/docs/linux/man/2-read/">read</a></b>(2):</p> <dl> 
<dt><b>IN_ACCESS</b> (+)</dt> 
<dd>File was accessed (e.g., <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2)).</dd> 
<dt><b>IN_ATTRIB</b> (*)</dt> 
<dd>Metadata changed—for example, permissions (e.g., <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2)), timestamps (e.g., <b><a href="/docs/linux/man/2-utimensat/">utimensat</a></b>(2)), extended attributes (<b><a href="/docs/linux/man/2-setxattr/">setxattr</a></b>(2)), link count (since Linux 2.6.25; e.g., for the target of <b><a href="/docs/linux/man/2-link/">link</a></b>(2) and for <b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2)), and user/group ID (e.g., <b><a href="/docs/linux/man/2-chown/">chown</a></b>(2)).</dd> 
<dt><b>IN_CLOSE_WRITE</b> (+)</dt> 
<dd>File opened for writing was closed.</dd> 
<dt><b>IN_CLOSE_NOWRITE</b> (*)</dt> 
<dd>File or directory not opened for writing was closed.</dd> 
<dt><b>IN_CREATE</b> (+)</dt> 
<dd>File/directory created in watched directory (e.g., <b><a href="/docs/linux/man/2-open/">open</a></b>(2) <b>O_CREAT</b>, <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2), <b><a href="/docs/linux/man/2-link/">link</a></b>(2), <b><a href="/docs/linux/man/2-symlink/">symlink</a></b>(2), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) on a UNIX domain socket).</dd> 
<dt><b>IN_DELETE</b> (+)</dt> 
<dd>File/directory deleted from watched directory.</dd> 
<dt><b>IN_DELETE_SELF</b></dt> 
<dd>Watched file/directory was itself deleted. (This event also occurs if an object is moved to another filesystem, since <b><a href="/docs/linux/man/1-mv/">mv</a></b>(1) in effect copies the file to the other filesystem and then deletes it from the original filesystem.) In addition, an <b>IN_IGNORED</b> event will subsequently be generated for the watch descriptor.</dd> 
<dt><b>IN_MODIFY</b> (+)</dt> 
<dd>File was modified (e.g., <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/2-truncate/">truncate</a></b>(2)).</dd> 
<dt><b>IN_MOVE_SELF</b></dt> 
<dd>Watched file/directory was itself moved.</dd> 
<dt><b>IN_MOVED_FROM</b> (+)</dt> 
<dd>Generated for the directory containing the old filename when a file is renamed.</dd> 
<dt><b>IN_MOVED_TO</b> (+)</dt> 
<dd>Generated for the directory containing the new filename when a file is renamed.</dd> 
<dt><b>IN_OPEN</b> (*)</dt> 
<dd>File or directory was opened.</dd>
</dl> <p>Inotify monitoring is inode-based: when monitoring a file (but not when monitoring the directory containing a file), an event can be generated for activity on any link to the file (in the same or a different directory).</p>
<p>When monitoring a directory:</p>
<dl> 
<dt>•</dt> 
<dd>the events marked above with an asterisk (*) can occur both for the directory itself and for objects inside the directory; and</dd> 
<dt>•</dt> 
<dd>the events marked with a plus sign (+) occur only for objects inside the directory (not for the directory itself).</dd>
</dl>
<p><i>Note</i>: when monitoring a directory, events are not generated for the files inside the directory when the events are performed via a pathname (i.e., a link) that lies outside the monitored directory.</p>
<p>When events are generated for objects inside a watched directory, the <i>name</i> field in the returned <i>inotify_event</i> structure identifies the name of the file within the directory.</p>
<p>The <b>IN_ALL_EVENTS</b> macro is defined as a bit mask of all of the above events. This macro can be used as the <i>mask</i> argument when calling <b><a href="/docs/linux/man/2-inotify_add_watch/">inotify_add_watch</a></b>(2).</p>
<p>Two additional convenience macros are defined:</p> <dl> 
<dt><b>IN_MOVE</b></dt> 
<dd>Equates to <b>IN_MOVED_FROM | IN_MOVED_TO</b>.</dd> 
<dt><b>IN_CLOSE</b></dt> 
<dd>Equates to <b>IN_CLOSE_WRITE | IN_CLOSE_NOWRITE</b>.</dd>
</dl> <p>The following further bits can be specified in <i>mask</i> when calling <b><a href="/docs/linux/man/2-inotify_add_watch/">inotify_add_watch</a></b>(2):</p> <dl> 
<dt><b>IN_DONT_FOLLOW</b> (since Linux 2.6.15)</dt> 
<dd>Don't dereference <i>pathname</i> if it is a symbolic link.</dd> 
<dt><b>IN_EXCL_UNLINK</b> (since Linux 2.6.36)</dt> 
<dd>By default, when watching events on the children of a directory, events are generated for children even after they have been unlinked from the directory. This can result in large numbers of uninteresting events for some applications (e.g., if watching <i>/tmp</i>, in which many applications create temporary files whose names are immediately unlinked). Specifying <b>IN_EXCL_UNLINK</b> changes the default behavior, so that events are not generated for children after they have been unlinked from the watched directory.</dd> 
<dt><b>IN_MASK_ADD</b></dt> 
<dd>If a watch instance already exists for the filesystem object corresponding to <i>pathname</i>, add (OR) the events in <i>mask</i> to the watch mask (instead of replacing the mask); the error <b>EINVAL</b> results if <b>IN_MASK_CREATE</b> is also specified.</dd> 
<dt><b>IN_ONESHOT</b></dt> 
<dd>Monitor the filesystem object corresponding to <i>pathname</i> for one event, then remove from watch list.</dd> 
<dt><b>IN_ONLYDIR</b> (since Linux 2.6.15)</dt> 
<dd>Watch <i>pathname</i> only if it is a directory; the error <b>ENOTDIR</b> results if <i>pathname</i> is not a directory. Using this flag provides an application with a race-free way of ensuring that the monitored object is a directory.</dd> 
<dt><b>IN_MASK_CREATE</b> (since Linux 4.18)</dt> 
<dd>Watch <i>pathname</i> only if it does not already have a watch associated with it; the error <b>EEXIST</b> results if <i>pathname</i> is already being watched.</dd>
<dd>Using this flag provides an application with a way of ensuring that new watches do not modify existing ones. This is useful because multiple paths may refer to the same inode, and multiple calls to <b><a href="/docs/linux/man/2-inotify_add_watch/">inotify_add_watch</a></b>(2) without this flag may clobber existing watch masks.</dd></dl> <p>The following bits may be set in the <i>mask</i> field returned by <b><a href="/docs/linux/man/2-read/">read</a></b>(2):</p> <dl> 
<dt><b>IN_IGNORED</b></dt> 
<dd>Watch was removed explicitly (<b><a href="/docs/linux/man/2-inotify_rm_watch/">inotify_rm_watch</a></b>(2)) or automatically (file was deleted, or filesystem was unmounted). See also BUGS.</dd> 
<dt><b>IN_ISDIR</b></dt> 
<dd>Subject of this event is a directory.</dd> 
<dt><b>IN_Q_OVERFLOW</b></dt> 
<dd>Event queue overflowed (<i>wd</i> is -1 for this event).</dd> 
<dt><b>IN_UNMOUNT</b></dt> 
<dd>Filesystem containing watched object was unmounted. In addition, an <b>IN_IGNORED</b> event will subsequently be generated for the watch descriptor.</dd>
</dl> <h3>Examples</h3>
<p>Suppose an application is watching the directory <i>dir</i> and the file <i>dir/myfile</i> for all events. The examples below show some events that will be generated for these two objects.</p> <dl> 
<dt>fd = open(&quot;dir/myfile&quot;, O_RDWR);</dt> 
<dd>Generates <b>IN_OPEN</b> events for both <i>dir</i> and <i>dir/myfile</i>.</dd> 
<dt>read(fd, buf, count);</dt> 
<dd>Generates <b>IN_ACCESS</b> events for both <i>dir</i> and <i>dir/myfile</i>.</dd> 
<dt>write(fd, buf, count);</dt> 
<dd>Generates <b>IN_MODIFY</b> events for both <i>dir</i> and <i>dir/myfile</i>.</dd> 
<dt>fchmod(fd, mode);</dt> 
<dd>Generates <b>IN_ATTRIB</b> events for both <i>dir</i> and <i>dir/myfile</i>.</dd> 
<dt>close(fd);</dt> 
<dd>Generates <b>IN_CLOSE_WRITE</b> events for both <i>dir</i> and <i>dir/myfile</i>.</dd>
</dl> <p>Suppose an application is watching the directories <i>dir1</i> and <i>dir2</i>, and the file <i>dir1/myfile</i>. The following examples show some events that may be generated.</p> <dl> 
<dt>link(&quot;dir1/myfile&quot;, &quot;dir2/new&quot;);</dt> 
<dd>Generates an <b>IN_ATTRIB</b> event for <i>myfile</i> and an <b>IN_CREATE</b> event for <i>dir2</i>.</dd> 
<dt>rename(&quot;dir1/myfile&quot;, &quot;dir2/myfile&quot;);</dt> 
<dd>Generates an <b>IN_MOVED_FROM</b> event for <i>dir1</i>, an <b>IN_MOVED_TO</b> event for <i>dir2</i>, and an <b>IN_MOVE_SELF</b> event for <i>myfile</i>. The <b>IN_MOVED_FROM</b> and <b>IN_MOVED_TO</b> events will have the same <i>cookie</i> value.</dd>
</dl> <p>Suppose that <i>dir1/xx</i> and <i>dir2/yy</i> are (the only) links to the same file, and an application is watching <i>dir1</i>, <i>dir2</i>, <i>dir1/xx</i>, and <i>dir2/yy</i>. Executing the following calls in the order given below will generate the following events:</p> <dl> 
<dt>unlink(&quot;dir2/yy&quot;);</dt> 
<dd>Generates an <b>IN_ATTRIB</b> event for <i>xx</i> (because its link count changes) and an <b>IN_DELETE</b> event for <i>dir2</i>.</dd> 
<dt>unlink(&quot;dir1/xx&quot;);</dt> 
<dd>Generates <b>IN_ATTRIB</b>, <b>IN_DELETE_SELF</b>, and <b>IN_IGNORED</b> events for <i>xx</i>, and an <b>IN_DELETE</b> event for <i>dir1</i>.</dd>
</dl> <p>Suppose an application is watching the directory <i>dir</i> and (the empty) directory <i>dir/subdir</i>. The following examples show some events that may be generated.</p> <dl> 
<dt>mkdir(&quot;dir/new&quot;, mode);</dt> 
<dd>Generates an <b>IN_CREATE | IN_ISDIR</b> event for <i>dir</i>.</dd> 
<dt>rmdir(&quot;dir/subdir&quot;);</dt> 
<dd>Generates <b>IN_DELETE_SELF</b> and <b>IN_IGNORED</b> events for <i>subdir</i>, and an <b>IN_DELETE | IN_ISDIR</b> event for <i>dir</i>.</dd>
</dl> <h3>/proc interfaces</h3>
<p>The following interfaces can be used to limit the amount of kernel memory consumed by inotify:</p>
<dl> 
<dt><i>/proc/sys/fs/inotify/max_queued_events</i></dt> 
<dd>The value in this file is used when an application calls <b><a href="/docs/linux/man/2-inotify_init/">inotify_init</a></b>(2) to set an upper limit on the number of events that can be queued to the corresponding inotify instance. Events in excess of this limit are dropped, but an <b>IN_Q_OVERFLOW</b> event is always generated.</dd> 
<dt><i>/proc/sys/fs/inotify/max_user_instances</i></dt> 
<dd>This specifies an upper limit on the number of inotify instances that can be created per real user ID.</dd> 
<dt><i>/proc/sys/fs/inotify/max_user_watches</i></dt> 
<dd>This specifies an upper limit on the number of watches that can be created per real user ID.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Inotify was merged into Linux 2.6.13. The required library interfaces were added in glibc 2.4. (<b>IN_DONT_FOLLOW</b>, <b>IN_MASK_ADD</b>, and <b>IN_ONLYDIR</b> were added in glibc 2.5.)</p> <h2>NOTES</h2>
<p>Inotify file descriptors can be monitored using <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), and <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7). When an event is available, the file descriptor indicates as readable.</p>
<p>Since Linux 2.6.25, signal-driven I/O notification is available for inotify file descriptors; see the discussion of <b>F_SETFL</b> (for setting the <b>O_ASYNC</b> flag), <b>F_SETOWN</b>, and <b>F_SETSIG</b> in <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2). The <i>siginfo_t</i> structure (described in <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2)) that is passed to the signal handler has the following fields set: <i>si_fd</i> is set to the inotify file descriptor number; <i>si_signo</i> is set to the signal number; <i>si_code</i> is set to <b>POLL_IN</b>; and <b>POLLIN</b> is set in <i>si_band</i>.</p>
<p>If successive output inotify events produced on the inotify file descriptor are identical (same <i>wd</i>, <i>mask</i>, <i>cookie</i>, and <i>name</i>), then they are coalesced into a single event if the older event has not yet been read (but see BUGS). This reduces the amount of kernel memory required for the event queue, but also means that an application can't use inotify to reliably count file events.</p>
<p>The events returned by reading from an inotify file descriptor form an ordered queue. Thus, for example, it is guaranteed that when renaming from one directory to another, events will be produced in the correct order on the inotify file descriptor.</p>
<p>The set of watch descriptors that is being monitored via an inotify file descriptor can be viewed via the entry for the inotify file descriptor in the process's <i>/proc/</i>pid<i>/fdinfo</i> directory. See <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) for further details. The <b>FIONREAD</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) returns the number of bytes available to read from an inotify file descriptor.</p> <h3>Limitations and caveats</h3>
<p>The inotify API provides no information about the user or process that triggered the inotify event. In particular, there is no easy way for a process that is monitoring events via inotify to distinguish events that it triggers itself from those that are triggered by other processes.</p>
<p>Inotify reports only events that a user-space program triggers through the filesystem API. As a result, it does not catch remote events that occur on network filesystems. (Applications must fall back to polling the filesystem to catch such events.) Furthermore, various pseudo-filesystems such as <i>/proc</i>, <i>/sys</i>, and <i>/dev/pts</i> are not monitorable with inotify.</p>
<p>The inotify API does not report file accesses and modifications that may occur because of <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-msync/">msync</a></b>(2), and <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2).</p>
<p>The inotify API identifies affected files by filename. However, by the time an application processes an inotify event, the filename may already have been deleted or renamed.</p>
<p>The inotify API identifies events via watch descriptors. It is the application's responsibility to cache a mapping (if one is needed) between watch descriptors and pathnames. Be aware that directory renamings may affect multiple cached pathnames.</p>
<p>Inotify monitoring of directories is not recursive: to monitor subdirectories under a directory, additional watches must be created. This can take a significant amount time for large directory trees.</p>
<p>If monitoring an entire directory subtree, and a new subdirectory is created in that tree or an existing directory is renamed into that tree, be aware that by the time you create a watch for the new subdirectory, new files (and subdirectories) may already exist inside the subdirectory. Therefore, you may want to scan the contents of the subdirectory immediately after adding the watch (and, if desired, recursively add watches for any subdirectories that it contains).</p>
<p>Note that the event queue can overflow. In this case, events are lost. Robust applications should handle the possibility of lost events gracefully. For example, it may be necessary to rebuild part or all of the application cache. (One simple, but possibly expensive, approach is to close the inotify file descriptor, empty the cache, create a new inotify file descriptor, and then re-create watches and cache entries for the objects to be monitored.)</p>
<p>If a filesystem is mounted on top of a monitored directory, no event is generated, and no events are generated for objects immediately under the new mount point. If the filesystem is subsequently unmounted, events will subsequently be generated for the directory and the objects it contains.</p> <h3>Dealing with rename() events</h3>
<p>As noted above, the <b>IN_MOVED_FROM</b> and <b>IN_MOVED_TO</b> event pair that is generated by <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2) can be matched up via their shared cookie value. However, the task of matching has some challenges.</p>
<p>These two events are usually consecutive in the event stream available when reading from the inotify file descriptor. However, this is not guaranteed. If multiple processes are triggering events for monitored objects, then (on rare occasions) an arbitrary number of other events may appear between the <b>IN_MOVED_FROM</b> and <b>IN_MOVED_TO</b> events. Furthermore, it is not guaranteed that the event pair is atomically inserted into the queue: there may be a brief interval where the <b>IN_MOVED_FROM</b> has appeared, but the <b>IN_MOVED_TO</b> has not.</p>
<p>Matching up the <b>IN_MOVED_FROM</b> and <b>IN_MOVED_TO</b> event pair generated by <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2) is thus inherently racy. (Don't forget that if an object is renamed outside of a monitored directory, there may not even be an <b>IN_MOVED_TO</b> event.) Heuristic approaches (e.g., assume the events are always consecutive) can be used to ensure a match in most cases, but will inevitably miss some cases, causing the application to perceive the <b>IN_MOVED_FROM</b> and <b>IN_MOVED_TO</b> events as being unrelated. If watch descriptors are destroyed and re-created as a result, then those watch descriptors will be inconsistent with the watch descriptors in any pending events. (Re-creating the inotify file descriptor and rebuilding the cache may be useful to deal with this scenario.)</p>
<p>Applications should also allow for the possibility that the <b>IN_MOVED_FROM</b> event was the last event that could fit in the buffer returned by the current call to <b><a href="/docs/linux/man/2-read/">read</a></b>(2), and the accompanying <b>IN_MOVED_TO</b> event might be fetched only on the next <b><a href="/docs/linux/man/2-read/">read</a></b>(2), which should be done with a (small) timeout to allow for the fact that insertion of the <b>IN_MOVED_FROM</b>+<b>IN_MOVED_TO</b> event pair is not atomic, and also the possibility that there may not be any <b>IN_MOVED_TO</b> event.</p> <h2>BUGS</h2>
<p>Before Linux 3.19, <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) did not create any inotify events. Since Linux 3.19, calls to <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) generate <b>IN_MODIFY</b> events.</p>
<p>Before Linux 2.6.16, the <b>IN_ONESHOT</b> <i>mask</i> flag does not work.</p>
<p>As originally designed and implemented, the <b>IN_ONESHOT</b> flag did not cause an <b>IN_IGNORED</b> event to be generated when the watch was dropped after one event. However, as an unintended effect of other changes, since Linux 2.6.36, an <b>IN_IGNORED</b> event is generated in this case.</p>
<p>Before Linux 2.6.25, the kernel code that was intended to coalesce successive identical events (i.e., the two most recent events could potentially be coalesced if the older had not yet been read) instead checked if the most recent event could be coalesced with the <i>oldest</i> unread event.</p>
<p>When a watch descriptor is removed by calling <b><a href="/docs/linux/man/2-inotify_rm_watch/">inotify_rm_watch</a></b>(2) (or because a watch file is deleted or the filesystem that contains it is unmounted), any pending unread events for that watch descriptor remain available to read. As watch descriptors are subsequently allocated with <b><a href="/docs/linux/man/2-inotify_add_watch/">inotify_add_watch</a></b>(2), the kernel cycles through the range of possible watch descriptors (1 to <b>INT_MAX</b>) incrementally. When allocating a free watch descriptor, no check is made to see whether that watch descriptor number has any pending unread events in the inotify queue. Thus, it can happen that a watch descriptor is reallocated even when pending unread events exist for a previous incarnation of that watch descriptor number, with the result that the application might then read those events and interpret them as belonging to the file associated with the newly recycled watch descriptor. In practice, the likelihood of hitting this bug may be extremely low, since it requires that an application cycle through <b>INT_MAX</b> watch descriptors, release a watch descriptor while leaving unread events for that watch descriptor in the queue, and then recycle that watch descriptor. For this reason, and because there have been no reports of the bug occurring in real-world applications, as of Linux 3.15, no kernel changes have yet been made to eliminate this possible bug.</p> <h2>EXAMPLES</h2>
<p>The following program demonstrates the usage of the inotify API. It marks the directories passed as a command-line arguments and waits for events of type <b>IN_OPEN</b>, <b>IN_CLOSE_NOWRITE</b>, and <b>IN_CLOSE_WRITE</b>.</p>
<p>The following output was recorded while editing the file <i>/home/user/temp/foo</i> and listing directory <i>/tmp</i>. Before the file and the directory were opened, <b>IN_OPEN</b> events occurred. After the file was closed, an <b>IN_CLOSE_WRITE</b> event occurred. After the directory was closed, an <b>IN_CLOSE_NOWRITE</b> event occurred. Execution of the program ended when the user pressed the ENTER key.</p> <h3>Example output</h3><pre>$<b> ./a.out /tmp /home/user/temp</b>;
Press enter key to terminate.
Listening for events.
IN_OPEN: /home/user/temp/foo [file]
IN_CLOSE_WRITE: /home/user/temp/foo [file]
IN_OPEN: /tmp/ [directory]
IN_CLOSE_NOWRITE: /tmp/ [directory]
Listening for events stopped.
</pre><h3>Program source</h3>

<pre>#include &lt;errno.h&gt;
#include &lt;poll.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/inotify.h&gt;
#include &lt;unistd.h&gt;
#include &lt;string.h&gt;
/* Read all available inotify events from the file descriptor 'fd'.
   wd is the table of watch descriptors for the directories in argv.
   argc is the size of wd and argv.
   argv is the list of watched directories.
   Entry 0 of wd and argv is unused.  */
static void
handle_events(int fd, int *wd, int argc, char* argv[])
{
    /* Some systems cannot read integer variables if they are not
       properly aligned.  On other systems, incorrect alignment may
       decrease performance.  Hence, the buffer used for reading from
       the inotify file descriptor should have the same alignment as
       struct inotify_event.  */
    char buf[4096]
        __attribute__ ((aligned(__alignof__(struct inotify_event))));
    const struct inotify_event *event;
    ssize_t size;
    /* Loop while events can be read from inotify file descriptor.  */
    for (;;) {
        /* Read some events.  */
        size = read(fd, buf, sizeof(buf));
        if (size == -1 &amp;&amp; errno != EAGAIN) {
            perror(&quot;read&quot;);
            exit(EXIT_FAILURE);
        }
        /* If the nonblocking read() found no events to read, then
           it returns -1 with errno set to EAGAIN.  In that case,
           we exit the loop.  */
        if (size &lt;= 0)
            break;
        /* Loop over all events in the buffer.  */
        for (char *ptr = buf; ptr &lt; buf + size;
                ptr += sizeof(struct inotify_event) + event-&gt;len) {
            event = (const struct inotify_event *) ptr;
            /* Print event type.  */
            if (event-&gt;mask &amp; IN_OPEN)
                printf(&quot;IN_OPEN: &quot;);
            if (event-&gt;mask &amp; IN_CLOSE_NOWRITE)
                printf(&quot;IN_CLOSE_NOWRITE: &quot;);
            if (event-&gt;mask &amp; IN_CLOSE_WRITE)
                printf(&quot;IN_CLOSE_WRITE: &quot;);
            /* Print the name of the watched directory.  */
            for (size_t i = 1; i &lt; argc; ++i) {
                if (wd[i] == event-&gt;wd) {
                    printf(&quot;%s/&quot;, argv[i]);
                    break;
                }
            }
            /* Print the name of the file.  */
            if (event-&gt;len)
                printf(&quot;%s&quot;, event-&gt;name);
            /* Print type of filesystem object.  */
            if (event-&gt;mask &amp; IN_ISDIR)
                printf(&quot; [directory]\n&quot;);
            else
                printf(&quot; [file]\n&quot;);
        }
    }
}
int
main(int argc, char* argv[])
{
    char buf;
    int fd, i, poll_num;
    int *wd;
    nfds_t nfds;
    struct pollfd fds[2];
    if (argc &lt; 2) {
        printf(&quot;Usage: %s PATH [PATH ...]\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    printf(&quot;Press ENTER key to terminate.\n&quot;);
    /* Create the file descriptor for accessing the inotify API.  */
    fd = inotify_init1(IN_NONBLOCK);
    if (fd == -1) {
        perror(&quot;inotify_init1&quot;);
        exit(EXIT_FAILURE);
    }
    /* Allocate memory for watch descriptors.  */
    wd = calloc(argc, sizeof(int));
    if (wd == NULL) {
        perror(&quot;calloc&quot;);
        exit(EXIT_FAILURE);
    }
    /* Mark directories for events
       - file was opened
       - file was closed */
    for (i = 1; i &lt; argc; i++) {
        wd[i] = inotify_add_watch(fd, argv[i],
                                  IN_OPEN | IN_CLOSE);
        if (wd[i] == -1) {
            fprintf(stderr, &quot;Cannot watch '%s': %s\n&quot;,
                    argv[i], strerror(errno));
            exit(EXIT_FAILURE);
        }
    }
    /* Prepare for polling.  */
    nfds = 2;
    fds[0].fd = STDIN_FILENO;       /* Console input */
    fds[0].events = POLLIN;
    fds[1].fd = fd;                 /* Inotify input */
    fds[1].events = POLLIN;
    /* Wait for events and/or terminal input.  */
    printf(&quot;Listening for events.\n&quot;);
    for (;;) {
        poll_num = poll(fds, nfds, -1);
        if (poll_num == -1) {
            if (errno == EINTR)
                continue;
            perror(&quot;poll&quot;);
            exit(EXIT_FAILURE);
        }
        if (poll_num &gt; 0) {
            if (fds[0].revents &amp; POLLIN) {
                /* Console input is available.  Empty stdin and quit.  */
                while (read(STDIN_FILENO, &amp;buf, 1) &gt; 0 &amp;&amp; buf != '\n')
                    continue;
                break;
            }
            if (fds[1].revents &amp; POLLIN) {
                /* Inotify events are available.  */
                handle_events(fd, wd, argc, argv);
            }
        }
    }
    printf(&quot;Listening for events stopped.\n&quot;);
    /* Close inotify file descriptor.  */
    close(fd);
    free(wd);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-inotifywait/">inotifywait</a></b>(1), <b><a href="/docs/linux/man/1-inotifywatch/">inotifywatch</a></b>(1), <b><a href="/docs/linux/man/2-inotify_add_watch/">inotify_add_watch</a></b>(2), <b><a href="/docs/linux/man/2-inotify_init/">inotify_init</a></b>(2), <b><a href="/docs/linux/man/2-inotify_init1/">inotify_init1</a></b>(2), <b><a href="/docs/linux/man/2-inotify_rm_watch/">inotify_rm_watch</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/7-fanotify/">fanotify</a></b>(7)</p>
<p><i>Documentation/filesystems/inotify.rst</i> in the Linux kernel source tree</p>
