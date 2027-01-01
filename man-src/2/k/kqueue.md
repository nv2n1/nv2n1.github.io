---
title: "kqueue(2)"
name: "kqueue"
section: "2"
letter: "k"
url: "/docs/linux/man/2-kqueue/"
description: "kqueue, kevent – kernel event notification mechanism"
---

<p><code>kqueue</code>, <code>kevent</code> – kernel event notification mechanism</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/event.h&gt;
int
kqueue(void);
int
kevent(int kq, const struct kevent *changelist, int nchanges, struct kevent *eventlist, int nevents, const struct timespec *timeout);
EV_SET(kev, ident, filter, flags, fflags, data, udata);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>kqueue</code>() system call provides a generic method of notifying the user when an event happens or a condition holds, based on the results of small pieces of kernel code termed filters. A kevent is identified by the (ident, filter) pair; there may only be one unique kevent per kqueue.</p>
<p>The filter is executed upon the initial registration of a kevent in order to detect whether a preexisting condition is present, and is also executed whenever an event is passed to the filter for evaluation. If the filter determines that the condition should be reported, then the kevent is placed on the kqueue for the user to retrieve.</p>
<p>The filter is also run when the user attempts to retrieve the kevent from the kqueue. If the filter indicates that the condition that triggered the event no longer holds, the kevent is removed from the kqueue and is not returned.</p>
<p>Multiple events which trigger the filter do not result in multiple kevents being placed on the kqueue; instead, the filter will aggregate the events into a single struct kevent. Calling <code>close</code>() on a file descriptor will remove any kevents that reference the descriptor.</p>
<p>The <code>kqueue</code>() system call creates a new kernel event queue and returns a descriptor. The queue is not inherited by a child created with <a href="/docs/linux/man/2-fork/">fork</a>(2). However, if rfork(2) is called without the <code>RFFDG</code> flag, then the descriptor table is shared, which will allow sharing of the kqueue between two processes.</p>
<p>The <code>kevent</code>() system call is used to register events with the queue, and return any pending events to the user. The <var>changelist</var> argument is a pointer to an array of <var>kevent</var> structures, as defined in <code>&lt;sys/event.h&gt;</code>. All changes contained in the <var>changelist</var> are applied before any pending events are read from the queue. The <var>nchanges</var> argument gives the size of <var>changelist</var>. The <var>eventlist</var> argument is a pointer to an array of kevent structures. The <var>nevents</var> argument determines the size of <var>eventlist</var>. When <var>nevents</var> is zero, <code>kevent</code>() will return immediately even if there is a <var>timeout</var> specified unlike <a href="/docs/linux/man/2-select/">select</a>(2). If <var>timeout</var> is a non-NULL pointer, it specifies a maximum interval to wait for an event, which will be interpreted as a struct timespec. If <var>timeout</var> is a NULL pointer, <code>kevent</code>() waits indefinitely. To effect a poll, the <var>timeout</var> argument should be non-NULL, pointing to a zero-valued <var>timespec</var> structure. The same array may be used for the <var>changelist</var> and <var>eventlist</var>.</p>
<p>The <code>EV_SET</code>() macro is provided for ease of initializing a kevent structure.</p>
<p>The <var>kevent</var> structure is defined as:</p> <pre>struct kevent {
	uintptr_t  ident;	/* identifier for this event */
	short	  filter;	/* filter for event */
	u_short	  flags;	/* action flags for kqueue */
	u_int	  fflags;	/* filter flag value */
	int64_t   data;		/* filter data value */
	void	  *udata;	/* opaque user data identifier */
	uint64_t  ext[4];	/* extensions */
};</pre> <p>The fields of <var>struct kevent</var> are:</p>
<dl> 
<dt><var>ident</var></dt> 
<dd>Value used to identify this event. The exact interpretation is determined by the attached filter, but often is a file descriptor.</dd> 
<dt><var>filter</var></dt> 
<dd>Identifies the kernel filter used to process this event. The pre-defined system filters are described below.</dd> 
<dt><var>flags</var></dt> 
<dd>Actions to perform on the event.</dd> 
<dt><var>fflags</var></dt> 
<dd>Filter-specific flags.</dd> 
<dt><var>data</var></dt> 
<dd>Filter-specific data value.</dd> 
<dt><var>udata</var></dt> 
<dd>Opaque user-defined value passed through the kernel unchanged.</dd> 
<dt><var>ext</var></dt> 
<dd>Extended data passed to and from kernel. The <var>ext[0]</var> and <var>ext[1]</var> members use is defined by the filter. If the filter does not use them, the members are copied unchanged. The <var>ext[2]</var> and <var>ext[3]</var> members are always passed through the kernel as-is, making additional context available to application.</dd>
</dl>
<p>The <var>flags</var> field can contain the following values:</p>
<dl> 
<dt><code>EV_ADD</code></dt> 
<dd>Adds the event to the kqueue. Re-adding an existing event will modify the parameters of the original event, and not result in a duplicate entry. Adding an event automatically enables it, unless overridden by the EV_DISABLE flag.</dd> 
<dt><code>EV_ENABLE</code></dt> 
<dd>Permit <code>kevent</code>() to return the event if it is triggered.</dd> 
<dt><code>EV_DISABLE</code></dt> 
<dd>Disable the event so <code>kevent</code>() will not return it. The filter itself is not disabled.</dd> 
<dt><code>EV_DISPATCH</code></dt> 
<dd>Disable the event source immediately after delivery of an event. See <code>EV_DISABLE</code> above.</dd> 
<dt><code>EV_DELETE</code></dt> 
<dd>Removes the event from the kqueue. Events which are attached to file descriptors are automatically deleted on the last close of the descriptor.</dd> 
<dt><code>EV_RECEIPT</code></dt> 
<dd>This flag is useful for making bulk changes to a kqueue without draining any pending events. When passed as input, it forces <code>EV_ERROR</code> to always be returned. When a filter is successfully added the <var>data</var> field will be zero. Note that if this flag is encountered and there is no remaining space in <var>eventlist</var> to hold the <code>EV_ERROR</code> event, then subsequent changes will not get processed.</dd> 
<dt><code>EV_ONESHOT</code></dt> 
<dd>Causes the event to return only the first occurrence of the filter being triggered. After the user retrieves the event from the kqueue, it is deleted.</dd> 
<dt><code>EV_CLEAR</code></dt> 
<dd>After the event is retrieved by the user, its state is reset. This is useful for filters which report state transitions instead of the current state. Note that some filters may automatically set this flag internally.</dd> 
<dt><code>EV_EOF</code></dt> 
<dd>Filters may set this flag to indicate filter-specific EOF condition.</dd> 
<dt><code>EV_ERROR</code></dt> 
<dd>See RETURN VALUES below.</dd>
</dl>
<p>The predefined system filters are listed below. Arguments may be passed to and from the filter via the <var>fflags</var> and <var>data</var> fields in the kevent structure.</p>
<dl> 
<dt><code>EVFILT_READ</code></dt> 
<dd>Takes a descriptor as the identifier, and returns whenever there is data available to read. The behavior of the filter is slightly different depending on the descriptor type. <dl> 
<dt>Sockets</dt> 
<dd>Sockets which have previously been passed to <code>listen</code>() return when there is an incoming connection pending. <var>data</var> contains the size of the listen backlog. <p>Other socket descriptors return when there is data to be read, subject to the <code>SO_RCVLOWAT</code> value of the socket buffer. This may be overridden with a per-filter low water mark at the time the filter is added by setting the <code>NOTE_LOWAT</code> flag in <var>fflags</var>, and specifying the new low water mark in <var>data</var>. On return, <var>data</var> contains the number of bytes of protocol data available to read.</p> <p>If the read direction of the socket has shutdown, then the filter also sets <code>EV_EOF</code> in <var>flags</var>, and returns the socket error (if any) in <var>fflags</var>. It is possible for EOF to be returned (indicating the connection is gone) while there is still data pending in the socket buffer.</p> </dd> 
<dt>Vnodes</dt> 
<dd>Returns when the file pointer is not at the end of file. <var>data</var> contains the offset from current position to end of file, and may be negative. <p>This behavior is different from <a href="/docs/linux/man/2-poll/">poll</a>(2), where read events are triggered for regular files unconditionally. This event can be triggered unconditionally by setting the <code>NOTE_FILE_POLL</code> flag in <var>fflags</var>.</p> </dd> 
<dt>Fifos, Pipes</dt> 
<dd>Returns when the there is data to read; <var>data</var> contains the number of bytes available. <p>When the last writer disconnects, the filter will set <code>EV_EOF</code> in <var>flags</var>. This will be cleared by the filter when a new writer connects, at which point the filter will resume waiting for data to become available before returning.</p> </dd> 
<dt>BPF devices</dt> 
<dd>Returns when the BPF buffer is full, the BPF timeout has expired, or when the BPF has “immediate mode” enabled and there is any data to read; <var>data</var> contains the number of bytes available.</dd> </dl> </dd> 
<dt><code>EVFILT_WRITE</code></dt> 
<dd>Takes a descriptor as the identifier, and returns whenever it is possible to write to the descriptor. For sockets, pipes and fifos, <var>data</var> will contain the amount of space remaining in the write buffer. The filter will set <code>EV_EOF</code> when the reader disconnects, and for the fifo case, this will be cleared when a new reader connects. Note that this filter is not supported for vnodes or BPF devices. <p>For sockets, the low water mark and socket error handling is identical to the <code>EVFILT_READ</code> case.</p> </dd> 
<dt><code>EVFILT_EMPTY</code></dt> 
<dd>Takes a descriptor as the identifier, and returns whenever there is no remaining data in the write buffer.</dd> 
<dt><code>EVFILT_AIO</code></dt> 
<dd>Events for this filter are not registered with <code>kevent</code>() directly but are registered via the <var>aio_sigevent</var> member of an asynchronous I/O request when it is scheduled via an asynchronous I/O system call such as <code>aio_read</code>(). The filter returns under the same conditions as <code>aio_error</code>(). For more details on this filter see <a href="/docs/linux/man/3-sigevent/">sigevent</a>(3) and aio(4).</dd> 
<dt><code>EVFILT_VNODE</code></dt> 
<dd>Takes a file descriptor as the identifier and the events to watch for in <var>fflags</var>, and returns when one or more of the requested events occurs on the descriptor. The events to monitor are: <dl> 
<dt><code>NOTE_ATTRIB</code></dt> 
<dd>The file referenced by the descriptor had its attributes changed.</dd> 
<dt><code>NOTE_CLOSE</code></dt> 
<dd>A file descriptor referencing the monitored file, was closed. The closed file descriptor did not have write access.</dd> 
<dt><code>NOTE_CLOSE_WRITE</code></dt> 
<dd>A file descriptor referencing the monitored file, was closed. The closed file descriptor had write access. <p>This note, as well as <code>NOTE_CLOSE</code>, are not activated when files are closed forcibly by unmount(2) or revoke(2). Instead, <code>NOTE_REVOKE</code> is sent for such events.</p> </dd> 
<dt><code>NOTE_DELETE</code></dt> 
<dd>The <code>unlink</code>() system call was called on the file referenced by the descriptor.</dd> 
<dt><code>NOTE_EXTEND</code></dt> 
<dd>For regular file, the file referenced by the descriptor was extended. <p>For directory, reports that a directory entry was added or removed, as the result of rename operation. The <code>NOTE_EXTEND</code> event is not reported when a name is changed inside the directory.</p> </dd> 
<dt><code>NOTE_LINK</code></dt> 
<dd>The link count on the file changed. In particular, the <code>NOTE_LINK</code> event is reported if a subdirectory was created or deleted inside the directory referenced by the descriptor.</dd> 
<dt><code>NOTE_OPEN</code></dt> 
<dd>The file referenced by the descriptor was opened.</dd> 
<dt><code>NOTE_READ</code></dt> 
<dd>A read occurred on the file referenced by the descriptor.</dd> 
<dt><code>NOTE_RENAME</code></dt> 
<dd>The file referenced by the descriptor was renamed.</dd> 
<dt><code>NOTE_REVOKE</code></dt> 
<dd>Access to the file was revoked via revoke(2) or the underlying file system was unmounted.</dd> 
<dt><code>NOTE_WRITE</code></dt> 
<dd>A write occurred on the file referenced by the descriptor.</dd> </dl> <p>On return, <var>fflags</var> contains the events which triggered the filter.</p> </dd> 
<dt><code>EVFILT_PROC</code></dt> 
<dd>Takes the process ID to monitor as the identifier and the events to watch for in <var>fflags</var>, and returns when the process performs one or more of the requested events. If a process can normally see another process, it can attach an event to it. The events to monitor are: <dl> 
<dt><code>NOTE_EXIT</code></dt> 
<dd>The process has exited. The exit status will be stored in <var>data</var>.</dd> 
<dt><code>NOTE_FORK</code></dt> 
<dd>The process has called <code>fork</code>().</dd> 
<dt><code>NOTE_EXEC</code></dt> 
<dd>The process has executed a new process via <a href="/docs/linux/man/2-execve/">execve</a>(2) or a similar call.</dd> 
<dt><code>NOTE_TRACK</code></dt> 
<dd>Follow a process across <code>fork</code>() calls. The parent process registers a new kevent to monitor the child process using the same <var>fflags</var> as the original event. The child process will signal an event with <code>NOTE_CHILD</code> set in <var>fflags</var> and the parent PID in <var>data</var>. <p>If the parent process fails to register a new kevent (usually due to resource limitations), it will signal an event with <code>NOTE_TRACKERR</code> set in <var>fflags</var>, and the child process will not signal a <code>NOTE_CHILD</code> event.</p> </dd> </dl> <p>On return, <var>fflags</var> contains the events which triggered the filter.</p> </dd> 
<dt><code>EVFILT_PROCDESC</code></dt> 
<dd>Takes the process descriptor created by pdfork(2) to monitor as the identifier and the events to watch for in <var>fflags</var>, and returns when the associated process performs one or more of the requested events. The events to monitor are: <dl> 
<dt><code>NOTE_EXIT</code></dt> 
<dd>The process has exited. The exit status will be stored in <var>data</var>.</dd> </dl> <p>On return, <var>fflags</var> contains the events which triggered the filter.</p> </dd> 
<dt><code>EVFILT_SIGNAL</code></dt> 
<dd>Takes the signal number to monitor as the identifier and returns when the given signal is delivered to the process. This coexists with the <code>signal</code>() and <code>sigaction</code>() facilities, and has a lower precedence. The filter will record all attempts to deliver a signal to a process, even if the signal has been marked as <code>SIG_IGN</code>, except for the <code>SIGCHLD</code> signal, which, if ignored, will not be recorded by the filter. Event notification happens after normal signal delivery processing. <var>data</var> returns the number of times the signal has occurred since the last call to <code>kevent</code>(). This filter automatically sets the <code>EV_CLEAR</code> flag internally.</dd> 
<dt><code>EVFILT_TIMER</code></dt> 
<dd>Establishes an arbitrary timer identified by <var>ident</var>. When adding a timer, <var>data</var> specifies the moment to fire the timer (for <code>NOTE_ABSTIME</code>) or the timeout period. The timer will be periodic unless <code>EV_ONESHOT</code> or <code>NOTE_ABSTIME</code> is specified. On return, <var>data</var> contains the number of times the timeout has expired since the last call to <code>kevent</code>(). For non-monotonic timers, this filter automatically sets the <code>EV_CLEAR</code> flag internally. <p>The filter accepts the following flags in the <var>fflags</var> argument:</p> <dl> 
<dt><code>NOTE_SECONDS</code></dt> 
<dd><var>data</var> is in seconds.</dd> 
<dt><code>NOTE_MSECONDS</code></dt> 
<dd><var>data</var> is in milliseconds.</dd> 
<dt><code>NOTE_USECONDS</code></dt> 
<dd><var>data</var> is in microseconds.</dd> 
<dt><code>NOTE_NSECONDS</code></dt> 
<dd><var>data</var> is in nanoseconds.</dd> 
<dt><code>NOTE_ABSTIME</code></dt> 
<dd>The specified expiration time is absolute.</dd> </dl> <p>If <var>fflags</var> is not set, the default is milliseconds. On return, <var>fflags</var> contains the events which triggered the filter.</p> <p>If an existing timer is re-added, the existing timer will be effectively canceled (throwing away any undelivered record of previous timer expiration) and re-started using the new parameters contained in <var>data</var> and <var>fflags</var>.</p> <p>There is a system wide limit on the number of timers which is controlled by the <var>kern.kq_calloutmax</var> sysctl.</p> </dd> 
<dt><code>EVFILT_USER</code></dt> 
<dd>Establishes a user event identified by <var>ident</var> which is not associated with any kernel mechanism but is triggered by user level code. The lower 24 bits of the <var>fflags</var> may be used for user defined flags and manipulated using the following: <dl> 
<dt><code>NOTE_FFNOP</code></dt> 
<dd>Ignore the input <var>fflags</var>.</dd> 
<dt><code>NOTE_FFAND</code></dt> 
<dd>Bitwise AND <var>fflags</var>.</dd> 
<dt><code>NOTE_FFOR</code></dt> 
<dd>Bitwise OR <var>fflags</var>.</dd> 
<dt><code>NOTE_FFCOPY</code></dt> 
<dd>Copy <var>fflags</var>.</dd> 
<dt><code>NOTE_FFCTRLMASK</code></dt> 
<dd>Control mask for <var>fflags</var>.</dd> 
<dt><code>NOTE_FFLAGSMASK</code></dt> 
<dd>User defined flag mask for <var>fflags</var>.</dd> </dl> <p>A user event is triggered for output with the following:</p> <dl> 
<dt><code>NOTE_TRIGGER</code></dt> 
<dd>Cause the event to be triggered.</dd> </dl> <p>On return, <var>fflags</var> contains the users defined flags in the lower 24 bits.</p> </dd>
</dl> <h2>CANCELLATION BEHAVIOUR</h2>
<p>If <var>nevents</var> is non-zero, i.e., the function is potentially blocking, the call is a cancellation point. Otherwise, i.e., if <var>nevents</var> is zero, the call is not cancellable. Cancellation can only occur before any changes are made to the kqueue, or when the call was blocked and no changes to the queue were requested.</p> <h2>RETURN VALUES</h2>
<p>The <code>kqueue</code>() system call creates a new kernel event queue and returns a file descriptor. If there was an error creating the kernel event queue, a value of -1 is returned and errno set.</p>
<p>The <code>kevent</code>() system call returns the number of events placed in the <var>eventlist</var>, up to the value given by <var>nevents</var>. If an error occurs while processing an element of the <var>changelist</var> and there is enough room in the <var>eventlist</var>, then the event will be placed in the <var>eventlist</var> with <code>EV_ERROR</code> set in <var>flags</var> and the system error in <var>data</var>. Otherwise, <code>-1</code> will be returned, and <code>errno</code> will be set to indicate the error condition. If the time limit expires, then <code>kevent</code>() returns 0.</p> <h2>EXAMPLES</h2> <pre>#include &lt;sys/event.h&gt;
#include &lt;err.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;

int
main(int argc, char **argv)
{
    struct kevent event;    /* Event we want to monitor */
    struct kevent tevent;   /* Event triggered */
    int kq, fd, ret;

    if (argc != 2)
	err(EXIT_FAILURE, &quot;Usage: %s path\n&quot;, argv[0]);
    fd = open(argv[1], O_RDONLY);
    if (fd == -1)
	err(EXIT_FAILURE, &quot;Failed to open '%s'&quot;, argv[1]);

    /* Create kqueue. */
    kq = kqueue();
    if (kq == -1)
	err(EXIT_FAILURE, &quot;kqueue() failed&quot;);

    /* Initialize kevent structure. */
    EV_SET(&amp;event, fd, EVFILT_VNODE, EV_ADD | EV_CLEAR, NOTE_WRITE,
	0, NULL);
    /* Attach event to the kqueue. */
    ret = kevent(kq, &amp;event, 1, NULL, 0, NULL);
    if (ret == -1)
	err(EXIT_FAILURE, &quot;kevent register&quot;);
    if (event.flags &amp; EV_ERROR)
	errx(EXIT_FAILURE, &quot;Event error: %s&quot;, strerror(event.data));

    for (;;) {
	/* Sleep until something happens. */
	ret = kevent(kq, NULL, 0, &amp;tevent, 1, NULL);
	if (ret == -1) {
	    err(EXIT_FAILURE, &quot;kevent wait&quot;);
	} else if (ret &gt; 0) {
	    printf(&quot;Something was written in '%s'\n&quot;, argv[1]);
	}
    }
}</pre> <h2>ERRORS</h2>
<p>The <code>kqueue</code>() system call fails if:</p>
<dl> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The kernel failed to allocate enough memory for the kernel queue.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>The <code>RLIMIT_KQUEUES</code> rlimit (see <a href="/docs/linux/man/2-getrlimit/">getrlimit</a>(2)) for the current user would be exceeded.</dd> 
<dt>[<code>EMFILE</code>]</dt> 
<dd>The per-process descriptor table is full.</dd> 
<dt>[<code>ENFILE</code>]</dt> 
<dd>The system file table is full.</dd>
</dl>
<p>The <code>kevent</code>() system call fails if:</p>
<dl> 
<dt>[<code>EACCES</code>]</dt> 
<dd>The process does not have permission to register a filter.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>There was an error reading or writing the <var>kevent</var> structure.</dd> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The specified descriptor is invalid.</dd> 
<dt>[<code>EINTR</code>]</dt> 
<dd>A signal was delivered before the timeout expired and before any events were placed on the kqueue for return.</dd> 
<dt>[<code>EINTR</code>]</dt> 
<dd>A cancellation request was delivered to the thread, but not yet handled.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The specified time limit or filter is invalid.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The event could not be found to be modified or deleted.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>No memory was available to register the event or, in the special case of a timer, the maximum number of timers has been exceeded. This maximum is configurable via the <var>kern.kq_calloutmax</var> sysctl.</dd> 
<dt>[<code>ESRCH</code>]</dt> 
<dd>The specified process to attach to does not exist.</dd>
</dl>
<p>When <code>kevent</code>() call fails with <code>EINTR</code> error, all changes in the <var>changelist</var> have been applied.</p> <h2>SEE ALSO</h2>
<p>aio_error(2), aio_read(2), aio_return(2), <a href="/docs/linux/man/2-poll/">poll</a>(2), <a href="/docs/linux/man/2-read/">read</a>(2), <a href="/docs/linux/man/2-select/">select</a>(2), <a href="/docs/linux/man/2-sigaction/">sigaction</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), <a href="/docs/linux/man/3-pthread_setcancelstate/">pthread_setcancelstate</a>(3), <a href="/docs/linux/man/3-signal/">signal</a>(3)</p>
<p><cite>Jonathan Lemon, Kqueue: A Generic and Scalable Event Notification Facility, <i>Proceedings of the FREENIX Track: 2001 USENIX Annual Technical Conference</i>, <i>USENIX Association</i>, June 25-30, 2001.</cite></p> <h2>HISTORY</h2>
<p>The <code>kqueue</code>() and <code>kevent</code>() system calls first appeared in FreeBSD 4.1.</p> <h2>AUTHORS</h2>
<p>The <code>kqueue</code>() system and this manual page were written by Jonathan Lemon &lt;<a href="mailto:jlemon@FreeBSD.org">jlemon@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The <var>timeout</var> value is limited to 24 hours; longer timeouts will be silently reinterpreted as 24 hours.</p>
<p>In versions older than FreeBSD 12.0, <code>&lt;sys/event.h&gt;</code> failed to parse without including <code>&lt;sys/types.h&gt;</code> manually.</p>
