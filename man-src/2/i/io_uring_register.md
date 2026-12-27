---
title: "io_uring_register(2)"
name: "io_uring_register"
section: "2"
letter: "i"
url: "/docs/linux/man/2-io_uring_register/"
description: "io_uring_register – register files or user buffers for asynchronous I/O"
---

<p>io_uring_register – register files or user buffers for asynchronous I/O</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register(unsigned int fd, unsigned int opcode,
                      void *arg, unsigned int nr_args);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register</b>(2) system call registers resources (e.g. user buffers, files, eventfd, personality, restrictions) for use in an <b>io_uring</b>(7) instance referenced by <i>fd</i>. Registering files or user buffers allows the kernel to take long term references to internal data structures or create long term mappings of application memory, greatly reducing per-I/O overhead.</p>
<p><i>fd</i> is the file descriptor returned by a call to <b>io_uring_setup</b>(2). If <i>opcode</i> has the flag <b>IORING_REGISTER_USE_REGISTERED_RING</b> ored into it, <i>fd</i> is instead the index of a registered ring fd.</p>
<p><i>opcode</i> can be one of:</p>

<dl> 
<dt><b>IORING_REGISTER_BUFFERS</b></dt> 
<dd><i>arg</i> points to a <i>struct iovec</i> array of <i>nr_args</i> entries. The buffers associated with the iovecs will be locked in memory and charged against the user's <b>RLIMIT_MEMLOCK</b> resource limit. See <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2) for more information. Additionally, there is a size limit of 1GiB per buffer. Currently, the buffers must be anonymous, non-file-backed memory, such as that returned by <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) or <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) with the <b>MAP_ANONYMOUS</b> flag set. It is expected that this limitation will be lifted in the future. Huge pages are supported as well. Note that the entire huge page will be pinned in the kernel, even if only a portion of it is used. <p>After a successful call, the supplied buffers are mapped into the kernel and eligible for I/O. To make use of them, the application must specify the <b>IORING_OP_READ_FIXED</b> or <b>IORING_OP_WRITE_FIXED</b> opcodes in the submission queue entry (see the <i>struct io_uring_sqe</i> definition in <b>io_uring_enter</b>(2)), and set the <i>buf_index</i> field to the desired buffer index. The memory range described by the submission queue entry's <i>addr</i> and <i>len</i> fields must fall within the indexed buffer.</p> <p>It is perfectly valid to setup a large buffer and then only use part of it for an I/O, as long as the range is within the originally mapped region.</p> <p>An application can increase or decrease the size or number of registered buffers by first unregistering the existing buffers, and then issuing a new call to <b>io_uring_register</b>(2) with the new buffers.</p> <p>Note that before 5.13 registering buffers would wait for the ring to idle. If the application currently has requests in-flight, the registration will wait for those to finish before proceeding.</p> <p>An application need not unregister buffers explicitly before shutting down the io_uring instance. Note, however, that shutdown processing may run asynchronously within the kernel. As a result, it is not guaranteed that pages are immediately unpinned in this case. Available since 5.1.</p>  </dd> 
<dt><b>IORING_REGISTER_BUFFERS2</b></dt> 
<dd>Register buffers for I/O. Similar to <b>IORING_REGISTER_BUFFERS</b> but aims to have a more extensible ABI. <p><i>arg</i> points to a <i>struct</i> <i>io_uring_rsrc_register</i>, and <i>nr_args</i> should be set to the number of bytes in the structure.</p>  </dd>
<dd><pre>struct io_uring_rsrc_register {
    __u32 nr;
    __u32 flags;
    __u64 resv2;
    __aligned_u64 data;
    __aligned_u64 tags;
};
    </pre> </dd> 
 
<dd> <p>The <i>data</i> field contains a pointer to a <i>struct iovec</i> array of <i>nr</i> entries. The <i>tags</i> field should either be 0, then tagging is disabled, or point to an array of <i>nr</i> &quot;tags&quot; (unsigned 64 bit integers). If a tag is zero, then tagging for this particular resource (a buffer in this case) is disabled. Otherwise, after the resource had been unregistered and it's not used anymore, a CQE will be posted with <i>user_data</i> set to the specified tag and all other fields zeroed.</p> <p>The <i>flags</i> field supports the following flags:</p>  </dd> 
 
<dd><b>IORING_RSRC_REGISTER_SPARSE</b> If set, io_uring will register <i>nr</i> empty buffers, which need to be updated before use. When this flag is set, <i>data</i> and <i>tags</i> must be NULL. Available since 5.19.</dd> 
 
<dd> <p>Note that resource updates, e.g. <b>IORING_REGISTER_BUFFERS_UPDATE</b>, don't necessarily deallocate resources by the time it returns, but they might be held alive until all requests using it complete.</p> <p>Available since 5.13.</p>  </dd></dl>
<dl> 
<dt><b>IORING_REGISTER_BUFFERS_UPDATE</b></dt> 
<dd>Updates registered buffers with new ones, either turning a sparse entry into a real one, or replacing an existing entry. <p><i>arg</i> must contain a pointer to a <i>struct</i> <i>io_uring_rsrc_update2</i>, which contains an offset on which to start the update, and an array of <i>struct</i> <i>iovec</i>. <i>tags</i> points to an array of tags. <i>nr</i> must contain the number of descriptors in the passed in arrays. See <b>IORING_REGISTER_BUFFERS2</b> for the resource tagging description.</p>  </dd>
</dl>

<pre>struct io_uring_rsrc_update2 {
    __u32 offset;
    __u32 resv;
    __aligned_u64 data;
    __aligned_u64 tags;
    __u32 nr;
    __u32 resv2;
};
</pre>
<p>Available since 5.13.</p>

<dl> 
<dt><b>IORING_UNREGISTER_BUFFERS</b></dt> 
<dd>This operation takes no argument, and <i>arg</i> must be passed as NULL. All previously registered buffers associated with the io_uring instance will be released synchronously. Available since 5.1.  </dd> 
<dt><b>IORING_REGISTER_FILES</b></dt> 
<dd>Register files for I/O. <i>arg</i> contains a pointer to an array of <i>nr_args</i> file descriptors (signed 32 bit integers). <p>To make use of the registered files, the <b>IOSQE_FIXED_FILE</b> flag must be set in the <i>flags</i> member of the <i>struct io_uring_sqe</i>, and the <i>fd</i> member is set to the index of the file in the file descriptor array.</p> <p>The file set may be sparse, meaning that the <b>fd</b> field in the array may be set to <b>-1</b>. See <b>IORING_REGISTER_FILES_UPDATE</b> for how to update files in place.</p> <p>Note that before 5.13 registering files would wait for the ring to idle. If the application currently has requests in-flight, the registration will wait for those to finish before proceeding. See <b>IORING_REGISTER_FILES_UPDATE</b> for how to update an existing set without that limitation.</p> <p>Files are automatically unregistered when the io_uring instance is torn down. An application needs only unregister if it wishes to register a new set of fds. Available since 5.1.</p>  </dd> 
<dt><b>IORING_REGISTER_FILES2</b></dt> 
<dd>Register files for I/O. Similar to <b>IORING_REGISTER_FILES</b>. <p><i>arg</i> points to a <i>struct</i> <i>io_uring_rsrc_register</i>, and <i>nr_args</i> should be set to the number of bytes in the structure.</p> <p>The <i>data</i> field contains a pointer to an array of <i>nr</i> file descriptors (signed 32 bit integers). <i>tags</i> field should either be 0 or or point to an array of <i>nr</i> &quot;tags&quot; (unsigned 64 bit integers). See <b>IORING_REGISTER_BUFFERS2</b> for more info on resource tagging.</p> <p>Note that resource updates, e.g. <b>IORING_REGISTER_FILES_UPDATE</b>, don't necessarily deallocate resources, they might be held until all requests using that resource complete.</p> <p>Available since 5.13.</p>  </dd> 
<dt><b>IORING_REGISTER_FILES_UPDATE</b></dt> 
<dd>This operation replaces existing files in the registered file set with new ones, either turning a sparse entry (one where fd is equal to <b>-1</b>) into a real one, removing an existing entry (new one is set to <b>-1</b>), or replacing an existing entry with a new existing entry. <p><i>arg</i> must contain a pointer to a <i>struct</i> <i>io_uring_rsrc_update</i>, which contains an offset on which to start the update, and an array of file descriptors to use for the update. <i>nr_args</i> must contain the number of descriptors in the passed in array. Available since 5.5.</p> <p>File descriptors can be skipped if they are set to <b>IORING_REGISTER_FILES_SKIP</b>. Skipping an fd will not touch the file associated with the previous fd at that index. Available since 5.12.</p>  </dd> 
<dt><b>IORING_REGISTER_FILES_UPDATE2</b></dt> 
<dd>Similar to <b>IORING_REGISTER_FILES_UPDATE</b>, replaces existing files in the registered file set with new ones, either turning a sparse entry (one where fd is equal to <b>-1</b>) into a real one, removing an existing entry (new one is set to <b>-1</b>), or replacing an existing entry with a new existing entry. <p><i>arg</i> must contain a pointer to a <i>struct</i> <i>io_uring_rsrc_update2</i>, which contains an offset on which to start the update, and an array of file descriptors to use for the update stored in <i>data</i>. <i>tags</i> points to an array of tags. <i>nr</i> must contain the number of descriptors in the passed in arrays. See <b>IORING_REGISTER_BUFFERS2</b> for the resource tagging description.</p> <p>Available since 5.13.</p>  </dd> 
<dt><b>IORING_UNREGISTER_FILES</b></dt> 
<dd>This operation requires no argument, and <i>arg</i> must be passed as NULL. All previously registered files associated with the io_uring instance will be unregistered. Available since 5.1.  </dd> 
<dt><b>IORING_REGISTER_EVENTFD</b></dt> 
<dd>It's possible to use <b><a href="/docs/linux/man/2-eventfd/">eventfd</a></b>(2) to get notified of completion events on an io_uring instance. If this is desired, an eventfd file descriptor can be registered through this operation. <i>arg</i> must contain a pointer to the eventfd file descriptor, and <i>nr_args</i> must be 1. Note that while io_uring generally takes care to avoid spurious events, they can occur. Similarly, batched completions of CQEs may only trigger a single eventfd notification even if multiple CQEs are posted. The application should make no assumptions on number of events being available having a direct correlation to eventfd notifications posted. An eventfd notification must thus only be treated as a hint to check the CQ ring for completions. Available since 5.2. <p>An application can temporarily disable notifications, coming through the registered eventfd, by setting the <b>IORING_CQ_EVENTFD_DISABLED</b> bit in the <i>flags</i> field of the CQ ring. Available since 5.8.</p>  </dd> 
<dt><b>IORING_REGISTER_EVENTFD_ASYNC</b></dt> 
<dd>This works just like <b>IORING_REGISTER_EVENTFD</b>, except notifications are only posted for events that complete in an async manner. This means that events that complete inline while being submitted do not trigger a notification event. The arguments supplied are the same as for <b>IORING_REGISTER_EVENTFD</b>. Available since 5.6.  </dd> 
<dt><b>IORING_UNREGISTER_EVENTFD</b></dt> 
<dd>Unregister an eventfd file descriptor to stop notifications. Since only one eventfd descriptor is currently supported, this operation takes no argument, and <i>arg</i> must be passed as NULL and <i>nr_args</i> must be zero. Available since 5.2.  </dd> 
<dt><b>IORING_REGISTER_PROBE</b></dt> 
<dd>This operation returns a structure, io_uring_probe, which contains information about the opcodes supported by io_uring on the running kernel. <i>arg</i> must contain a pointer to a struct io_uring_probe, and <i>nr_args</i> must contain the size of the ops array in that probe struct. The ops array is of the type io_uring_probe_op, which holds the value of the opcode and a flags field. If the flags field has <b>IO_URING_OP_SUPPORTED</b> set, then this opcode is supported on the running kernel. Available since 5.6.  </dd> 
<dt><b>IORING_REGISTER_PERSONALITY</b></dt> 
<dd>This operation registers credentials of the running application with io_uring, and returns an id associated with these credentials. Applications wishing to share a ring between separate users/processes can pass in this credential id in the sqe <b>personality</b> field. If set, that particular sqe will be issued with these credentials. Must be invoked with <i>arg</i> set to NULL and <i>nr_args</i> set to zero. Available since 5.6.  </dd> 
<dt><b>IORING_UNREGISTER_PERSONALITY</b></dt> 
<dd>This operation unregisters a previously registered personality with io_uring. <i>nr_args</i> must be set to the id in question, and <i>arg</i> must be set to NULL. Available since 5.6.  </dd> 
<dt><b>IORING_REGISTER_ENABLE_RINGS</b></dt> 
<dd>This operation enables an io_uring ring started in a disabled state (<b>IORING_SETUP_R_DISABLED</b> was specified in the call to <b>io_uring_setup</b>(2)). While the io_uring ring is disabled, submissions are not allowed and registrations are not restricted. <p>After the execution of this operation, the io_uring ring is enabled: submissions and registration are allowed, but they will be validated following the registered restrictions (if any). This operation takes no argument, must be invoked with <i>arg</i> set to NULL and <i>nr_args</i> set to zero. Available since 5.10.</p>  </dd> 
<dt><b>IORING_REGISTER_RESTRICTIONS</b></dt> 
<dd><i>arg</i> points to a <i>struct io_uring_restriction</i> array of <i>nr_args</i> entries. <p>With an entry it is possible to allow an <b>io_uring_register</b>(2) <i>opcode</i>, or specify which <i>opcode</i> and <i>flags</i> of the submission queue entry are allowed, or require certain <i>flags</i> to be specified (these flags must be set on each submission queue entry).</p> <p>All the restrictions must be submitted with a single <b>io_uring_register</b>(2) call and they are handled as an allowlist (opcodes and flags not registered, are not allowed).</p> <p>Restrictions can be registered only if the io_uring ring started in a disabled state (<b>IORING_SETUP_R_DISABLED</b> must be specified in the call to <b>io_uring_setup</b>(2)).</p> <p>Available since 5.10.</p>  </dd> 
<dt><b>IORING_REGISTER_IOWQ_AFF</b></dt> 
<dd>By default, async workers created by io_uring will inherit the CPU mask of its parent. This is usually all the CPUs in the system, unless the parent is being run with a limited set. If this isn't the desired outcome, the application may explicitly tell io_uring what CPUs the async workers may run on. <i>arg</i> must point to a <b>cpu_set_t</b> mask, and <i>nr_args</i> the byte size of that mask. <p>Available since 5.14.</p>  </dd> 
<dt><b>IORING_UNREGISTER_IOWQ_AFF</b></dt> 
<dd>Undoes a CPU mask previously set with <b>IORING_REGISTER_IOWQ_AFF</b>. Must not have <i>arg</i> or <i>nr_args</i> set. <p>Available since 5.14.</p>  </dd> 
<dt><b>IORING_REGISTER_IOWQ_MAX_WORKERS</b></dt> 
<dd>By default, io_uring limits the unbounded workers created to the maximum processor count set by <i>RLIMIT_NPROC</i> and the bounded workers is a function of the SQ ring size and the number of CPUs in the system. Sometimes this can be excessive (or too little, for bounded), and this command provides a way to change the count per ring (per NUMA node) instead. <p><i>arg</i> must be set to an <i>unsigned int</i> pointer to an array of two values, with the values in the array being set to the maximum count of workers per NUMA node. Index 0 holds the bounded worker count, and index 1 holds the unbounded worker count. On successful return, the passed in array will contain the previous maximum values for each type. If the count being passed in is 0, then this command returns the current maximum values and doesn't modify the current setting. <i>nr_args</i> must be set to 2, as the command takes two values.</p> <p>Available since 5.15.</p>  </dd> 
<dt><b>IORING_REGISTER_RING_FDS</b></dt> 
<dd>Whenever <b>io_uring_enter</b>(2) is called to submit request or wait for completions, the kernel must grab a reference to the file descriptor. If the application using io_uring is threaded, the file table is marked as shared, and the reference grab and put of the file descriptor count is more expensive than it is for a non-threaded application. <p>Similarly to how io_uring allows registration of files, this allow registration of the ring file descriptor itself. This reduces the overhead of the <b>io_uring_enter</b>(2) system call.</p> <p><i>arg</i> must be set to a pointer to an array of type <i>struct io_uring_rsrc_update</i> of <i>nr_args</i> number of entries. The <b>data</b> field of this struct must contain an io_uring file descriptor, and the <b>offset</b> field can be either <b>-1</b> or an explicit offset desired for the registered file descriptor value. If <b>-1</b> is used, then upon successful return of this system call, the field will contain the value of the registered file descriptor to be used for future <b>io_uring_enter</b>(2) system calls.</p> <p>On successful completion of this request, the returned descriptors may be used instead of the real file descriptor for <b>io_uring_enter</b>(2), provided that <b>IORING_ENTER_REGISTERED_RING</b> is set in the <i>flags</i> for the system call. This flag tells the kernel that a registered descriptor is used rather than a real file descriptor.</p> <p>Each thread or process using a ring must register the file descriptor directly by issuing this request.</p> <p>The maximum number of supported registered ring descriptors is currently limited to <b>16.</b></p> <p>Available since 5.18.</p>  </dd> 
<dt><b>IORING_UNREGISTER_RING_FDS</b></dt> 
<dd>Unregister descriptors previously registered with <b>IORING_REGISTER_RING_FDS</b>. <p><i>arg</i> must be set to a pointer to an array of type <i>struct io_uring_rsrc_update</i> of <i>nr_args</i> number of entries. Only the <b>offset</b> field should be set in the structure, containing the registered file descriptor offset previously returned from <b>IORING_REGISTER_RING_FDS</b> that the application wishes to unregister.</p> <p>Note that this isn't done automatically on ring exit, if the thread or task that previously registered a ring file descriptor isn't exiting. It is recommended to manually unregister any previously registered ring descriptors if the ring is closed and the task persists. This will free up a registration slot, making it available for future use.</p> <p>Available since 5.18.</p>  </dd> 
<dt><b>IORING_REGISTER_PBUF_RING</b></dt> 
<dd>Registers a shared buffer ring to be used with provided buffers. This is a newer alternative to using <b>IORING_OP_PROVIDE_BUFFERS</b> which is more efficient, to be used with request types that support the <b>IOSQE_BUFFER_SELECT</b> flag. <p>The <i>arg</i> argument must be filled in with the appropriate information. It looks as follows:</p> </dd>
</dl>

<pre>struct io_uring_buf_reg {
    __u64 ring_addr;
    __u32 ring_entries;
    __u16 bgid;
    __u16 flags;
    __u32 min_left;
    __u32 resv[5];
};
</pre><p> <br/> The <i>ring_addr</i> field must contain the address to the memory allocated to fit this ring. The memory must be page aligned and hence allocated appropriately using eg <b><a href="/docs/linux/man/3-posix_memalign/">posix_memalign</a></b>(3) or similar. The size of the ring is the product of <i>ring_entries</i> and the size of <i>struct io_uring_buf</i>. <i>ring_entries</i> is the desired size of the ring, and must be a power-of-2 in size. The maximum size allowed is 2^15 (32768). <i>bgid</i> is the buffer group ID associated with this ring. SQEs that select a buffer have a buffer group associated with them in their <i>buf_group</i> field, and the associated CQEs will have <b>IORING_CQE_F_BUFFER</b> set in their <i>flags</i> member, which will also contain the specific ID of the buffer selected. <i>min_left</i> is the minimum value that should be left in an incrementally consumed buffer ring for the buffer to be considered valid. If not set, defaults to a single byte. Only valid with <b>IOU_PBUF_RING_INC</b> set in <i>flags .</i> The rest of the fields are reserved and must be cleared to zero.</p>
<p><i>nr_args</i> must be set to 1.</p>
<p>Also see <b>io_uring_register_buf_ring</b>(3) for more details. Available since 5.19.</p>

<dl> 
<dt><b>IORING_UNREGISTER_PBUF_RING</b></dt> 
<dd>Unregister a previously registered provided buffer ring. <i>arg</i> must be set to the address of a struct io_uring_buf_reg, with just the <i>bgid</i> field set to the buffer group ID of the previously registered provided buffer group. <i>nr_args</i> must be set to 1. Also see <b>IORING_REGISTER_PBUF_RING</b>. <p>Available since 5.19.</p>  </dd> 
<dt><b>IORING_REGISTER_SYNC_CANCEL</b></dt> 
<dd>Performs a synchronous cancelation request, which works in a similar fashion to <b>IORING_OP_ASYNC_CANCEL</b> except it completes inline. This can be useful for scenarios where cancelations should happen synchronously, rather than needing to issue an SQE and wait for completion of that specific CQE. <p><i>arg</i> must be set to a pointer to a struct io_uring_sync_cancel_reg structure, with the details filled in for what request(s) to target for cancelation. See <b>io_uring_register_sync_cancel</b>(3) for details on that. The return values are the same, except they are passed back synchronously rather than through the CQE <i>res</i> field. <i>nr_args</i> must be set to 1.</p> <p>Available since 6.0.</p>  </dd> 
<dt><b>IORING_REGISTER_FILE_ALLOC_RANGE</b></dt> 
<dd>sets the allowable range for fixed file index allocations within the kernel. When requests that can instantiate a new fixed file are used with <b>IORING_FILE_INDEX_ALLOC</b>, the application is asking the kernel to allocate a new fixed file descriptor rather than pass in a specific value for one. By default, the kernel will pick any available fixed file descriptor within the range available. This effectively allows the application to set aside a range just for dynamic allocations, with the remainder being used for specific values. <p><i>nr_args</i> must be set to 1 and <i>arg</i> must be set to a pointer to a struct io_uring_file_index_range:</p> </dd>
</dl>

<pre>struct io_uring_file_index_range {
    __u32 off;
    __u32 len;
    __u64 resv;
};
</pre><p> <br/> with <i>off</i> being set to the starting value for the range, and <i>len</i> being set to the number of descriptors. The reserved <i>resv</i> field must be cleared to zero.</p>
<p>The application must have registered a file table first.</p>
<p>Available since 6.0.</p>

<dl> 
<dt><b>IORING_REGISTER_PBUF_STATUS</b></dt> 
<dd>Can be used to retrieve the current head of a ringbuffer provided earlier via <b>IORING_REGISTER_PBUF_RING</b>. <i>arg</i> must point to a</dd>
</dl>

<pre>struct io_uring_buf_status {
	__u32	buf_group;	/* input */
	__u32	head;		/* output */
	__u32	resv[8];
};
</pre><p> <br/> of which <i>arg-&gt;buf_group</i> should contain the buffer group ID for the buffer ring in question, <i>nr_args</i> should be set to 1 and <i>arg-&gt;resv</i> should be zeroed out. The current head of the ringbuffer will be returned in <i>arg-&gt;head</i>.</p>
<p>Available since 6.8.</p>

<dl> 
<dt><b>IORING_REGISTER_NAPI</b></dt> 
<dd>Registers a napi instance with the io_uring instance of <i>fd</i>. <i>arg</i> should point to a</dd>
</dl>

<pre>struct io_uring_napi {
	__u32	busy_poll_to;
	__u8	prefer_busy_poll;
	__u8	pad[3];
	__u64	resv;
};
</pre><p> <br/> in which <i>arg-&gt;busy_poll_to</i> should contain the busy poll timeout in micro seconds and <i>arg-&gt;prefer_busy_poll</i> should specify whether busy polling should be used rather than IRQs. <i>nr_args</i> should be set to 1 and <i>arg-&gt;pad</i> and <i>arg-&gt;resv</i> should be zeroed out. On successful return the <i>io_uring_napi</i> struct pointed to by <i>arg</i> will contain the previously used settings.</p>
<p>Available since 6.9.</p>

<dl> 
<dt><b>IORING_UNREGISTER_NAPI</b></dt> 
<dd>Unregisters a napi instance previously registered via <b>IORING_REGISTER_NAPI</b> to the io_uring instance of <i>fd</i>. <i>arg</i> should point to a <i>struct</i> <i>io_uring_napi</i>. On successful return the <i>io_uring_napi</i> struct pointed to by <i>arg</i> will contain the previously used settings. <p>Available since 6.9.</p>  </dd> 
<dt><b>IORING_REGISTER_CLOCK</b></dt> 
<dd>Specifies which clock id io_uring will use for timers while waiting for completion events with <b>IORING_ENTER_GETEVENTS</b>. It's only effective if the timeout argument in <i>struct io_uring_getevents_arg</i> is passed, ignored otherwise. When used in conjunction with <b>IORING_ENTER_ABS_TIMER</b>, interprets the timeout argument as absolute time of the specified clock. <p>The default clock is <b>CLOCK_MONOTONIC</b>.</p> <p>Available since 6.12 and supports <b>CLOCK_MONOTONIC</b> and <b>CLOCK_BOOTTIME</b>.</p>  </dd> 
<dt><b>IORING_REGISTER_CLONE_BUFFERS</b></dt> 
<dd>Supports cloning buffers from a source ring to a destination ring, duplicating previously registered buffers from source to destination. <i>arg</i> must be set to a pointer to a <i>struct io_uring_clone_buffers</i> and <i>nr_args</i> must be set to <b>1 .</b> <i>struct io_uring_buf_reg</i> looks as follows:</dd>
</dl>

<pre>struct io_uring_clone_buffers {
    __u32 src_fd;
    __u32 flags;
    __u32 src_off;
    __u32 dst_off;
    __u32 nr;
    __u32 pad[3];
};
</pre><p>where <i>src_fd</i> indicates the fd of the source ring, <i>flags</i> are modifier flags for the operation, <i>src_off</i> indicates the offset from where to start the cloning from the source ring, <i>dst_off</i> indicates the offset from where to start the cloning into the destination ring, and <i>nr</i> indicates the number of buffers to clone at the given offsets. <i>pad</i> must be zero filled. Kernel 6.12 added support for full range cloning, where <i>src_off</i>, <i>dst_off</i>, and <i>nr</i> must all be set to 0, indicating cloning of the entire table in source to destination. Kernel 6.13 added support for specifying the offsets and how many buffers to clone. Additionally, it added support for cloning into a previously registered table in the destination as well, 6.12 would fail that operation with <b>-EBUSY</b> if attempted. To replace existing nodes, or clone into an existing table, <b>IORING_REGISTER_DST_REPLACE</b> must be set in the <i>flags</i> member.</p>

<dl> 
<dt><b>IORING_REGISTER_SEND_MSG_RING</b></dt> 
<dd>Supports sending of the equivalent of a <b>IORING_OP_MSG_RING</b> request, but without having a source ring available. Takes a pointer to a <i>struct</i>io_uring_sqe which must be prepared with <b>io_uring_prep_msg_ring</b>(3) before being submitted. Only supports <b>IORING_MSG_DATA</b> type of requests. Available since kernel 6.13.  </dd> 
<dt><b>IORING_REGISTER_RESIZE_RINGS</b></dt> 
<dd>Supports resizing the SQ and CQ rings. Takes a pointer to a <i>struct</i>io_uring_params as the argument, where <i>sq_entries</i> and <i>cq_entries</i> may be set to the desired values. Only supports a limited set of flags set in the <i>struct</i>io_uring_params argument, notably <b>IORING_SETUP_CQSIZE</b> and <b>IORING_SETUP_CLAMP</b> to modify the CQ ring sizing. See <b>io_uring_resize_rings</b>(3) for details. Note that while liburing takes care of the ring unmap and mapping for a resize operation, manual users of this register syscall must perform those operations, similarly to when a new ring is created. The <i>struct</i>io_uring_params structure will get the necessary offsets copied back upon successful completion of this system call, which can be used to memory map the ring just like how a new ring would've been mapped. Available since kernel 6.13.  </dd> 
<dt><b>IORING_REGISTER_MEM_REGION</b></dt> 
<dd>Supports registering multiple purposes memory regions, avoiding unnecessary copying in of <i>struct</i>io_uring_getevents_arg for wait operations that specify a timeout or minimum timeout. Takes a pointer to a <i>struct</i>io_uring_mem_region_reg structure, which looks as follows:</dd>
</dl>

<pre>struct io_uring_mem_region_reg {
    __u64 region_uptr;
    __u64 flags;
    __u64 __resv[2];
};
</pre><p>where <i>region_uptr</i> must be set to the region being registered as memory regions, <i>flags</i> specifies modifier flags (must currently be <b>IORING_MEM_REGION_REG_WAIT_ARG ). The pad fields must all be cleared to</b> <b>0 .</b> Each memory regions looks as follows:</p>

<pre>struct io_uring_region_desc {
    __u64 user_addr;
    __u64 size;
    __u32 flags;
    __u32 id;
    __u64 mmap_offset;
    __u64 __resv[4];
};
</pre><p>where <i>user_addr</i> points to userspace memory mappings, <i>size</i> is the size of userspace memory. Current supported userspace memory regions looks as follows:</p>

<pre>struct io_uring_reg_wait {
    struct __kernel_timespec ts;
    __u32                    min_wait_usec;
    __u32                    flags;
    __u64                    sigmask;
    __u32                    sigmask_sz;
    __u32                    pad[3];
    __u64                    pad2[2];
};
</pre><p>where <i>ts</i> holds the timeout information for this region <i>flags</i> holds information about the timeout region, <i>sigmask</i> is a pointer to a signal mask, if used, and <i>sigmask_sz</i> is the size of that signal mask. The pad fields must all be cleared to <b>0 .</b> Currently the only valid flag is <b>IORING_REG_WAIT_TS ,</b> which, if set, says that the values in <i>ts</i> are valid and should be used for a timeout operation. The <i>user_addr</i> field of <i>struct</i>io_uring_region_desc must be set to an address of <i>struct</i>io_uring_reg_wait members, an up to a page size can be mapped. At the size of 64 bytes per region, that allows at least 64 individual regions on a 4k page size system. The offsets of these regions are used for an <b>io_uring_enter</b>(2) system call, with the first one being 0, second one 1, and so forth. After registration of the wait regions, <b>io_uring_enter</b>(2) may be used with the enter flag of <b>IORING_ENTER_EXT_ARG_REG and an</b> <i>argp</i> set to the wait region offset, rather than a pointer to a <i>struct</i>io_uring_getevent_arg structure. If used with <b>IORING_ENTER_GETEVENTS ,</b> then the wait operation will use the information in the registered wait region rather than needing a io_uring_getevent_arg structure copied for each operation. For high frequency waits, this can save considerable CPU cycles. Note: once a region has been registered, it cannot get unregistered. It lives for the life of the ring. Individual wait region offset may be modified before any <b>io_uring_enter</b>(2) system call. Available since kernel 6.13.</p>

<dl> 
<dt><b>IORING_REGISTER_ZCRX_IFQ</b></dt> 
<dd>Registers a zero-copy receive interface queue for network receive operations. Zero-copy receive allows the kernel to place incoming network data directly into application-provided memory without copying, reducing CPU overhead for high-bandwidth network workloads. <i>arg</i> must point to a <i>struct io_uring_zcrx_ifq_reg</i> structure, and <i>nr_args</i> must be set to 1.</dd>
</dl>

<pre>struct io_uring_zcrx_ifq_reg {
    __u32 if_idx;
    __u32 if_rxq;
    __u32 rq_entries;
    __u32 flags;
    __u64 area_ptr;
    __u64 region_ptr;
    struct io_uring_zcrx_offsets offsets;
    __u32 zcrx_id;
    __u32 __resv2;
    __u64 __resv[3];
};
</pre><p> <br/> where <i>if_idx</i> is the network interface index, <i>if_rxq</i> is the receive queue index, <i>rq_entries</i> is the number of entries in the refill queue (will be rounded up to a power of two), <i>flags</i> contains modifier flags, <i>area_ptr</i> points to a <i>struct io_uring_zcrx_area_reg</i> describing the memory area to use, <i>region_ptr</i> points to a <i>struct io_uring_region_desc</i> describing the memory region, and upon successful return <i>zcrx_id</i> will contain the ID of the registered zero-copy receive context. The <i>offsets</i> field is filled in by the kernel and contains the ring offsets for the refill queue.</p>
<p>The io_uring ring must have been created with <b>IORING_SETUP_DEFER_TASKRUN</b> and either <b>IORING_SETUP_CQE32</b> or <b>IORING_SETUP_CQE_MIXED</b> flags set. The caller must have the <b>CAP_NET_ADMIN</b> capability.</p>
<p>Available since kernel 6.15.</p>

<dl> 
<dt><b>IORING_REGISTER_QUERY</b></dt> 
<dd>Queries io_uring capabilities and feature support. This operation does not require an io_uring ring and can be called with <i>fd</i> set to -1. It provides information about supported opcodes, flags, and subsystem-specific capabilities. <i>arg</i> must point to a <i>struct io_uring_query_hdr</i> and <i>nr_args</i> must be 0.</dd>
</dl>

<pre>struct io_uring_query_hdr {
    __u64 next_entry;
    __u64 query_data;
    __u32 query_op;
    __u32 size;
    __s32 result;
    __u32 __resv[3];
};
</pre><p> <br/> Multiple queries can be chained together via <i>next_entry</i> which points to the next <i>struct io_uring_query_hdr</i> (or 0 for the last entry). <i>query_data</i> points to a data structure appropriate for the query type. <i>query_op</i> specifies the query type and can be one of:</p>
<dl> 
<dt>•</dt> 
<dd><b>IO_URING_QUERY_OPCODES</b> - Returns information about supported opcodes and flags in a <i>struct io_uring_query_opcode</i></dd> 
<dt>•</dt> 
<dd><b>IO_URING_QUERY_ZCRX</b> - Returns information about zero-copy receive support in a <i>struct io_uring_query_zcrx</i></dd> 
<dt>•</dt> 
<dd><b>IO_URING_QUERY_SCQ</b> - Returns information about the SQ/CQ ring layout in a <i>struct io_uring_query_scq</i></dd>
</dl>
<p> <br/> <i>size</i> should be set to the size of the data structure pointed to by <i>query_data</i>. Upon return, <i>result</i> will be 0 on success, or a negative error code.</p>
<p>Available since kernel 6.15.</p>

<dl> 
<dt><b>IORING_REGISTER_ZCRX_CTRL</b></dt> 
<dd>Performs control operations on a previously registered zero-copy receive context. <i>arg</i> must point to a <i>struct zcrx_ctrl</i> and <i>nr_args</i> must be 0.</dd>
</dl>

<pre>struct zcrx_ctrl {
    __u32 zcrx_id;
    __u32 op;
    __u64 __resv[2];
    union {
        struct zcrx_ctrl_export     zc_export;
        struct zcrx_ctrl_flush_rq   zc_flush;
    };
};
</pre><p> <br/> where <i>zcrx_id</i> is the ID of the zero-copy receive context returned from <b>IORING_REGISTER_ZCRX_IFQ</b>, and <i>op</i> specifies the control operation:</p>
<dl> 
<dt>•</dt> 
<dd><b>ZCRX_CTRL_FLUSH_RQ</b> - Flushes pending buffers from the refill queue</dd> 
<dt>•</dt> 
<dd><b>ZCRX_CTRL_EXPORT</b> - Exports the zero-copy receive context for use by other rings <p>Available since kernel 6.15.</p>  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>io_uring_register</b>(2) returns either 0 or a positive value, depending on the <i>opcode</i> used. On error, a negative error value is returned. The caller should not rely on the <i>errno</i> variable.</p>
 <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The <i>opcode</i> field is not allowed due to registered restrictions.</dd> 
<dt><b>EBADF</b></dt> 
<dd>One or more fds in the <i>fd</i> array are invalid.</dd> 
<dt><b>EBADFD</b></dt> 
<dd><b>IORING_REGISTER_ENABLE_RINGS</b> or <b>IORING_REGISTER_RESTRICTIONS</b> was specified, but the io_uring ring is not disabled.</dd> 
<dt><b>EBUSY</b></dt> 
<dd><b>IORING_REGISTER_BUFFERS</b> or <b>IORING_REGISTER_FILES</b> or <b>IORING_REGISTER_RESTRICTIONS</b> was specified, but there were already buffers, files, or restrictions registered.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>The thread performing the registration is invalid.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>buffer is outside of the process' accessible address space, or <i>iov_len</i> is greater than 1GiB.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>IORING_REGISTER_BUFFERS</b> or <b>IORING_REGISTER_FILES</b> was specified, but <i>nr_args</i> is 0.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>IORING_REGISTER_BUFFERS</b> was specified, but <i>nr_args</i> exceeds <b>UIO_MAXIOV</b></dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>IORING_UNREGISTER_BUFFERS</b> or <b>IORING_UNREGISTER_FILES</b> was specified, and <i>nr_args</i> is non-zero or <i>arg</i> is non-NULL.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>IORING_REGISTER_RESTRICTIONS</b> was specified, but <i>nr_args</i> exceeds the maximum allowed number of restrictions or restriction <i>opcode</i> is invalid.</dd> 
<dt><b>EMFILE</b></dt> 
<dd><b>IORING_REGISTER_FILES</b> was specified and <i>nr_args</i> exceeds the maximum allowed number of files in a fixed file set.</dd> 
<dt><b>EMFILE</b></dt> 
<dd><b>IORING_REGISTER_FILES</b> was specified and adding <i>nr_args</i> file references would exceed the maximum allowed number of files the user is allowed to have according to the <b>RLIMIT_NOFILE</b> resource limit and the caller does not have <b>CAP_SYS_RESOURCE</b> capability. Note that this is a per user limit, not per process.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel resources are available, or the caller had a non-zero <b>RLIMIT_MEMLOCK</b> soft resource limit, but tried to lock more memory than the limit permitted. This limit is not enforced if the process is privileged (<b>CAP_IPC_LOCK</b>).</dd> 
<dt><b>ENXIO</b></dt> 
<dd><b>IORING_UNREGISTER_BUFFERS</b> or <b>IORING_UNREGISTER_FILES</b> was specified, but there were no buffers or files registered.</dd> 
<dt><b>ENXIO</b></dt> 
<dd>Attempt to register files or buffers on an io_uring instance that is already undergoing file or buffer registration, or is being torn down.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>User buffers point to file-backed memory.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>User buffers point to file-backed memory (newer kernels).</dd> 
<dt><b>ENOENT</b></dt> 
<dd><b>IORING_REGISTER_PBUF_STATUS</b> was specified, but <i>buf_group</i> did not refer to a currently valid buffer group.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>IORING_REGISTER_PBUF_STATUS</b> was specified, but the valid buffer group specified by <i>buf_group</i> did not refer to a buffer group registered via <b>IORING_REGISTER_PBUF_RING</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>IORING_REGISTER_NAPI</b> was specified, but the ring associated with <i>fd</i> has not been created with <b>IORING_SETUP_IOPOLL</b>.</dd>
</dl>
