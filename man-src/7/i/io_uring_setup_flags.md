---
title: "io_uring_setup_flags(7)"
name: "io_uring_setup_flags"
section: "7"
letter: "i"
url: "/docs/linux/man/7-io_uring_setup_flags/"
description: "io_uring_setup_flags – io_uring ring setup flags overview"
---

<p>io_uring_setup_flags – io_uring ring setup flags overview</p> <h2>DESCRIPTION</h2>
<p>When creating an io_uring instance with <b>io_uring_queue_init_params</b>(3) or <b>io_uring_setup</b>(2), various flags control the ring's behavior. These flags are set in the <i>flags</i> field of <i>struct io_uring_params</i>.</p>
<p>Choosing the right flags can significantly impact performance. This page provides an overview of available flags, their purposes, and common combinations.</p> <h3>Polling flags</h3>
<p>These flags control how I/O completion and submission polling works.</p>
<p><b>IORING_SETUP_IOPOLL</b></p>
<p>Enable I/O polling mode for file descriptors that support it. Instead of relying on interrupts, the kernel polls for completions. This reduces latency for high-performance storage devices (NVMe, etc.) but requires:</p><ul> <li>Files opened with <b>O_DIRECT</b> (if using the <b>IORING_OP_{READ,WRITE}(V)(_FIXED)</b> opcodes)</li> <li>Hardware and drivers that support polling</li> <li>The application to call <b>io_uring_enter</b>(2) to reap completions (busy-polling)</li> <li>Storage device configuration for polling support</li>
</ul>
<p>Only the following opcodes are allowed on IOPOLL rings:</p>
<ul> <li><b>IORING_OP_NOP(128)</b></li> <li><b>IORING_OP_{READ,WRITE}(V)(_FIXED)</b> (if the file supports busy-polling)</li> <li><b>IORING_OP_FILES_UPDATE</b></li> <li><b>IORING_OP_{PROVIDE,REMOVE}_BUFFERS</b></li> <li><b>IORING_OP_MSG_RING</b></li> <li><b>IORING_OP_URING_CMD(128)</b></li>
</ul>
<p>Since kernel 7.1, an <b>IORING_OP_URING_CMD(128)</b> request will use busy-polling if the file supports it (i.e., NVMe passthrough I/O commands). Previously, <b>IORING_OP_URING_CMD(128)</b> was only allowed on files that supported busy-polling.</p>
<p>Using IOPOLL generally requires storage device setup. For NVMe devices, the kernel parameter <b>nvme.poll_queues=X</b> must be set, where X is the number of completion queues on the NVMe device to set aside for polling operations.</p> <p><b>IORING_SETUP_SQPOLL</b></p>
<p>Create a kernel thread that polls the submission queue. Eliminates the need for system calls to submit I/O. See <b>io_uring_sqpoll</b>(7) for details.</p>
<p><b>IORING_SETUP_SQ_AFF</b></p>
<p>Pin the SQPOLL thread to a specific CPU. Requires <b>IORING_SETUP_SQPOLL</b>. The CPU is specified in <i>sq_thread_cpu</i> of <i>struct io_uring_params</i>.</p>
<p><b>IORING_SETUP_HYBRID_IOPOLL</b></p>
<p>Enable hybrid polling mode. Instead of pure busy-polling, the kernel uses an adaptive approach that may sleep briefly, reducing CPU usage while still providing low latency. This is a middle ground between interrupt-driven and pure polling modes.</p> <h3>Task run flags</h3>
<p>These flags control when and how completion processing runs.</p>
<p><b>IORING_SETUP_COOP_TASKRUN</b></p>
<p>Disable interrupting the application for completion processing. Normally, the kernel signals the application when completions are ready, which can interrupt system calls. With this flag, completions are only processed when the application returns to userspace from any system call, not just io_uring-related ones. This means completions may be processed after <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), or any other syscall returns.</p><p>This improves performance by eliminating asynchronous interrupts but requires the application to regularly enter the kernel to process completions. Recommended for most applications that have an event loop.</p> <p><b>IORING_SETUP_TASKRUN_FLAG</b></p>
<p>When completions are pending, set <b>IORING_SQ_TASKRUN</b> in the SQ ring flags. This allows applications to check if there is completion work to process without making a system call. Typically used with <b>IORING_SETUP_COOP_TASKRUN</b>.</p>
<p><b>IORING_SETUP_DEFER_TASKRUN</b></p>
<p>Defer completion task work to when the application explicitly enters the kernel via <b>io_uring_enter</b>(2). Unlike <b>IORING_SETUP_COOP_TASKRUN</b>, completions are only processed during io_uring-related syscalls, not on return from arbitrary syscalls. This provides the tightest and most predictable control over when completion processing occurs, as well as optimal cache behavior since work runs in the application's context.</p><p>This flag should be considered the default mode for applications setting up a ring. It requires <b>IORING_SETUP_SINGLE_ISSUER</b> and a ring created per-thread. The application must regularly call <b>io_uring_enter</b>(2) (via <b>io_uring_submit</b>(3), <b>io_uring_wait_cqe</b>(3), or similar) to process deferred work; failing to do so will stall completions.</p>
<p>Some features require this flag:</p>
<ul> <li>Ring resizing (<b>io_uring_register_resize_rings</b>(3))</li> <li>Zero-copy receive (<b>IORING_OP_RECV_ZC</b>)</li>
</ul> <p><b>IORING_SETUP_SINGLE_ISSUER</b></p>
<p>Hint that only one task will submit requests to this ring. Enables internal optimizations including reduced locking overhead. The first task to submit a request becomes the designated submitter; others attempting to submit will get <b>-EEXIST</b>.</p><p>Each thread or task having its own ring is the idiomatic use case for io_uring. Sharing a ring between multiple threads or tasks is discouraged as it requires additional synchronization and prevents many optimizations. Applications should create a ring per thread rather than sharing rings.</p> <h3>Ring sizing flags</h3>
<p>These flags control the size and layout of the submission and completion queues.</p>
<p><b>IORING_SETUP_CQSIZE</b></p>
<p>Override the default completion queue size. By default, the CQ has twice as many entries as the SQ. Set <i>cq_entries</i> in <i>struct io_uring_params</i> to specify a custom CQ size. Must be a power of 2.</p><p>Larger CQ sizes are useful when the application may submit many requests before processing completions, avoiding CQ overflow.</p> <p><b>IORING_SETUP_CLAMP</b></p>
<p>Clamp the SQ and CQ sizes to the maximum allowed values instead of returning <b>-EINVAL</b> if the requested sizes are too large. Useful when the application wants the largest possible rings without querying limits.</p>
<p><b>IORING_SETUP_SQE128</b></p>
<p>Use 128-byte SQEs instead of the default 64 bytes. Required for some operations that need extra space, such as <b>IORING_OP_URING_CMD</b> passthrough commands.</p>
<p><b>IORING_SETUP_CQE32</b></p>
<p>Use 32-byte CQEs instead of the default 16 bytes. Required for operations that return extra data, such as some passthrough commands or when using <b>IORING_OP_MSG_RING</b>.</p>
<p><b>IORING_SETUP_NO_SQARRAY</b></p>
<p>Do not create the SQ array. The SQ array is a level of indirection that allows SQEs to be submitted in a different order than they appear in the ring. Most applications submit SQEs in order and do not need this. This flag saves memory and is required for some modes like <b>IORING_SETUP_REGISTERED_FD_ONLY</b>.</p>
<p><b>IORING_SETUP_SQ_REWIND</b></p>
<p>Use non-circular submission queue mode. The kernel ignores the SQ head and tail pointers and instead fetches SQEs starting from index 0 on each submit. The application places all SQEs at the beginning of the ring before calling <b>io_uring_enter</b>(2), and the <i>sq_entries</i> parameter determines how many SQEs are submitted.</p><p>Requires <b>IORING_SETUP_NO_SQARRAY</b>. Not compatible with <b>IORING_SETUP_SQPOLL</b>.</p>
<p>This mode keeps SQEs hot in cache by always accessing the same memory locations at the start of the ring, improving performance for workloads that submit small batches frequently.</p> <p><b>IORING_SETUP_CQE_MIXED</b></p>
<p>Allow the ring to return a mix of 16-byte and 32-byte CQEs, controlled per-request. When a request needs a 32-byte CQE, it sets <b>IOSQE_BIG_CQE</b> in its flags. Otherwise, a 16-byte CQE is used. Requires <b>IORING_SETUP_CQE32</b>.</p><p>This is useful when certain operations require 32-byte CQEs (such as some passthrough commands) but most operations do not. Using mixed mode instead of <b>IORING_SETUP_CQE32</b> alone provides efficiency benefits in terms of memory bandwidth and usage, since the smaller 16-byte CQEs are used for operations that do not need the extra space.</p> <p><b>IORING_SETUP_SQE_MIXED</b></p>
<p>Allow the ring to accept a mix of 64-byte and 128-byte SQEs. When a request needs a 128-byte SQE, it sets <b>IOSQE_BIG_SQE</b> in its flags. Requires <b>IORING_SETUP_SQE128</b>.</p><p>This is useful when certain operations require 128-byte SQEs (such as <b>IORING_OP_URING_CMD</b>) but most operations do not. Using mixed mode instead of <b>IORING_SETUP_SQE128</b> alone provides efficiency benefits in terms of memory bandwidth and usage, since the smaller 64-byte SQEs are used for operations that do not need the extra space.</p> <h3>Memory and setup flags</h3>
<p>These flags control memory allocation and ring initialization.</p>
<p><b>IORING_SETUP_NO_MMAP</b></p>
<p>The application provides its own memory for the rings instead of the kernel allocating and the application mmap'ing it. The application fills in <i>sq_off.user_addr</i>, <i>cq_off.user_addr</i>, and <i>sq_sqes.user_addr</i> in <i>struct io_uring_params</i> with addresses of application-allocated memory.</p><p>This is useful for placing rings in specific memory (huge pages, shared memory, etc.) or for creating rings without mmap.</p> <p><b>IORING_SETUP_REGISTERED_FD_ONLY</b></p>
<p>The ring file descriptor is not installed in the process's file descriptor table. Instead, a &quot;registered ring&quot; index is returned in <i>ring_fd</i> that can be used with <b>io_uring_enter</b>(2) when <b>IORING_ENTER_REGISTERED_RING</b> is set. This reduces per-operation overhead.</p><p>Requires <b>IORING_SETUP_NO_SQARRAY</b>. The application must use <b>io_uring_register_ring_fd</b>(3) to use the ring or access it via the registered index.</p> <p><b>IORING_SETUP_R_DISABLED</b></p>
<p>Create the ring in a disabled state. The ring will not accept submissions until it is enabled via <b>io_uring_enable_rings</b>(3). This is useful when setting up restrictions or registered resources before allowing I/O. See <b>io_uring_register_restrictions</b>(3).</p> <h3>Submission flags</h3>
<p>These flags control submission behavior.</p>
<p><b>IORING_SETUP_SUBMIT_ALL</b></p>
<p>Continue processing submissions even if one fails. Normally, if an SQE fails during submission (not execution), subsequent SQEs in the same submit call are not processed. With this flag, all SQEs are processed regardless of earlier failures.</p><p>The failed SQE still generates a CQE with the error; this flag only affects whether subsequent SQEs are submitted. This is probably the behavior most applications expect, since CQEs are generated for failed submissions anyway and the application must handle them regardless.</p> <h3>Workqueue flags</h3>
<p>These flags control the async worker threads.</p>
<p><b>IORING_SETUP_ATTACH_WQ</b></p>
<p>Share the async worker thread pool with another ring. Set <i>wq_fd</i> in <i>struct io_uring_params</i> to the file descriptor of the ring to share with. This reduces resource usage when an application uses multiple rings.</p><p>When combined with <b>IORING_SETUP_SQPOLL</b>, the SQPOLL thread is also shared.</p> <h3>Common flag combinations</h3>
<p><b>High-performance single-threaded application:</b></p> 
<pre>.flags = IORING_SETUP_SINGLE_ISSUER |
         IORING_SETUP_DEFER_TASKRUN |
         IORING_SETUP_COOP_TASKRUN
</pre><p>This combination provides the best latency and throughput for applications where each thread has its own ring and processes completions in a dedicated event loop.</p> <p><b>Low-latency storage with polling:</b></p> 
<pre>.flags = IORING_SETUP_IOPOLL |
         IORING_SETUP_SINGLE_ISSUER |
         IORING_SETUP_DEFER_TASKRUN
</pre><p>For NVMe or other devices that support polling, this eliminates interrupt overhead. Combined with DEFER_TASKRUN for optimal completion handling.</p> <p><b>System call-free submission:</b></p> 
<pre>.flags = IORING_SETUP_SQPOLL |
         IORING_SETUP_SQ_AFF
.sq_thread_cpu = preferred_cpu
.sq_thread_idle = 1000
</pre><p>For workloads that benefit from eliminating submission syscall overhead. See <b>io_uring_sqpoll</b>(7).</p> <p><b>Multiple rings sharing resources:</b></p> 
<pre>/* First ring */
p1.flags = IORING_SETUP_SQPOLL;
/* Subsequent rings */
p2.flags = IORING_SETUP_SQPOLL | IORING_SETUP_ATTACH_WQ;
p2.wq_fd = ring1_fd;
</pre><p>Reduces kernel thread and workqueue overhead when using multiple rings.</p> <h2>NOTES</h2>
<ul> <li>Not all flag combinations are valid. The kernel returns <b>-EINVAL</b> for incompatible combinations.</li> <li>Some flags require specific kernel versions. Check <b>io_uring_setup</b>(2) for version requirements.</li> <li>The <b>io_uring_queue_init_params</b>(3) function handles the complexity of ring setup. Using the raw <b>io_uring_setup</b>(2) syscall requires careful mmap setup.</li> <li>For most applications with a proper event loop, <b>IORING_SETUP_DEFER_TASKRUN</b> combined with <b>IORING_SETUP_SINGLE_ISSUER</b> is the recommended default. This provides the best control over when completion work runs and optimal cache locality.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>io_uring</b>(7), <b>io_uring_sqpoll</b>(7), <b>io_uring_setup</b>(2), <b>io_uring_queue_init_params</b>(3), <b>io_uring_register_restrictions</b>(3), <b>io_uring_enable_rings</b>(3)</p>
