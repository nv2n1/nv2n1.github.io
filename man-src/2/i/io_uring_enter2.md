---
title: "io_uring_enter2(2)"
name: "io_uring_enter2"
section: "2"
letter: "i"
url: "/docs/linux/man/2-io_uring_enter2/"
description: "io_uring_enter – initiate and/or complete asynchronous I/O"
---

<p>io_uring_enter – initiate and/or complete asynchronous I/O</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_enter(unsigned int fd, unsigned int to_submit,
                   unsigned int min_complete, unsigned int flags,
                   sigset_t *sig);
int io_uring_enter2(unsigned int fd, unsigned int to_submit,
                    unsigned int min_complete, unsigned int flags,
                    void *arg, size_t sz);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_uring_enter</b>(2) is used to initiate and complete I/O using the shared submission and completion queues setup by a call to <b>io_uring_setup</b>(2). A single call can both submit new I/O and wait for completions of I/O initiated by this call or previous calls to <b>io_uring_enter</b>(2).</p>
<p><i>fd</i> is the file descriptor returned by <b>io_uring_setup</b>(2). <i>to_submit</i> specifies the number of I/Os to submit from the submission queue. <i>flags</i> is a bitmask of the following values:</p>
<dl> 
<dt><b>IORING_ENTER_GETEVENTS</b></dt> 
<dd>If this flag is set, then the system call will wait for the specified number of events in <i>min_complete</i> before returning. This flag can be set along with <i>to_submit</i> to both submit and complete events in a single system call. If this flag is set either the flag <b>IORING_SETUP_DEFER_TASKRUN</b> must not be set or the thread issuing the syscall must be the thread that created the io_uring associated with <i>fd,</i> or be the thread that enabled the ring originally created with <b>IORING_SETUP_R_DISABLED</b> via <b>io_uring_register</b>(2) or <b>io_uring_enable_rings</b>(3).</dd> 
<dt><b>IORING_ENTER_SQ_WAKEUP</b></dt> 
<dd>If the ring has been created with <b>IORING_SETUP_SQPOLL,</b> then this flag asks the kernel to wakeup the SQ kernel thread to submit IO.</dd> 
<dt><b>IORING_ENTER_SQ_WAIT</b></dt> 
<dd>If the ring has been created with <b>IORING_SETUP_SQPOLL,</b> then the application has no real insight into when the SQ kernel thread has consumed entries from the SQ ring. This can lead to a situation where the application can no longer get a free SQE entry to submit, without knowing when one will become available as the SQ kernel thread consumes them. If the system call is used with this flag set, then it will wait until at least one entry is free in the SQ ring.</dd> 
<dt><b>IORING_ENTER_EXT_ARG</b></dt> 
<dd>By default, <i>arg</i> is a <i>sigset_t</i> pointer. If <b>IORING_ENTER_EXT_ARG</b> is set (supported since kernel 5.11), then <i>arg</i> is instead a pointer to a <i>struct io_uring_getevents_arg</i> and <i>argsz</i> must be set to the size of this structure. The definition is as follows:  <pre><b>struct io_uring_getevents_arg {</b>
<b>        __u64   sigmask;</b>
<b>        __u32   sigmask_sz;</b>
<b>        __u32   pad;</b>
<b>        __u64   ts;</b>
<b>};</b></pre> <p>which allows passing in both a signal mask as well as pointer to a <i>struct __kernel_timespec</i> timeout value. If <i>ts</i> is set to a valid pointer, then this time value indicates the timeout for waiting on events. If an application is waiting on events and wishes to stop waiting after a specified amount of time, then this can be accomplished directly in version 5.11 and newer by using this feature.</p> </dd> 
<dt><b>IORING_ENTER_REGISTERED_RING</b></dt> 
<dd>If the ring file descriptor has been registered through use of <b>IORING_REGISTER_RING_FDS</b>, then setting this flag will tell the kernel that the <i>ring_fd</i> passed in is the registered ring offset rather than a normal file descriptor.  </dd> 
<dt><b>IORING_ENTER_ABS_TIMER</b></dt> 
<dd> <p>When this flag is set, the timeout argument passed in <i>struct io_uring_getevents_arg</i> will be interpreted as an absolute time of the registered clock (see <b>IORING_REGISTER_CLOCK)</b> until which the waiting should end.</p> <p>Available since 6.12</p>  </dd> 
<dt><b>IORING_ENTER_EXT_ARG_REG</b></dt> 
<dd> <p>When this flag is set, <i>arg</i> is not a pointer to a <i>struct</i>io_uring_getevents_arg<i>,</i> but merely an offset into an area of wait regions previously registered with <b>io_uring_register</b>(2) using the <b>IORING_REGISTER_MEM_REGION</b> operation.</p> <p>Available since 6.13</p>  </dd> 
<dt><b>IORING_ENTER_NO_IOWAIT</b></dt> 
<dd>When this flag is set, the system call will not mark the waiting task as being in iowait if it is sleeping waiting on events and there are pending requests. This is useful if iowait isn't expected when waiting for events. It can also prevent extra power usage by allowing the CPU to enter lower sleep states. This flag is only available if the kernel supports the <b>IORING_FEAT_NO_IOWAIT</b> feature. <p>Available since 6.15.</p>  </dd>
</dl>
<p>If the io_uring instance was configured for polling, by specifying <b>IORING_SETUP_IOPOLL</b> in the call to <b>io_uring_setup</b>(2), then min_complete has a slightly different meaning. Passing a value of 0 instructs the kernel to return any events which are already complete, without blocking. If <i>min_complete</i> is a non-zero value, the kernel will still return immediately if any completion events are available. If no event completions are available, then the call will poll either until one or more completions become available, or until the process has exceeded its scheduler time slice.</p>
<p>Note that, for interrupt driven I/O (where <b>IORING_SETUP_IOPOLL</b> was not specified in the call to <b>io_uring_setup</b>(2)), an application may check the completion queue for event completions without entering the kernel at all.</p>
<p>When the system call returns that a certain amount of SQEs have been consumed and submitted, it's safe to reuse SQE entries in the ring. This is true even if the actual IO submission had to be punted to async context, which means that the SQE may in fact not have been submitted yet. If the kernel requires later use of a particular SQE entry, it will have made a private copy of it.</p>
<p><i>sig</i> is a pointer to a signal mask (see <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2)); if <i>sig</i> is not NULL, <b>io_uring_enter</b>(2) first replaces the current signal mask by the one pointed to by <i>sig</i>, then waits for events to become available in the completion queue, and then restores the original signal mask. The following <b>io_uring_enter</b>(2) call:</p>

<pre>ret = io_uring_enter(fd, 0, 1, IORING_ENTER_GETEVENTS, &amp;sig);
</pre><p>is equivalent to <i>atomically</i> executing the following calls:</p>

<pre>pthread_sigmask(SIG_SETMASK, &amp;sig, &amp;orig);
ret = io_uring_enter(fd, 0, 1, IORING_ENTER_GETEVENTS, NULL);
pthread_sigmask(SIG_SETMASK, &amp;orig, NULL);
</pre><p>See the description of <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2) for an explanation of why the <i>sig</i> parameter is necessary.</p>
<p>Submission queue entries are represented using the following data structure:</p>

<pre>/*
 * IO submission data structure (Submission Queue Entry)
 */
struct io_uring_sqe {
	__u8	opcode;		/* type of operation for this sqe */
	__u8	flags;		/* IOSQE_ flags */
	__u16	ioprio;		/* ioprio for the request */
	__s32	fd;		/* file descriptor to do IO on */
	union {
		__u64	off;	/* offset into file */
		__u64	addr2;
		struct {
			__u32	cmd_op;
			__u32	__pad1;
		};
	};
	union {
		__u64	addr;	/* pointer to buffer or iovecs */
		__u64	splice_off_in;
		struct {
			__u32	level;
			__u32	optname;
		};
	};
	__u32	len;		/* buffer size or number of iovecs */
	union {
		__kernel_rwf_t	rw_flags;
		__u32		fsync_flags;
		__u16		poll_events;	/* compatibility */
		__u32		poll32_events;	/* word-reversed for BE */
		__u32		sync_range_flags;
		__u32		msg_flags;
		__u32		timeout_flags;
		__u32		accept_flags;
		__u32		cancel_flags;
		__u32		open_flags;
		__u32		statx_flags;
		__u32		fadvise_advice;
		__u32		splice_flags;
		__u32		rename_flags;
		__u32		unlink_flags;
		__u32		hardlink_flags;
		__u32		xattr_flags;
		__u32		msg_ring_flags;
		__u32		uring_cmd_flags;
		__u32		waitid_flags;
		__u32		futex_flags;
		__u32		install_fd_flags;
		__u32		nop_flags;
	};
	__u64	user_data;	/* data to be passed back at completion time */
	/* pack this to avoid bogus arm OABI complaints */
	union {
		/* index into fixed buffers, if used */
		__u16	buf_index;
		/* for grouped buffer selection */
		__u16	buf_group;
	} __attribute__((packed));
	/* personality to use, if used */
	__u16	personality;
	union {
		__s32	splice_fd_in;
		__u32	file_index;
		__u32	optlen;
		struct {
			__u16	addr_len;
			__u16	__pad3[1];
		};
	};
	union {
		struct {
			__u64	addr3;
			__u64	__pad2[1];
		};
		__u64	optval;
		/*
		 * If the ring is initialized with IORING_SETUP_SQE128, then
		 * this field is used for 80 bytes of arbitrary command data
		 */
		__u8	cmd[0];
	};
};
</pre><p>The <i>opcode</i> describes the operation to be performed. It can be one of:</p>
<dl> 
<dt><b>IORING_OP_NOP</b></dt> 
<dd>Do not perform any I/O. This is useful for testing the performance of the io_uring implementation itself.</dd> 
<dt><b>IORING_OP_READV</b></dt> 
 
<dt><b>IORING_OP_WRITEV</b></dt> 
<dd>Vectored read and write operations, similar to <b><a href="/docs/linux/man/2-preadv2/">preadv2</a></b>(2) and <b><a href="/docs/linux/man/2-pwritev2/">pwritev2</a></b>(2). If the file is not seekable, <i>off</i> must be set to zero or -1.  </dd> 
<dt><b>IORING_OP_READ_FIXED</b></dt> 
 
<dt><b>IORING_OP_WRITE_FIXED</b></dt> 
<dd>Read from or write to pre-mapped buffers. See <b>io_uring_register</b>(2) for details on how to setup a context for fixed reads and writes.  </dd> 
<dt><b>IORING_OP_FSYNC</b></dt> 
<dd>File sync. See also <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2). Optionally <i>off</i> and <i>len</i> can be used to specify a range within the file to be synced rather than syncing the entire file, which is the default behavior. Note that, while I/O is initiated in the order in which it appears in the submission queue, completions are unordered. For example, an application which places a write I/O followed by an fsync in the submission queue cannot expect the fsync to apply to the write. The two operations execute in parallel, so the fsync may complete before the write is issued to the storage. The same is also true for previously issued writes that have not completed prior to the fsync. To enforce ordering one may utilize linked SQEs, <b>IOSQE_IO_DRAIN</b> or wait for the arrival of CQEs of requests which have to be ordered before a given request before submitting its SQE.  </dd> 
<dt><b>IORING_OP_POLL_ADD</b></dt> 
<dd>Poll the <i>fd</i> specified in the submission queue entry for the events specified in the <i>poll_events</i> field. Unlike poll or epoll without <b>EPOLLONESHOT</b>, by default this interface always works in one shot mode. That is, once the poll operation is completed, it will have to be resubmitted. <p>If <b>IORING_POLL_ADD_MULTI</b> is set in the SQE <i>len</i> field, then the poll will work in multi shot mode instead. That means it'll repatedly trigger when the requested event becomes true, and hence multiple CQEs can be generated from this single SQE. The CQE <i>flags</i> field will have <b>IORING_CQE_F_MORE</b> set on completion if the application should expect further CQE entries from the original request. If this flag isn't set on completion, then the poll request has been terminated and no further events will be generated. This mode is available since 5.13.</p> <p>This command works like an async <b><a href="/docs/linux/man/2-poll/">poll</a>(2)</b> and the completion event result is the returned mask of events.</p> <p>Without <b>IORING_POLL_ADD_MULTI</b> and the initial poll operation with <b>IORING_POLL_ADD_MULTI</b> the operation is level triggered, i.e. if there is data ready or events pending etc. at the time of submission a corresponding CQE will be posted. Potential further completions beyond the first caused by a <b>IORING_POLL_ADD_MULTI</b> are edge triggered.</p>  </dd> 
<dt><b>IORING_OP_POLL_REMOVE</b></dt> 
<dd>Remove or update an existing poll request. If found, the <i>res</i> field of the <i>struct io_uring_cqe</i> will contain 0. If not found, <i>res</i> will contain <b>-ENOENT,</b> or <b>-EALREADY</b> if the poll request was in the process of completing already. <p>If <b>IORING_POLL_UPDATE_EVENTS</b> is set in the SQE <i>len</i> field, then the request will update an existing poll request with the mask of events passed in with this request. The lookup is based on the <i>user_data</i> field of the original SQE submitted, and this values is passed in the <i>addr</i> field of the SQE. If <b>IORING_POLL_UPDATE_USER_DATA</b> is set in the SQE <i>len</i> field, then the request will update the <i>user_data</i> of an existing poll request based on the value passed in the <i>off</i> field. Updating an existing poll is available since 5.13.</p>  </dd> 
<dt><b>IORING_OP_EPOLL_CTL</b></dt> 
<dd>Add, remove or modify entries in the interest list of <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7). See <b><a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a></b>(2) for details of the system call. <i>fd</i> holds the file descriptor that represents the epoll instance, <i>off</i> holds the file descriptor to add, remove or modify, <i>len</i> holds the operation ( <b>EPOLL_CTL_ADD</b>, <b>EPOLL_CTL_DEL</b>, <b>EPOLL_CTL_MOD</b>) to perform and, <i>addr</i> holds a pointer to the <i>epoll_event</i> structure. Available since 5.6.  </dd> 
<dt><b>IORING_OP_SYNC_FILE_RANGE</b></dt> 
<dd>Issue the equivalent of a <b>sync_file_range</b> (2) on the file descriptor. The <i>fd</i> field is the file descriptor to sync, the <i>off</i> field holds the offset in bytes, the <i>len</i> field holds the length in bytes, and the <i>sync_range_flags</i> field holds the flags for the command. See also <b><a href="/docs/linux/man/2-sync_file_range/">sync_file_range</a></b>(2) for the general description of the related system call. Available since 5.2.  </dd> 
<dt><b>IORING_OP_SENDMSG</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2)</b> system call. <i>fd</i> must be set to the socket file descriptor, <i>addr</i> must contain a pointer to the msghdr structure, and <i>msg_flags</i> holds the flags associated with the system call. See also <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) for the general description of the related system call. Available since 5.3. <p>This command also supports the following modifiers in <i>ioprio:</i></p>  </dd>
</dl>
<p> <br/> <b>IORING_RECVSEND_POLL_FIRST</b> If set, io_uring will assume the socket is currently full and attempting to send data will be unsuccessful. For this case, io_uring will arm internal poll and trigger a send of the data when there is enough space available. This initial send attempt can be wasteful for the case where the socket is expected to be full, setting this flag will bypass the initial send attempt and go straight to arming poll. If poll does indicate that data can be sent, the operation will proceed. <br/>
</p>
<dl> 
<dt><b>IORING_OP_RECVMSG</b></dt> 
<dd>Works just like IORING_OP_SENDMSG, except for <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2)</b> instead. See the description of IORING_OP_SENDMSG. Available since 5.3. <p>This command also supports the following modifiers in <i>ioprio:</i></p>  </dd>
</dl>
<p> <br/> <b>IORING_RECVSEND_POLL_FIRST</b> If set, io_uring will assume the socket is currently empty and attempting to receive data will be unsuccessful. For this case, io_uring will arm internal poll and trigger a receive of the data when the socket has data to be read. This initial receive attempt can be wasteful for the case where the socket is expected to be empty, setting this flag will bypass the initial receive attempt and go straight to arming poll. If poll does indicate that data is ready to be received, the operation will proceed. <br/>
</p>
<dl> 
<dt><b>IORING_OP_SEND</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-send/">send</a>(2)</b> system call. <i>fd</i> must be set to the socket file descriptor, <i>addr</i> must contain a pointer to the buffer, <i>len</i> denotes the length of the buffer to send, and <i>msg_flags</i> holds the flags associated with the system call. See also <b><a href="/docs/linux/man/2-send/">send</a>(2)</b> for the general description of the related system call. Available since 5.6. <p>This command also supports the following modifiers in <i>ioprio:</i></p>  </dd>
</dl>
<p> <br/> <b>IORING_RECVSEND_POLL_FIRST</b> If set, io_uring will assume the socket is currently full and attempting to send data will be unsuccessful. For this case, io_uring will arm internal poll and trigger a send of the data when there is enough space available. This initial send attempt can be wasteful for the case where the socket is expected to be full, setting this flag will bypass the initial send attempt and go straight to arming poll. If poll does indicate that data can be sent, the operation will proceed. <br/>
</p>
<dl> 
<dt><b>IORING_OP_RECV</b></dt> 
<dd>Works just like IORING_OP_SEND, except for <b><a href="/docs/linux/man/2-recv/">recv</a>(2)</b> instead. See the description of IORING_OP_SEND. Available since 5.6. <p>This command also supports the following modifiers in <i>ioprio:</i></p>  </dd>
</dl>
<p> <br/> <b>IORING_RECVSEND_POLL_FIRST</b> If set, io_uring will assume the socket is currently empty and attempting to receive data will be unsuccessful. For this case, io_uring will arm internal poll and trigger a receive of the data when the socket has data to be read. This initial receive attempt can be wasteful for the case where the socket is expected to be empty, setting this flag will bypass the initial receive attempt and go straight to arming poll. If poll does indicate that data is ready to be received, the operation will proceed. <br/>
</p>
<dl> 
<dt><b>IORING_OP_TIMEOUT</b></dt> 
<dd>This command will register a timeout operation. The <i>addr</i> field must contain a pointer to a struct __kernel_timespec structure, <i>len</i> must contain 1 to signify one __kernel_timespec structure, <i>timeout_flags</i> may contain <b>IORING_TIMEOUT_ABS</b> for an absolute timeout value, or 0 for a relative timeout. <i>off</i> may contain a completion event count. A timeout will trigger a wakeup event on the completion ring for anyone waiting for events. A timeout condition is met when either the specified timeout expires, or the specified number of events have completed. Either condition will trigger the event. If set to 0, completed events are not counted, which effectively acts like a timer. io_uring timeouts use the <b>CLOCK_MONOTONIC</b> as the default clock source. The request will complete with <b>-ETIME</b> if the timeout got completed through expiration of the timer, or <i>0</i> if the timeout got completed through requests completing on their own. If the timeout was canceled before it expired, the request will complete with <b>-ECANCELED.</b> Available since 5.4. <p>Since 5.15, this command also supports the following modifiers in <i>timeout_flags:</i></p>  </dd>
</dl>
<p> <br/> <b>IORING_TIMEOUT_BOOTTIME</b> If set, then the clocksource used is <b>CLOCK_BOOTTIME</b> instead of <b>CLOCK_MONOTONIC</b>. This clocksource differs in that it includes time elapsed if the system was suspend while having a timeout request in-flight.</p>
<p><b>IORING_TIMEOUT_REALTIME</b> If set, then the clocksource used is <b>CLOCK_REALTIME</b> instead of <b>CLOCK_MONOTONIC</b>. <br/>
</p>
<p> <br/> Since 5.16, <b>IORING_TIMEOUT_ETIME_SUCCESS</b> can be set in <i>timeout_flags</i>, which will result in the expiration of the timer and subsequent completion with <b>-ETIME</b> not being interpreted as an error. This is mostly relevant for linked SQEs, as subsequent requests in the chain would not get canceled by the timeout, if this flag is set. See <b>IOSQE_IO_LINK</b> for more details on linked SQEs. <br/>
</p>
<p> <br/> Since 6.4, <b>IORING_TIMEOUT_MULTISHOT</b> can be set in <i>timeout_flags</i>, which will result in the timer producing multiple consecutive completions like other multi shot operations e.g. <b>IORING_OP_READ_MULTISHOT</b> or <b>IORING_POLL_ADD_MULTI</b>. <i>off</i> must be set to the amount of desired completions. <b>IORING_TIMEOUT_MULTISHOT</b> must not be used with <b>IORING_TIMEOUT_ABS</b>. <br/>
</p>
<p> <br/> Since kernel 7.1, <b>IORING_TIMEOUT_IMMEDIATE_ARG</b> can be set in <i>timeout_flags</i>, which causes the <i>addr</i> field to be interpreted as a timeout value in nanoseconds rather than a pointer to a <b>struct __kernel_timespec.</b> This avoids the need to keep a timespec structure valid in user memory until the request is submitted. <br/>
</p>
<dl> 
<dt><b>IORING_OP_TIMEOUT_REMOVE</b></dt> 
<dd>If <i>timeout_flags</i> are zero, then it attempts to remove an existing timeout operation. <i>addr</i> must contain the <i>user_data</i> field of the previously issued timeout operation. If the specified timeout request is found and canceled successfully, this request will terminate with a result value of <i>0</i> If the timeout request was found but expiration was already in progress, this request will terminate with a result value of <b>-EBUSY</b> If the timeout request wasn't found, the request will terminate with a result value of <b>-ENOENT</b> Available since 5.5. <p>If <i>timeout_flags</i> contain <b>IORING_TIMEOUT_UPDATE</b>, instead of removing an existing operation, it updates it. <i>addr</i> and return values are same as before. <i>addr2</i> field must contain a pointer to a struct __kernel_timespec structure. <i>timeout_flags</i> may also contain IORING_TIMEOUT_ABS, in which case the value given is an absolute one, not a relative one. Available since 5.11.</p>  </dd> 
<dt><b>IORING_OP_ACCEPT</b></dt> 
<dd>Issue the equivalent of an <b><a href="/docs/linux/man/2-accept4/">accept4</a></b>(2) system call. <i>fd</i> must be set to the socket file descriptor, <i>addr</i> must contain the pointer to the sockaddr structure, and <i>addr2</i> must contain a pointer to the socklen_t addrlen field. Flags can be passed using the <i>accept_flags</i> field. See also <b><a href="/docs/linux/man/2-accept4/">accept4</a></b>(2) for the general description of the related system call. Available since 5.5. <p>If the <i>file_index</i> field is set to a positive number, the file won't be installed into the normal file table as usual but will be placed into the fixed file table at index <i>file_index</i> - 1. In this case, instead of returning a file descriptor, the result will contain either 0 on success or an error. If the index points to a valid empty slot, the installation is guaranteed to not fail. If there is already a file in the slot, it will be replaced, similar to <b>IORING_OP_FILES_UPDATE.</b> Please note that only io_uring has access to such files and no other syscall can use them. See <b>IOSQE_FIXED_FILE</b> and <b>IORING_REGISTER_FILES</b>.</p> <p>Available since 5.5.</p>  </dd> 
<dt><b>IORING_OP_ASYNC_CANCEL</b></dt> 
<dd>Attempt to cancel an already issued request. <i>addr</i> must contain the <i>user_data</i> field of the request that should be canceled. The cancelation request will complete with one of the following results codes. If found, the <i>res</i> field of the cqe will contain 0. If not found, <i>res</i> will contain <b>-ENOENT</b>. If found and attempted canceled, the <i>res</i> field will contain <b>-EALREADY</b>. In this case, the request may or may not terminate. In general, requests that are interruptible (like socket IO) will get canceled, while disk IO requests cannot be canceled if already started. Available since 5.5.  </dd> 
<dt><b>IORING_OP_LINK_TIMEOUT</b></dt> 
<dd>This request must be linked with another request through <b>IOSQE_IO_LINK</b> which is described below. Unlike <b>IORING_OP_TIMEOUT</b>, <b>IORING_OP_LINK_TIMEOUT</b> acts on the linked request, not the completion queue. The format of the command is otherwise like <b>IORING_OP_TIMEOUT</b>, except there's no completion event count as it's tied to a specific request. If used, the timeout specified in the command will cancel the linked command, unless the linked command completes before the timeout. The timeout will complete with <b>-ETIME</b> if the timer expired and the linked request was attempted canceled, or <b>-ECANCELED</b> if the timer got canceled because of completion of the linked request. Like <b>IORING_OP_TIMEOUT</b> the clock source used is <b>CLOCK_MONOTONIC</b> Available since 5.5.   </dd> 
<dt><b>IORING_OP_CONNECT</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) system call. <i>fd</i> must be set to the socket file descriptor, <i>addr</i> must contain the const pointer to the sockaddr structure, and <i>off</i> must contain the socklen_t addrlen field. See also <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) for the general description of the related system call. Available since 5.5.  </dd> 
<dt><b>IORING_OP_FALLOCATE</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) system call. <i>fd</i> must be set to the file descriptor, <i>len</i> must contain the mode associated with the operation, <i>off</i> must contain the offset on which to operate, and <i>addr</i> must contain the length. See also <b><a href="/docs/linux/man/2-fallocate/">fallocate</a></b>(2) for the general description of the related system call. Available since 5.6.  </dd> 
<dt><b>IORING_OP_FADVISE</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2) system call. <i>fd</i> must be set to the file descriptor, <i>off</i> must contain the offset on which to operate, <i>len</i> must contain the length, and <i>fadvise_advice</i> must contain the advice associated with the operation. See also <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2) for the general description of the related system call. Available since 5.6.  </dd> 
<dt><b>IORING_OP_MADVISE</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) system call. <i>addr</i> must contain the address to operate on, <i>len</i> must contain the length on which to operate, and <i>fadvise_advice</i> must contain the advice associated with the operation. See also <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) for the general description of the related system call. Available since 5.6.  </dd> 
<dt><b>IORING_OP_OPENAT</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) system call. <i>fd</i> is the <i>dirfd</i> argument, <i>addr</i> must contain a pointer to the <i>*pathname</i> argument, <i>open_flags</i> should contain any flags passed in, and <i>len</i> is access mode of the file. See also <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for the general description of the related system call. Available since 5.6. <p>If the <i>file_index</i> field is set to a positive number, the file won't be installed into the normal file table as usual but will be placed into the fixed file table at index <i>file_index - 1.</i> In this case, instead of returning a file descriptor, the result will contain either 0 on success or an error. If the index points to a valid empty slot, the installation is guaranteed to not fail. If there is already a file in the slot, it will be replaced, similar to <b>IORING_OP_FILES_UPDATE.</b> Please note that only io_uring has access to such files and no other syscall can use them. See <b>IOSQE_FIXED_FILE</b> and <b>IORING_REGISTER_FILES</b>.</p> <p>Available since 5.15.</p>  </dd> 
<dt><b>IORING_OP_OPENAT2</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-openat2/">openat2</a></b>(2) system call. <i>fd</i> is the <i>dirfd</i> argument, <i>addr</i> must contain a pointer to the <i>*pathname</i> argument, <i>len</i> should contain the size of the open_how structure, and <i>off</i> should be set to the address of the open_how structure. See also <b><a href="/docs/linux/man/2-openat2/">openat2</a></b>(2) for the general description of the related system call. Available since 5.6. <p>If the <i>file_index</i> field is set to a positive number, the file won't be installed into the normal file table as usual but will be placed into the fixed file table at index <i>file_index - 1.</i> In this case, instead of returning a file descriptor, the result will contain either 0 on success or an error. If the index points to a valid empty slot, the installation is guaranteed to not fail. If there is already a file in the slot, it will be replaced, similar to <b>IORING_OP_FILES_UPDATE</b>. Please note that only io_uring has access to such files and no other syscall can use them. See <b>IOSQE_FIXED_FILE</b> and <b>IORING_REGISTER_FILES</b>.</p> <p>Available since 5.15.</p>  </dd> 
<dt><b>IORING_OP_CLOSE</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-close/">close</a></b>(2) system call. <i>fd</i> is the file descriptor to be closed. See also <b><a href="/docs/linux/man/2-close/">close</a></b>(2) for the general description of the related system call. Available since 5.6. If the <i>file_index</i> field is set to a positive number, this command can be used to close files that were direct opened through <b>IORING_OP_OPENAT</b>, <b>IORING_OP_OPENAT2</b>, or <b>IORING_OP_ACCEPT</b> using the io_uring specific direct descriptors. Note that only one of the descriptor fields may be set. The direct close feature is available since the 5.15 kernel, where direct descriptors were introduced.  </dd> 
<dt><b>IORING_OP_STATX</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2) system call. <i>fd</i> is the <i>dirfd</i> argument, <i>addr</i> must contain a pointer to the <i>*pathname</i> string, <i>statx_flags</i> is the <i>flags</i> argument, <i>len</i> should be the <i>mask</i> argument, and <i>off</i> must contain a pointer to the <i>statxbuf</i> to be filled in. See also <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2) for the general description of the related system call. Available since 5.6.  </dd> 
<dt><b>IORING_OP_READ</b></dt> 
 
<dt><b>IORING_OP_WRITE</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-pread/">pread</a></b>(2) or <b><a href="/docs/linux/man/2-pwrite/">pwrite</a></b>(2) system call. <i>fd</i> is the file descriptor to be operated on, <i>addr</i> contains the buffer in question, <i>len</i> contains the length of the IO operation, and <i>offs</i> contains the read or write offset. If <i>fd</i> does not refer to a seekable file, <i>off</i> must be set to zero or -1. If <i>offs</i> is set to <b>-1</b> , the offset will use (and advance) the file position, like the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2) system calls. These are non-vectored versions of the <b>IORING_OP_READV</b> and <b>IORING_OP_WRITEV</b> opcodes. See also <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2) for the general description of the related system call. Available since 5.6.  </dd> 
<dt><b>IORING_OP_SPLICE</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) system call. <i>splice_fd_in</i> is the file descriptor to read from, <i>splice_off_in</i> is an offset to read from, <i>fd</i> is the file descriptor to write to, <i>off</i> is an offset from which to start writing to. A sentinel value of <b>-1</b> is used to pass the equivalent of a NULL for the offsets to <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2). <i>len</i> contains the number of bytes to copy. <i>splice_flags</i> contains a bit mask for the flag field associated with the system call. Please note that one of the file descriptors must refer to a pipe. See also <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) for the general description of the related system call. Available since 5.7.  </dd> 
<dt><b>IORING_OP_TEE</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-tee/">tee</a></b>(2) system call. <i>splice_fd_in</i> is the file descriptor to read from, <i>fd</i> is the file descriptor to write to, <i>len</i> contains the number of bytes to copy, and <i>splice_flags</i> contains a bit mask for the flag field associated with the system call. Please note that both of the file descriptors must refer to a pipe. See also <b><a href="/docs/linux/man/2-tee/">tee</a></b>(2) for the general description of the related system call. Available since 5.8.  </dd> 
<dt><b>IORING_OP_FILES_UPDATE</b></dt> 
<dd>This command is an alternative to using <b>IORING_REGISTER_FILES_UPDATE</b> which then works in an async fashion, like the rest of the io_uring commands. The arguments passed in are the same. <i>addr</i> must contain a pointer to the array of file descriptors, <i>len</i> must contain the length of the array, and <i>off</i> must contain the offset at which to operate. Note that the array of file descriptors pointed to in <i>addr</i> must remain valid until this operation has completed. Available since 5.6.  </dd> 
<dt><b>IORING_OP_PROVIDE_BUFFERS</b></dt> 
<dd>This command allows an application to register a group of buffers to be used by commands that read/receive data. Using buffers in this manner can eliminate the need to separate the poll + read, which provides a convenient point in time to allocate a buffer for a given request. It's often infeasible to have as many buffers available as pending reads or receive. With this feature, the application can have its pool of buffers ready in the kernel, and when the file or socket is ready to read/receive data, a buffer can be selected for the operation. <i>fd</i> must contain the number of buffers to provide, <i>addr</i> must contain the starting address to add buffers from, <i>len</i> must contain the length of each buffer to add from the range, <i>buf_group</i> must contain the group ID of this range of buffers, and <i>off</i> must contain the starting buffer ID of this range of buffers. With that set, the kernel adds buffers starting with the memory address in <i>addr,</i> each with a length of <i>len.</i> Hence the application should provide <i>len * fd</i> worth of memory in <i>addr.</i> Buffers are grouped by the group ID, and each buffer within this group will be identical in size according to the above arguments. This allows the application to provide different groups of buffers, and this is often used to have differently sized buffers available depending on what the expectations are of the individual request. When submitting a request that should use a provided buffer, the <b>IOSQE_BUFFER_SELECT</b> flag must be set, and <i>buf_group</i> must be set to the desired buffer group ID where the buffer should be selected from. Available since 5.7.  </dd> 
<dt><b>IORING_OP_REMOVE_BUFFERS</b></dt> 
<dd>Remove buffers previously registered with <b>IORING_OP_PROVIDE_BUFFERS</b>. <i>fd</i> must contain the number of buffers to remove, and <i>buf_group</i> must contain the buffer group ID from which to remove the buffers. Available since 5.7.  </dd> 
<dt><b>IORING_OP_SHUTDOWN</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-shutdown/">shutdown</a></b>(2) system call. <i>fd</i> is the file descriptor to the socket being shutdown, and <i>len</i> must be set to the <i>how</i> argument. No no other fields should be set. Available since 5.11.  </dd> 
<dt><b>IORING_OP_RENAMEAT</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-renameat2/">renameat2</a></b>(2) system call. <i>fd</i> should be set to the <i>olddirfd</i>, <i>addr</i> should be set to the <i>oldpath</i>, <i>len</i> should be set to the <i>newdirfd</i>, <i>addr</i> should be set to the <i>oldpath</i>, <i>addr2</i> should be set to the <i>newpath</i>, and finally <i>rename_flags</i> should be set to the <i>flags</i> passed in to <b><a href="/docs/linux/man/2-renameat2/">renameat2</a></b>(2). Available since 5.11.  </dd> 
<dt><b>IORING_OP_UNLINKAT</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-unlinkat/">unlinkat</a></b>(2) system call. <i>fd</i> should be set to the <i>dirfd</i>, <i>addr</i> should be set to the <i>pathname</i>, and <i>unlink_flags</i> should be set to the <i>flags</i> being passed in to <b><a href="/docs/linux/man/2-unlinkat/">unlinkat</a></b>(2). Available since 5.11.  </dd> 
<dt><b>IORING_OP_MKDIRAT</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-mkdirat/">mkdirat</a></b>(2) system call. <i>fd</i> should be set to the <i>dirfd</i>, <i>addr</i> should be set to the <i>pathname</i>, and <i>len</i> should be set to the <i>mode</i> being passed in to <b><a href="/docs/linux/man/2-mkdirat/">mkdirat</a></b>(2). Available since 5.15.  </dd> 
<dt><b>IORING_OP_SYMLINKAT</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-symlinkat/">symlinkat</a></b>(2) system call. <i>fd</i> should be set to the <i>newdirfd</i>, <i>addr</i> should be set to the <i>target</i> and <i>addr2</i> should be set to the <i>linkpath</i> being passed in to <b><a href="/docs/linux/man/2-symlinkat/">symlinkat</a></b>(2). Available since 5.15.  </dd> 
<dt><b>IORING_OP_LINKAT</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-linkat/">linkat</a></b>(2) system call. <i>fd</i> should be set to the <i>olddirfd</i>, <i>addr</i> should be set to the <i>oldpath</i>, <i>len</i> should be set to the <i>newdirfd</i>, <i>addr2</i> should be set to the <i>newpath</i>, and <i>hardlink_flags</i> should be set to the <i>flags</i> being passed in to <b><a href="/docs/linux/man/2-linkat/">linkat</a></b>(2). Available since 5.15.  </dd> 
<dt><b>IORING_OP_MSG_RING</b></dt> 
<dd>Send a message to an io_uring. <i>fd</i> must be set to a file descriptor of a ring that the application has access to, <i>len</i> can be set to any 32-bit value that the application wishes to pass on, and <i>off</i> should be set any 64-bit value that the application wishes to send. On the target ring, a CQE will be posted with the <i>res</i> field matching the <i>len</i> set, and a <i>user_data</i> field matching the <i>off</i> value being passed in. This request type can be used to either just wake or interrupt anyone waiting for completions on the target ring, or it can be used to pass messages via the two fields. Available since 5.18.  </dd> 
<dt><b>IORING_OP_SOCKET</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2) system call. <i>fd</i> must contain the communication domain, <i>off</i> must contain the communication type, <i>len</i> must contain the protocol, and <i>rw_flags</i> is currently unused and must be set to zero. See also <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2) for the general description of the related system call. Available since 5.19. <p>If the <i>file_index</i> field is set to a positive number, the file won't be installed into the normal file table as usual but will be placed into the fixed file table at index <i>file_index</i> - 1. In this case, instead of returning a file descriptor, the result will contain either 0 on success or an error. If the index points to a valid empty slot, the installation is guaranteed to not fail. If there is already a file in the slot, it will be replaced, similar to <b>IORING_OP_FILES_UPDATE</b>. Please note that only io_uring has access to such files and no other syscall can use them. See <b>IOSQE_FIXED_FILE</b> and <b>IORING_REGISTER_FILES</b>.</p> <p>Available since 5.19.</p>  </dd> 
<dt><b>IORING_OP_URING_CMD</b></dt> 
<dd>Issues an asynchronous, per-file private operation, similar to <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2). Further information may be found in the dedicated man page of <b>IORING_OP_URING_CMD</b>. <p>Available since 5.19.</p>  </dd> 
<dt><b>IORING_OP_SEND_ZC</b></dt> 
<dd>Issue the zerocopy equivalent of a <b><a href="/docs/linux/man/2-send/">send</a>(2)</b> system call. Similar to <b>IORING_OP_SEND</b>, but tries to avoid making intermediate copies of data. Zerocopy execution is not guaranteed and may fall back to copying. The request may also fail with <b>-EOPNOTSUPP</b>, when a protocol doesn't support zerocopy, in which case users are recommended to use copying sends instead. <p>The <i>flags</i> field of the first <i>struct io_uring_cqe</i> may likely contain <b>IORING_CQE_F_MORE</b>, which means that there will be a second completion event / notification for the request, with the <i>user_data</i> field set to the same value. The user must not modify the data buffer until the notification is posted. The first cqe follows the usual rules and so its <i>res</i> field will contain the number of bytes sent or a negative error code. The notification's <i>res</i> field will be set to zero and the <i>flags</i> field will contain <b>IORING_CQE_F_NOTIF</b>. The two step model is needed because the kernel may hold on to buffers for a long time, e.g. waiting for a TCP ACK, and having a separate cqe for request completions allows userspace to push more data without extra delays. Note, notifications are only responsible for controlling the lifetime of the buffers, and as such don't mean anything about whether the data has atually been sent out or received by the other end. Even errored requests may generate a notification, and the user must check for <b>IORING_CQE_F_MORE</b> rather than relying on the result.</p> <p><i>fd</i> must be set to the socket file descriptor, <i>addr</i> must contain a pointer to the buffer, <i>len</i> denotes the length of the buffer to send, and <i>msg_flags</i> holds the flags associated with the system call. When <i>addr2</i> is non-zero it points to the address of the target with <i>addr_len</i> specifying its size, turning the request into a <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) system call equivalent.</p> <p>Available since 6.0.</p> <p>This command also supports the following modifiers in <i>ioprio:</i></p>  </dd>
</dl>
<p> <br/> <b>IORING_RECVSEND_POLL_FIRST</b> If set, io_uring will assume the socket is currently full and attempting to send data will be unsuccessful. For this case, io_uring will arm internal poll and trigger a send of the data when there is enough space available. This initial send attempt can be wasteful for the case where the socket is expected to be full, setting this flag will bypass the initial send attempt and go straight to arming poll. If poll does indicate that data can be sent, the operation will proceed.</p>
<p><b>IORING_RECVSEND_FIXED_BUF</b> If set, instructs io_uring to use a pre-mapped buffer. The <i>buf_index</i> field should contain an index into an array of fixed buffers. See <b>io_uring_register</b>(2) for details on how to setup a context for fixed buffer I/O. <br/>
</p>
<dl> 
<dt><b>IORING_OP_SENDMSG_ZC</b></dt> 
<dd>Issue the zerocopy equivalent of a <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) system call. Works just like <b>IORING_OP_SENDMSG</b>, but like <b>IORING_OP_SEND_ZC</b> supports <b>IORING_RECVSEND_FIXED_BUF</b>. For additional notes regarding zero copy see <b>IORING_OP_SEND_ZC</b>. <p>Available since 6.1</p>  </dd> 
<dt><b>IORING_OP_WAITID</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2) system call. <i>len</i> must contain the idtype being queried/waited for and <i>fd</i> must contain the 'pid' (or id) being waited for. <i>file_index</i> is the 'options' being set (the child state changes to wait for). <i>addr2</i> is a pointer to siginfo_t, if any, being filled in. See also <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2) for the general description of the related system call. Available since 6.5.  </dd> 
<dt><b>IORING_OP_SETXATTR</b></dt> 
 
<dt><b>IORING_OP_GETXATTR</b></dt> 
 
<dt><b>IORING_OP_FSETXATTR</b></dt> 
 
<dt><b>IORING_OP_FGETXATTR</b></dt> 
<dd>Issue the equivalent of a <b><a href="/docs/linux/man/2-setxattr/">setxattr</a></b>(2) or <b><a href="/docs/linux/man/2-getxattr/">getxattr</a></b>(2) or <b><a href="/docs/linux/man/2-fsetxattr/">fsetxattr</a></b>(2) or <b><a href="/docs/linux/man/2-fgetxattr/">fgetxattr</a></b>(2) system call. <i>addr</i> must contain a pointer to a buffer containing the name of the extended attribute. <i>addr2</i> must contain a pointer to a buffer of maximum length <i>len</i>, in which the value of the extended attribute is to be placed or is read from. Additional flags maybe provided in <i>xattr_flags</i>. For <b><a href="/docs/linux/man/2-setxattr/">setxattr</a></b>(2) or <b><a href="/docs/linux/man/2-getxattr/">getxattr</a></b>(2) <i>addr3</i> must contain a pointer to the path of the file. For <b><a href="/docs/linux/man/2-fsetxattr/">fsetxattr</a></b>(2) or <b><a href="/docs/linux/man/2-fgetxattr/">fgetxattr</a></b>(2) <i>fd</i> must contain the file descriptor of the file. <p>Available since 5.19.</p>  </dd> 
<dt><b>IORING_OP_BIND</b></dt> 
<dd>Issues the equivalent of the <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) system call. <i>fd</i> must contain the file descriptor of the socket, <i>addr</i> must contain a pointer to the sockaddr struct containing the address to assign and <i>addr2</i> must contain the length of the address. <p>Available since 6.11.</p>  </dd> 
<dt><b>IORING_OP_LISTEN</b></dt> 
<dd>Issues the equivalent of the <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2) system call. <i>fd</i> must contain the file descriptor of the socket and <i>len</i> must contain the backlog parameter, i.e. the maximum amount of pending queued connections. <p>Available since 6.11.</p>  </dd> 
<dt><b>IORING_OP_FTRUNCATE</b></dt> 
<dd>Issues the equivalent of the <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2) system call. <i>fd</i> must contain the file descriptor of the file to truncate and <i>off</i> must contain the length to which the file will be truncated. <p>Available since 6.9.</p>  </dd> 
<dt><b>IORING_OP_READ_MULTISHOT</b></dt> 
<dd>Like <b>IORING_OP_READ</b>, but similar to requests prepared with <i>io_uring_prep_multishot_accept</i>(3) additional reads and thus CQEs will be performed based on this single SQE once there is more data available. Is restricted to pollable files and will fall back to single shot if the file does not support <b>NOWAIT</b>. Like other multishot type requests, the application should look at the CQE flags and see if <b>IORING_CQE_F_MORE</b> is set on completion as an indication of whether or not the read request will generate further CQEs. Available since 6.7.  </dd> 
<dt><b>IORING_OP_FUTEX_WAIT</b></dt> 
<dd>Issues the equivalent of the <b><a href="/docs/linux/man/2-futex_wait/">futex_wait</a></b>(2) system call. <i>addr</i> must hold a pointer to the futex, <i>addr2</i> must hold the value to which the futex has to be changed so this caller to <b><a href="/docs/linux/man/2-futex_wait/">futex_wait</a></b>(2) can be woken by a call to <b><a href="/docs/linux/man/2-futex_wake/">futex_wake</a></b>(2), <i>addr3</i> must hold the bitmask of this <b><a href="/docs/linux/man/2-futex_wait/">futex_wait</a></b>(2) caller. For a caller of <b><a href="/docs/linux/man/2-futex_wake/">futex_wake</a></b>(2) to wake a waiter additionally the bitmask of the waiter and waker must have at least one set bit in common. <i>fd</i> must contain additional flags passed in. <p>Available since 6.7.</p>  </dd> 
<dt><b>IORING_OP_FUTEX_WAKE</b></dt> 
<dd>Issues the equivalent of the <b><a href="/docs/linux/man/2-futex_wake/">futex_wake</a></b>(2) system call. <i>addr</i> must hold a pointer to the futex, <i>addr2</i> must hold the maximum number of waiters waiting on this futex to wake, <i>addr3</i> must hold the bitmask of this <b><a href="/docs/linux/man/2-futex_wake/">futex_wake</a></b>(2) call. To wake a waiter additionally the bitmask of the waiter and waker must have at least one set bit in common. <i>fd</i> must contain additional flags passed in. <p>Available since 6.7.</p>  </dd> 
<dt><b>IORING_OP_FUTEX_WAITV</b></dt> 
<dd>Issues the equivalent of the <b><a href="/docs/linux/man/2-futex_waitv/">futex_waitv</a></b>(2) system call. <i>addr</i> must hold a pointer to the futexv struct, <i>len</i> must hold the length of the futexv struct, which may not be 0 and must be smaller than <b>FUTEX_WAITV_MAX</b> (as of 6.11 == 128). <p>Available since 6.7.</p>  </dd> 
<dt><b>IORING_OP_FIXED_FD_INSTALL</b></dt> 
<dd>This operation is used to insert a registered file into the regular process file table. Consequently <i>fd</i> must contain the file index and <b>IOSQE_FIXED_FILE</b> must be set. The resulting regular fd is returned via cqe-&gt;res. Additional flags may be passed in via <i>install_fd_flags</i>. Currently supported flags are: <b>IORING_FIXED_FD_NO_CLOEXEC</b>, which overrides a potentially set <b>O_CLOEXEC</b> flag set on the initial file. <p>Available since 6.8.</p>  </dd> 
<dt><b>IORING_OP_PIPE</b></dt> 
<dd>This operation is used to create a pipe, a set of file descriptors that can be used for communication. The pipe may either be created as a set of normal file descriptors, or it can be created as fixed/direct descriptors. <i>addr</i> must contain a pointer to an array of two integers, where upon successful completion of the request, index 0 will contain the read side and index 1 the write side of the pipe. <i>pipe_flags</i> may contain flags associated with pipe creation. Currently <b>O_CLOEXEC | O_NONBLOCK | O_DIRECT | O_NOTIFICATION_PIPE</b> are supported. <i>file_index</i> may contain the the desired starting point for a fixed descriptor pipe creation. If this is set to <b>0,</b> then regular file descriptors are used. If set to <b>IORING_FILE_INDEX_ALLOC,</b> then the kernel will allocate descriptors from the previously registered direct descriptor table. If set to any non-zero value, then it sets the exact direct descriptor value for index 0 of the pipe, and index 1 will be the following integer value. <p>If used with direct descriptors rather than normal file descriptors, a direct descriptor table must have been previously registered with the kernel.</p> <p>Available since 6.16.</p>  </dd> 
<dt><b>IORING_OP_RECV_ZC</b></dt> 
<dd>Receive data from a socket using zero-copy techniques. Unlike <b>IORING_OP_RECV</b>, this operation does not use a user-provided buffer. Instead, data is delivered through a pre-registered zero-copy RX interface queue. <i>fd</i> must be set to the socket file descriptor. <i>zcrx_ifq_idx</i> specifies the index of the registered zero-copy RX interface queue. <i>len</i> specifies the maximum amount of data to receive. <i>ioprio</i> can contain flags such as <b>IORING_RECVSEND_POLL_FIRST</b> and <b>IORING_RECV_MULTISHOT</b>. This operation requires multishot mode. <p>Before using this command, a zero-copy RX interface queue must be registered via <b>io_uring_register</b>(2) using <b>IORING_REGISTER_ZCRX_IFQ</b>. Data completions are posted as auxiliary CQEs.</p> <p>Available since 6.15.</p>  </dd> 
<dt><b>IORING_OP_EPOLL_WAIT</b></dt> 
<dd>Wait for events on an epoll instance. This is an async version of <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2). <i>fd</i> must be set to the epoll file descriptor, <i>addr</i> must point to an array of <i>struct epoll_event</i> to receive the events, and <i>len</i> must contain the maximum number of events to return. <p>The primary use case is for legacy event loops that still use epoll for some file descriptors. By using io_uring to wait on epoll events, the application can unify its event handling through io_uring while maintaining backwards compatibility with epoll-based components.</p> <p>Available since 6.15.</p>  </dd> 
<dt><b>IORING_OP_READV_FIXED</b></dt> 
 
<dt><b>IORING_OP_WRITEV_FIXED</b></dt> 
<dd>Vectored read and write operations using pre-registered buffers, combining the functionality of <b>IORING_OP_READV</b>/<b>IORING_OP_WRITEV</b> with <b>IORING_OP_READ_FIXED</b>/<b>IORING_OP_WRITE_FIXED</b>. The <i>buf_index</i> field specifies the index into the registered buffer table. Unlike the non-fixed vectored operations, the iovec entries point into the registered buffer region. This allows vectored I/O while still benefiting from the reduced overhead of pre-registered buffers. <p>Available since 6.15.</p>  </dd> 
<dt><b>IORING_OP_NOP128</b></dt> 
<dd>No operation, similar to <b>IORING_OP_NOP</b>, but explicitly uses a 128-byte SQE. This can be useful for testing or alignment purposes when using mixed 64/128-byte SQE rings (<b>IORING_SETUP_SQE_MIXED</b>). <p>Available since 6.19.</p>  </dd> 
<dt><b>IORING_OP_URING_CMD128</b></dt> 
<dd>Passthrough command to the underlying file, identical to <b>IORING_OP_URING_CMD</b>, but explicitly uses a 128-byte SQE. The extra 64 bytes provide additional space for command-specific data. This is useful with <b>IORING_SETUP_SQE_MIXED</b> rings where some commands need the larger SQE size while others do not. <p>See <b>IORING_OP_URING_CMD</b> for general usage details.</p> <p>Available since 6.19.</p>  </dd>
</dl>
<p>The <i>flags</i> field is a bit mask. The supported flags are:</p>
<dl> 
<dt><b>IOSQE_FIXED_FILE</b></dt> 
<dd>When this flag is specified, <i>fd</i> is an index into the files array registered with the io_uring instance (see the <b>IORING_REGISTER_FILES</b> section of the <b>io_uring_register</b>(2) man page). Note that this isn't always available for all commands. If used on a command that doesn't support fixed files, the SQE will error with <b>-EBADF</b>. Available since 5.1.</dd> 
<dt><b>IOSQE_IO_DRAIN</b></dt> 
<dd>When this flag is specified, the SQE will not be started before previously submitted SQEs have completed, and new SQEs will not be started before this one completes. Available since 5.2.</dd> 
<dt><b>IOSQE_IO_LINK</b></dt> 
<dd>When this flag is specified, the SQE forms a link with the next SQE in the submission ring. That next SQE will not be started before the previous request completes. This, in effect, forms a chain of SQEs, which can be arbitrarily long. The tail of the chain is denoted by the first SQE that does not have this flag set. Chains are not supported across submission boundaries. Even if the last SQE in a submission has this flag set, it will still terminate the current chain. This flag has no effect on previous SQE submissions, nor does it impact SQEs that are outside of the chain tail. This means that multiple chains can be executing in parallel, or chains and individual SQEs. Only members inside the chain are serialized. A chain of SQEs will be broken if any request in that chain ends in error. io_uring considers any unexpected result an error. This means that, eg, a short read will also terminate the remainder of the chain. If a chain of SQE links is broken, the remaining unstarted part of the chain will be terminated and completed with <b>-ECANCELED</b> as the error code. Available since 5.3.</dd> 
<dt><b>IOSQE_IO_HARDLINK</b></dt> 
<dd>Like IOSQE_IO_LINK, but it doesn't sever regardless of the completion result. Note that the link will still sever if we fail submitting the parent request, hard links are only resilient in the presence of completion results for requests that did submit correctly. <b>IOSQE_IO_HARDLINK</b> implies <b>IOSQE_IO_LINK</b>. Available since 5.5.</dd> 
<dt><b>IOSQE_ASYNC</b></dt> 
<dd>Normal operation for io_uring is to try and issue an sqe as non-blocking first, and if that fails, execute it in an async manner. To support more efficient overlapped operation of requests that the application knows/assumes will always (or most of the time) block, the application can ask for an sqe to be issued async from the start. Available since 5.6.</dd> 
<dt><b>IOSQE_BUFFER_SELECT</b></dt> 
<dd>Used in conjunction with the <b>IORING_OP_PROVIDE_BUFFERS</b> command, which registers a pool of buffers to be used by commands that read or receive data. When buffers are registered for this use case, and this flag is set in the command, io_uring will grab a buffer from this pool when the request is ready to receive or read data. If successful, the resulting CQE will have <b>IORING_CQE_F_BUFFER</b> set in the flags part of the struct, and the upper <b>IORING_CQE_BUFFER_SHIFT</b> bits will contain the ID of the selected buffers. This allows the application to know exactly which buffer was selected for the operation. If no buffers are available and this flag is set, then the request will fail with <b>-ENOBUFS</b> as the error code. Once a buffer has been used, it is no longer available in the kernel pool. The application must re-register the given buffer again when it is ready to recycle it (eg has completed using it). Available since 5.7.</dd> 
<dt><b>IOSQE_CQE_SKIP_SUCCESS</b></dt> 
<dd>Don't generate a CQE if the request completes successfully. If the request fails, an appropriate CQE will be posted as usual and if there is no <b>IOSQE_IO_HARDLINK,</b> CQEs for all linked requests will be omitted. The notion of failure/success is opcode specific and is the same as with breaking chains of <b>IOSQE_IO_LINK</b>. One special case is when the request has a linked timeout, then the CQE generation for the linked timeout is decided solely by whether it has <b>IOSQE_CQE_SKIP_SUCCESS</b> set, regardless whether it timed out or was canceled. In other words, if a linked timeout has the flag set, it's guaranteed to not post a CQE. <p>The semantics are chosen to accommodate several use cases. First, when all but the last request of a normal link without linked timeouts are marked with the flag, only one CQE per link is posted. Additionally, it enables suppression of CQEs in cases where the side effects of a successfully executed operation is enough for userspace to know the state of the system. One such example would be writing to a synchronisation file.</p> <p>This flag is incompatible with <b>IOSQE_IO_DRAIN</b>. Using both of them in a single ring is undefined behavior, even when they are not used together in a single request. Currently, after the first request with <b>IOSQE_CQE_SKIP_SUCCESS</b>, all subsequent requests marked with drain will be failed at submission time. Note that the error reporting is best effort only, and restrictions may change in the future.</p> <p>Available since 5.17.</p>  </dd>
</dl>
<p><i>ioprio</i> specifies the I/O priority. See <b><a href="/docs/linux/man/2-ioprio_get/">ioprio_get</a></b>(2) for a description of Linux I/O priorities.</p>
<p><i>fd</i> specifies the file descriptor against which the operation will be performed, with the exception noted above.</p>
<p>If the operation is one of <b>IORING_OP_READ_FIXED</b> or <b>IORING_OP_WRITE_FIXED</b>, <i>addr</i> and <i>len</i> must fall within the buffer located at <i>buf_index</i> in the fixed buffer array. If the operation is either <b>IORING_OP_READV</b> or <b>IORING_OP_WRITEV</b>, then <i>addr</i> points to an iovec array of <i>len</i> entries.</p>
<p><i>rw_flags</i>, specified for read and write operations, contains a bitwise OR of per-I/O flags, as described in the <b><a href="/docs/linux/man/2-preadv2/">preadv2</a></b>(2) man page.</p>
<p>The <i>fsync_flags</i> bit mask may contain either 0, for a normal file integrity sync, or <b>IORING_FSYNC_DATASYNC</b> to provide data sync only semantics. See the descriptions of <b>O_SYNC</b> and <b>O_DSYNC</b> in the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) manual page for more information.</p>
<p>The bits that may be set in <i>poll_events</i> are defined in <i>&lt;poll.h&gt;</i>, and documented in <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2).</p>
<p><i>user_data</i> is an application-supplied value that will be copied into the completion queue entry (see below). <i>buf_index</i> is an index into an array of fixed buffers, and is only valid if fixed buffers were registered. <i>personality</i> is the credentials id to use for this operation. See <b>io_uring_register</b>(2) for how to register personalities with io_uring. If set to 0, the current personality of the submitting task is used.</p>
<p>Once the submission queue entry is initialized, I/O is submitted by placing the index of the submission queue entry into the tail of the submission queue. After one or more indexes are added to the queue, and the queue tail is advanced, the <b>io_uring_enter</b>(2) system call can be invoked to initiate the I/O.</p>
<p>Completions use the following data structure:</p>

<pre>/*
 * IO completion data structure (Completion Queue Entry)
 */
struct io_uring_cqe {
    __u64    user_data; /* sqe-&gt;data submission passed back */
    __s32    res;       /* result code for this event */
    __u32    flags;
};
</pre><p><i>user_data</i> is copied from the field of the same name in the submission queue entry. The primary use case is to store data that the application will need to access upon completion of this particular I/O. The <i>flags</i> is used for certain commands, like <b>IORING_OP_POLL_ADD</b> or in conjunction with <b>IOSQE_BUFFER_SELECT</b> or <b>IORING_OP_MSG_RING</b>, see those entries for details. <i>res</i> is the operation-specific result, but io_uring-specific errors (e.g. flags or opcode invalid) are returned through this field. They are described in section <b>CQE</b> <b>ERRORS</b>.</p>
<p>For read and write opcodes, the return values match <i>errno</i> values documented in the <b><a href="/docs/linux/man/2-preadv2/">preadv2</a></b>(2) and <b><a href="/docs/linux/man/2-pwritev2/">pwritev2</a></b>(2) man pages, with <i>res</i> holding the equivalent of <i>-errno</i> for error cases, or the transferred number of bytes in case the operation is successful. Hence both error and success return can be found in that field in the CQE. For other request types, the return values are documented in the matching man page for that type, or in the opcodes section above for io_uring-specific opcodes.</p> <h2>RETURN VALUE</h2>
<p><b>io_uring_enter</b>(2) returns the number of I/Os successfully consumed. This can be zero if <i>to_submit</i> was zero or if the submission queue was empty. Note that if the ring was created with <b>IORING_SETUP_SQPOLL</b> specified, then the return value will generally be the same as <i>to_submit</i> as submission happens outside the context of the system call.</p>
<p>The errors related to a submission queue entry will be returned through a completion queue entry (see section <b>CQE</b> <b>ERRORS</b>), rather than through the system call itself.</p>
<p>Errors that occur not on behalf of a submission queue entry are returned via the system call directly. On such an error, a negative error code is returned. The caller should not rely on <i>errno</i> variable.</p> <h2>ERRORS</h2>
<p>These are the errors returned by <b>io_uring_enter</b>(2) system call.</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>The kernel was unable to allocate memory for the request, or otherwise ran out of resources to handle it. The application should wait for some completions and try again.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>EBADFD</b></dt> 
<dd><i>fd</i> is a valid file descriptor, but the io_uring ring is not in the right state (enabled). See <b>io_uring_register</b>(2) for details on how to enable the ring.</dd> 
<dt><b>EBADR</b></dt> 
<dd>At least one CQE was dropped even with the <b>IORING_FEAT_NODROP</b> feature, and there are no otherwise available CQEs. This clears the error state and so with no other changes the next call to <b>io_uring_enter</b>(2) will not have this error. This error should be extremely rare and indicates the machine is running critically low on memory. It may be reasonable for the application to terminate running unless it is able to safely handle any CQE being lost.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>If the <b>IORING_FEAT_NODROP</b> feature flag is set, then <b>EBUSY</b> will be returned if there were overflow entries, <b>IORING_ENTER_GETEVENTS</b> flag is set and not all of the overflow entries were able to be flushed to the CQ ring. <p>Without <b>IORING_FEAT_NODROP</b> the application is attempting to overcommit the number of requests it can have pending. The application should wait for some completions and try again. May occur if the application tries to queue more requests than we have room for in the CQ ring, or if the application attempts to wait for more events without having reaped the ones already present in the CQ ring.</p> </dd> 
<dt><b>EEXIST</b></dt> 
<dd>The thread submitting the work is invalid. This may occur if <b>IORING_ENTER_GETEVENTS</b> and <b>IORING_SETUP_DEFER_TASKRUN</b> is set, but the submitting thread is not the thread that initially created or enabled the io_uring associated with <i>fd.</i></dd> 
<dt><b>EINVAL</b></dt> 
<dd>Some bits in the <i>flags</i> argument are invalid.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>An invalid user space address was specified for the <i>sig</i> argument.</dd> 
<dt><b>ENXIO</b></dt> 
<dd>The io_uring instance is in the process of being torn down.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd><i>fd</i> does not refer to an io_uring instance.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The operation was interrupted by a delivery of a signal before it could complete; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7). Can happen while waiting for events with <b>IORING_ENTER_GETEVENTS.</b></dd> 
<dt><b>EOWNERDEAD</b></dt> 
<dd>The ring has been setup with <b>IORING_SETUP_SQPOLL</b> and the sq poll kernel thread has been killed.  </dd>
</dl> <h2>CQE ERRORS</h2>
<p>These io_uring-specific errors are returned as a negative value in the <i>res</i> field of the completion queue entry.</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The <i>flags</i> field or <i>opcode</i> in a submission queue entry is not allowed due to registered restrictions. See <b>io_uring_register</b>(2) for details on how restrictions work.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fd</i> field in the submission queue entry is invalid, or the <b>IOSQE_FIXED_FILE</b> flag was set in the submission queue entry, but no files were registered with the io_uring instance.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>buffer is outside of the process' accessible address space</dd> 
<dt><b>EFAULT</b></dt> 
<dd><b>IORING_OP_READ_FIXED</b> or <b>IORING_OP_WRITE_FIXED</b> was specified in the <i>opcode</i> field of the submission queue entry, but either buffers were not registered for this io_uring instance, or the address range described by <i>addr</i> and <i>len</i> does not fit within the buffer registered at <i>buf_index</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>flags</i> field or <i>opcode</i> in a submission queue entry is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>buf_index</i> member of the submission queue entry is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>personality</i> field in a submission queue entry is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>IORING_OP_READV</b> or <b>IORING_OP_WRITEV</b> was specified in the submission queue entry, but the io_uring instance has fixed buffers registered.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>IORING_OP_READ_FIXED</b> or <b>IORING_OP_WRITE_FIXED</b> was specified in the submission queue entry, and the <i>buf_index</i> is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>IORING_OP_READV</b>, <b>IORING_OP_WRITEV</b>, <b>IORING_OP_READ_FIXED</b>, <b>IORING_OP_WRITE_FIXED</b> or <b>IORING_OP_FSYNC</b> was specified in the submission queue entry, but the io_uring instance was configured for IOPOLLing, or any of <i>addr</i>, <i>ioprio</i>, <i>off</i>, <i>len</i>, or <i>buf_index</i> was set in the submission queue entry.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>IORING_OP_POLL_ADD</b> or <b>IORING_OP_POLL_REMOVE</b> was specified in the <i>opcode</i> field of the submission queue entry, but the io_uring instance was configured for busy-wait polling (<b>IORING_SETUP_IOPOLL</b>), or any of <i>ioprio</i>, <i>off</i>, <i>len</i>, or <i>buf_index</i> was non-zero in the submission queue entry.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>IORING_OP_POLL_ADD</b> was specified in the <i>opcode</i> field of the submission queue entry, and the <i>addr</i> field was non-zero.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd><i>opcode</i> is valid, but not supported by this kernel.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd><b>IOSQE_BUFFER_SELECT</b> was set in the <i>flags</i> field of the submission queue entry, but the <i>opcode</i> doesn't support buffer selection.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>IORING_OP_TIMEOUT</b> was specified, but <i>timeout_flags</i> specified more than one clock source or <b>IORING_TIMEOUT_MULTISHOT</b> was set alongside <b>IORING_TIMEOUT_ABS</b>.</dd>
</dl>
