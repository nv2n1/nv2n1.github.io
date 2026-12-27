---
title: "io_uring_queue_init_params(3)"
name: "io_uring_queue_init_params"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_queue_init_params/"
description: "io_uring_queue_init – setup io_uring submission and completion queues"
---

<p>io_uring_queue_init – setup io_uring submission and completion queues</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_queue_init(unsigned entries,
                        struct io_uring *ring,
                        unsigned flags);
int io_uring_queue_init_params(unsigned entries,
                               struct io_uring *ring,
                               struct io_uring_params *params);
int io_uring_queue_init_mem(unsigned entries,
                            struct io_uring *ring,
                            struct io_uring_params *params,
                            void *buf, size_t buf_size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_queue_init</b>(3) function executes the <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2) system call to initialize the submission and completion queues in the kernel with at least <i>entries</i> entries in the submission queue and then maps the resulting file descriptor to memory shared between the application and the kernel.</p>
<p>By default, the CQ ring will have twice the number of entries as specified by <i>entries</i> for the SQ ring. This is adequate for regular file or storage workloads, but may be too small for networked workloads. The SQ ring entries do not impose a limit on the number of in-flight requests that the ring can support, it merely limits the number that can be submitted to the kernel in one go (batch). If the CQ ring overflows, e.g. more entries are generated than fits in the ring before the application can reap them, then if the kernel supports <b>IORING_FEAT_NODROP</b> the ring enters a CQ ring overflow state. Otherwise it drops the CQEs and increments <i>cq.koverflow</i> in <i>struct io_uring</i> with the number of CQEs dropped. The overflow state is indicated by <b>IORING_SQ_CQ_OVERFLOW</b> being set in the SQ ring flags. Unless the kernel runs out of available memory, entries are not dropped, but it is a much slower completion path and will slow down request processing. For that reason it should be avoided and the CQ ring sized appropriately for the workload. Setting <i>cq_entries</i> in <i>struct io_uring_params</i> will tell the kernel to allocate this many entries for the CQ ring, independent of the SQ ring size in given in <i>entries</i>. If the value isn't a power of 2, it will be rounded up to the nearest power of 2.</p>
<p>On success, <b>io_uring_queue_init</b>(3) returns 0 and <i>ring</i> will point to the shared memory containing the io_uring queues. On failure <b>-errno</b> is returned.</p>
<p><i>flags</i> will be passed through to the io_uring_setup syscall (see <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2)).</p>
<p>The <b>io_uring_queue_init_params</b>(3) and <b>io_uring_queue_init_mem</b>(3) variants will pass the parameters indicated by <i>params</i> straight through to the <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2) system call.</p>
<p>The <b>io_uring_queue_init_mem</b>(3) variant uses the provided <i>buf</i> with associated size <i>buf_size</i> as the memory for the ring, using the <b>IORING_SETUP_NO_MMAP</b> flag to <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2). The buffer passed to <b>io_uring_queue_init_mem</b>(3) must be page size aligned on the host, and must already be zeroed. Typically, the caller should allocate a huge page and pass that in to <b>io_uring_queue_init_mem</b>(3). Pages allocated by mmap are already zeroed. <b>io_uring_queue_init_mem</b>(3) returns the number of bytes used from the provided buffer, so that the app can reuse the buffer with the returned offset to put more rings in the same huge page.</p>
<p>On success, the resources held by <i>ring</i> should be released via a corresponding call to <b>io_uring_queue_exit</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>io_uring_queue_init</b>(3) and <b>io_uring_queue_init_params</b>(3) return 0 on success and <b>-errno</b> on failure. A return value of <b>-ENOMEM</b> indicates there is not enough locked memory available to hold the specified number of entries. Reduce the number of entries, or call <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2) to increase the maximum number of bytes of memory that may be locked into RAM. Be aware that calling <b>io_uring_queue_init</b>(3) and <b>io_uring_queue_exit</b>(3) in a loop will temporarily lock a lot of memory, because <b>io_uring_queue_exit</b>(3) does some of its accounting asynchronously.</p>
<p><b>io_uring_queue_init_mem</b>(3) returns the number of bytes used from the provided buffer on success, and <b>-errno</b> on failure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2), <b>io_uring_register_ring_fd</b>(3), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b>io_uring_queue_exit</b>(3)</p>
