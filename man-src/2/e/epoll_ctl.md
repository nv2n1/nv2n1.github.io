---

title: "epoll_ctl(2)"
name: "epoll_ctl"
section: "2"
letter: "e"
url: "/docs/linux/man/2-epoll_ctl/"
description: "epoll_ctl – control interface for an epoll file descriptor"
---

<p>epoll_ctl – control interface for an epoll file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/epoll.h&gt;
int epoll_ctl(int epfd, int op, int fd,
              struct epoll_event *_Nullable event);</code></pre><h2>DESCRIPTION</h2>
<p>This system call is used to add, modify, or remove entries in the interest list of the <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) instance referred to by the file descriptor <i>epfd</i>. It requests that the operation <i>op</i> be performed for the target file descriptor, <i>fd</i>.</p>
<p>Valid values for the <i>op</i> argument are:</p>
<dl> 
<dt><b>EPOLL_CTL_ADD</b></dt> 
<dd>Add an entry to the interest list of the epoll file descriptor, <i>epfd</i>. The entry includes the file descriptor, <i>fd</i>, a reference to the corresponding open file description (see <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) and <b><a href="/docs/linux/man/2-open/">open</a></b>(2)), and the settings specified in <i>event</i>.</dd> 
<dt><b>EPOLL_CTL_MOD</b></dt> 
<dd>Change the settings associated with <i>fd</i> in the interest list to the new settings specified in <i>event</i>.</dd> 
<dt><b>EPOLL_CTL_DEL</b></dt> 
<dd>Remove (deregister) the target file descriptor <i>fd</i> from the interest list. The <i>event</i> argument is ignored and can be NULL (but see BUGS below).</dd>
</dl>
<p>The <i>event</i> argument describes the object linked to the file descriptor <i>fd</i>. The <i>struct epoll_event</i> is described in <b>epoll_event</b>(3type).</p>
<p>The <i>data</i> member of the <i>epoll_event</i> structure specifies data that the kernel should save and then return (via <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2)) when this file descriptor becomes ready.</p>
<p>The <i>events</i> member of the <i>epoll_event</i> structure is a bit mask composed by ORing together zero or more event types, returned by <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2), and input flags, which affect its behavior, but aren't returned. The available event types are:</p>
<dl> 
<dt><b>EPOLLIN</b></dt> 
<dd>The associated file is available for <b><a href="/docs/linux/man/2-read/">read</a></b>(2) operations.</dd> 
<dt><b>EPOLLOUT</b></dt> 
<dd>The associated file is available for <b><a href="/docs/linux/man/2-write/">write</a></b>(2) operations.</dd> 
<dt><b>EPOLLRDHUP</b> (since Linux 2.6.17)</dt> 
<dd>Stream socket peer closed connection, or shut down writing half of connection. (This flag is especially useful for writing simple code to detect peer shutdown when using edge-triggered monitoring.)</dd> 
<dt><b>EPOLLPRI</b></dt> 
<dd>There is an exceptional condition on the file descriptor. See the discussion of <b>POLLPRI</b> in <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2).</dd> 
<dt><b>EPOLLERR</b></dt> 
<dd>Error condition happened on the associated file descriptor. This event is also reported for the write end of a pipe when the read end has been closed.</dd>
<dd><b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2) will always report for this event; it is not necessary to set it in <i>events</i> when calling <b>epoll_ctl</b>().</dd></dl>
<dl> 
<dt><b>EPOLLHUP</b></dt> 
<dd>Hang up happened on the associated file descriptor.</dd>
<dd><b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2) will always wait for this event; it is not necessary to set it in <i>events</i> when calling <b>epoll_ctl</b>().</dd> 
 
<dd>Note that when reading from a channel such as a pipe or a stream socket, this event merely indicates that the peer closed its end of the channel. Subsequent reads from the channel will return 0 (end of file) only after all outstanding data in the channel has been consumed.</dd></dl>
<p>And the available input flags are:</p>
<dl> 
<dt><b>EPOLLET</b></dt> 
<dd>Requests edge-triggered notification for the associated file descriptor. The default behavior for <b>epoll</b> is level-triggered. See <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) for more detailed information about edge-triggered and level-triggered notification.</dd> 
<dt><b>EPOLLONESHOT</b> (since Linux 2.6.2)</dt> 
<dd>Requests one-shot notification for the associated file descriptor. This means that after an event notified for the file descriptor by <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2), the file descriptor is disabled in the interest list and no other events will be reported by the <b>epoll</b> interface. The user must call <b>epoll_ctl</b>() with <b>EPOLL_CTL_MOD</b> to rearm the file descriptor with a new event mask.</dd> 
<dt><b>EPOLLWAKEUP</b> (since Linux 3.5)</dt> 
<dd>If <b>EPOLLONESHOT</b> and <b>EPOLLET</b> are clear and the process has the <b>CAP_BLOCK_SUSPEND</b> capability, ensure that the system does not enter &quot;suspend&quot; or &quot;hibernate&quot; while this event is pending or being processed. The event is considered as being &quot;processed&quot; from the time when it is returned by a call to <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2) until the next call to <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2) on the same <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) file descriptor, the closure of that file descriptor, the removal of the event file descriptor with <b>EPOLL_CTL_DEL</b>, or the clearing of <b>EPOLLWAKEUP</b> for the event file descriptor with <b>EPOLL_CTL_MOD</b>. See also BUGS.</dd> 
<dt><b>EPOLLEXCLUSIVE</b> (since Linux 4.5)</dt> 
<dd>Sets an exclusive wakeup mode for the epoll file descriptor that is being attached to the target file descriptor, <i>fd</i>. When a wakeup event occurs and multiple epoll file descriptors are attached to the same target file using <b>EPOLLEXCLUSIVE</b>, one or more of the epoll file descriptors will receive an event with <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2). The default in this scenario (when <b>EPOLLEXCLUSIVE</b> is not set) is for all epoll file descriptors to receive an event. <b>EPOLLEXCLUSIVE</b> is thus useful for avoiding thundering herd problems in certain scenarios.</dd>
<dd>If the same file descriptor is in multiple epoll instances, some with the <b>EPOLLEXCLUSIVE</b> flag, and others without, then events will be provided to all epoll instances that did not specify <b>EPOLLEXCLUSIVE</b>, and at least one of the epoll instances that did specify <b>EPOLLEXCLUSIVE</b>.</dd> 
 
<dd>The following values may be specified in conjunction with <b>EPOLLEXCLUSIVE</b>: <b>EPOLLIN</b>, <b>EPOLLOUT</b>, <b>EPOLLWAKEUP</b>, and <b>EPOLLET</b>. <b>EPOLLHUP</b> and <b>EPOLLERR</b> can also be specified, but this is not required: as usual, these events are always reported if they occur, regardless of whether they are specified in <i>events</i>. Attempts to specify other values in <i>events</i> yield the error <b>EINVAL</b>.</dd> 
 
<dd><b>EPOLLEXCLUSIVE</b> may be used only in an <b>EPOLL_CTL_ADD</b> operation; attempts to employ it with <b>EPOLL_CTL_MOD</b> yield an error. If <b>EPOLLEXCLUSIVE</b> has been set using <b>epoll_ctl</b>(), then a subsequent <b>EPOLL_CTL_MOD</b> on the same <i>epfd</i>, <i>fd</i> pair yields an error. A call to <b>epoll_ctl</b>() that specifies <b>EPOLLEXCLUSIVE</b> in <i>events</i> and specifies the target file descriptor <i>fd</i> as an epoll instance will likewise fail. The error in all of these cases is <b>EINVAL</b>.</dd></dl> <h2>RETURN VALUE</h2>
<p>When successful, <b>epoll_ctl</b>() returns zero. When an error occurs, <b>epoll_ctl</b>() returns -1 and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>epfd</i> or <i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>EEXIST</b></dt> 
<dd><i>op</i> was <b>EPOLL_CTL_ADD</b>, and the supplied file descriptor <i>fd</i> is already registered with this epoll instance.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>epfd</i> is not an <b>epoll</b> file descriptor, or <i>fd</i> is the same as <i>epfd</i>, or the requested operation <i>op</i> is not supported by this interface.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid event type was specified along with <b>EPOLLEXCLUSIVE</b> in <i>events</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>op</i> was <b>EPOLL_CTL_MOD</b> and <i>events</i> included <b>EPOLLEXCLUSIVE</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>op</i> was <b>EPOLL_CTL_MOD</b> and the <b>EPOLLEXCLUSIVE</b> flag has previously been applied to this <i>epfd</i>, <i>fd</i> pair.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>EPOLLEXCLUSIVE</b> was specified in <i>event</i> and <i>fd</i> refers to an epoll instance.</dd> 
<dt><b>ELOOP</b></dt> 
<dd><i>fd</i> refers to an epoll instance and this <b>EPOLL_CTL_ADD</b> operation would result in a circular loop of epoll instances monitoring one another or a nesting depth of epoll instances greater than 5.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><i>op</i> was <b>EPOLL_CTL_MOD</b> or <b>EPOLL_CTL_DEL</b>, and <i>fd</i> is not registered with this epoll instance.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>There was insufficient memory to handle the requested <i>op</i> control operation.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The limit imposed by <i>/proc/sys/fs/epoll/max_user_watches</i> was encountered while trying to register (<b>EPOLL_CTL_ADD</b>) a new file descriptor on an epoll instance. See <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) for further details.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The target file <i>fd</i> does not support <b>epoll</b>. This error can occur if <i>fd</i> refers to, for example, a regular file or a directory.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6, glibc 2.3.2.</p> <h2>NOTES</h2>
<p>The <b>epoll</b> interface supports all file descriptors that support <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2).</p> <h2>BUGS</h2>
<p>Before Linux 2.6.9, the <b>EPOLL_CTL_DEL</b> operation required a non-null pointer in <i>event</i>, even though this argument is ignored. Since Linux 2.6.9, <i>event</i> can be specified as NULL when using <b>EPOLL_CTL_DEL</b>. Applications that need to be portable to kernels before Linux 2.6.9 should specify a non-null pointer in <i>event</i>.</p>
<p>If <b>EPOLLWAKEUP</b> is specified in <i>flags</i>, but the caller does not have the <b>CAP_BLOCK_SUSPEND</b> capability, then the <b>EPOLLWAKEUP</b> flag is <i>silently ignored</i>. This unfortunate behavior is necessary because no validity checks were performed on the <i>flags</i> argument in the original implementation, and the addition of the <b>EPOLLWAKEUP</b> with a check that caused the call to fail if the caller did not have the <b>CAP_BLOCK_SUSPEND</b> capability caused a breakage in at least one existing user-space application that happened to randomly (and uselessly) specify this bit. A robust application should therefore double check that it has the <b>CAP_BLOCK_SUSPEND</b> capability if attempting to use the <b>EPOLLWAKEUP</b> flag.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-epoll_create/">epoll_create</a></b>(2), <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2), <b>ioctl_eventpoll</b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7)</p>
