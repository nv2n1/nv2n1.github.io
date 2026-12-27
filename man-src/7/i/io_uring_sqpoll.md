---
title: "io_uring_sqpoll(7)"
name: "io_uring_sqpoll"
section: "7"
letter: "i"
url: "/docs/linux/man/7-io_uring_sqpoll/"
description: "io_uring_sqpoll – io_uring submission queue polling overview"
---

<p>io_uring_sqpoll – io_uring submission queue polling overview</p> <h2>DESCRIPTION</h2>
<p>Submission queue polling (SQPOLL) is a mode of operation where an io_uring created userspace thread that remains in the kernel monitors the submission queue and submits requests on behalf of the application. This eliminates the need for the application to make system calls to submit I/O, reducing latency and CPU overhead for high-throughput workloads.</p> <h3>Why use SQPOLL?</h3>
<p>In normal io_uring operation, applications must call <b>io_uring_enter</b>(2) (typically via <b>io_uring_submit</b>(3)) to notify the kernel of new submissions. While efficient, this still incurs system call overhead.</p>
<p>With SQPOLL enabled, the kernel thread continuously polls the submission queue for new entries. As soon as the application writes an SQE to the ring, the kernel thread picks it up and submits it. This provides:</p>
<ul> <li>Elimination of submission system call overhead</li> <li>Lower and more predictable latency</li> <li>Better CPU utilization for high-IOPS workloads</li>
</ul>
<p>SQPOLL is most beneficial for:</p>
<ul> <li>High-throughput storage workloads (NVMe, etc.)</li> <li>Latency-sensitive applications</li> <li>Workloads with continuous I/O streams</li> <li>Applications already running at high CPU utilization</li>
</ul> <h3>When SQPOLL may not help</h3>
<p>SQPOLL is not universally beneficial and each use case should be benchmarked to determine if it provides value. Situations where SQPOLL may not help or may hurt performance:</p>
<ul> <li><b>Low-IOPS workloads:</b> If the application submits I/O infrequently, the system call overhead being saved is negligible, and the polling thread wastes CPU cycles.</li> <li><b>CPU-constrained systems:</b> The polling thread consumes CPU. If the system is already CPU-bound, adding a polling thread may compete with the application for CPU resources, reducing overall performance.</li> <li><b>Bursty workloads:</b> If I/O comes in bursts with idle periods, the polling thread may frequently sleep and wake, adding latency when it needs to wake up. Regular submission may be more efficient.</li> <li><b>Single-threaded applications on single-CPU systems:</b> The polling thread and application will compete for the same CPU, potentially causing context switches that negate any benefits.</li> <li><b>Workloads dominated by completion handling:</b> SQPOLL only optimizes submissions. If the application spends most of its time processing completions, SQPOLL provides little benefit.</li>
</ul>
<p>Always benchmark with and without SQPOLL under realistic conditions. The performance difference can vary significantly based on hardware, kernel version, and workload characteristics.</p> <h3>Enabling SQPOLL</h3>
<p>SQPOLL is enabled by setting the <b>IORING_SETUP_SQPOLL</b> flag when creating the ring:</p>

<pre>struct io_uring ring;
struct io_uring_params params = {
    .flags = IORING_SETUP_SQPOLL,
    .sq_thread_idle = 2000,  /* 2 seconds */
};
ret = io_uring_queue_init_params(entries, &amp;ring, &amp;params);
</pre><p>The <i>sq_thread_idle</i> field specifies how long (in milliseconds) the kernel thread will poll before going to sleep if no submissions are pending. A value of 0 means the thread never sleeps (uses more CPU but provides lowest latency).</p> <h3>The polling thread lifecycle</h3>
<p>When the ring is created with SQPOLL, a kernel thread is spawned to service it. The thread's behavior is:</p>
<dl> 
<dt>1.</dt> 
<dd>Poll the submission queue for new entries</dd> 
<dt>2.</dt> 
<dd>Submit any new requests found</dd> 
<dt>3.</dt> 
<dd>If no new entries are found for <i>sq_thread_idle</i> milliseconds, go to sleep</dd> 
<dt>4.</dt> 
<dd>Wake up when signaled by the application</dd>
</dl>
<p>The application can check if the thread is sleeping by examining <i>sq-&gt;kflags</i> for the <b>IORING_SQ_NEED_WAKEUP</b> flag using <b>io_uring_sq_ready</b>(3). If set, the application must call <b>io_uring_enter</b>(2) with <b>IORING_ENTER_SQ_WAKEUP</b> to wake the thread:</p>

<pre>/* After adding SQEs */
io_uring_smp_store_release(ring-&gt;sq.ktail, tail);
if (IO_URING_READ_ONCE(*ring-&gt;sq.kflags) &amp; IORING_SQ_NEED_WAKEUP)
    io_uring_enter(ring-&gt;ring_fd, 0, 0, IORING_ENTER_SQ_WAKEUP, NULL);
</pre><p>The <b>io_uring_submit</b>(3) function handles this automatically.</p> <h3>CPU affinity</h3>
<p>By default, the kernel schedules the polling thread on any available CPU. For better cache locality and reduced latency, the thread can be pinned to a specific CPU:</p>

<pre>struct io_uring_params params = {
    .flags = IORING_SETUP_SQPOLL | IORING_SETUP_SQ_AFF,
    .sq_thread_cpu = 3,  /* pin to CPU 3 */
    .sq_thread_idle = 1000,
};
</pre><p>The <b>IORING_SETUP_SQ_AFF</b> flag enables CPU affinity, and <i>sq_thread_cpu</i> specifies which CPU to use.</p> <h3>Credential requirements</h3>
<p>Creating an SQPOLL ring traditionally required elevated privileges because the kernel thread runs on behalf of the application. The requirements have evolved:</p>
<ul> <li>Kernel 5.11 and earlier: requires <b>CAP_SYS_ADMIN</b> or <b>CAP_SYS_NICE</b></li> <li>Kernel 5.12 and later: unprivileged users can create SQPOLL rings, but the polling thread runs with reduced capabilities</li> <li>The <b>IORING_SETUP_NO_SQARRAY</b> flag (kernel 6.6+) can simplify setup for SQPOLL-only rings</li>
</ul> <h3>Sharing the polling thread</h3>
<p>Multiple rings can share a single polling thread using <b>IORING_SETUP_ATTACH_WQ</b>. This reduces resource usage when an application uses multiple rings:</p>

<pre>/* Create first ring with SQPOLL */
struct io_uring_params p1 = { .flags = IORING_SETUP_SQPOLL };
io_uring_queue_init_params(entries, &amp;ring1, &amp;p1);
/* Create second ring, attach to first ring's thread */
struct io_uring_params p2 = {
    .flags = IORING_SETUP_SQPOLL | IORING_SETUP_ATTACH_WQ,
    .wq_fd = ring1.ring_fd,
};
io_uring_queue_init_params(entries, &amp;ring2, &amp;p2);
</pre><h3>Completion handling</h3>
<p>SQPOLL only affects submissions. Completions are still handled normally — the application must either:</p>
<ul> <li>Poll the completion queue directly (busy-wait)</li> <li>Use <b>io_uring_enter</b>(2) with <b>IORING_ENTER_GETEVENTS</b> to wait for completions</li> <li>Use an eventfd for notification</li>
</ul>
<p>For full polling on both submission and completion, combine SQPOLL with completion queue polling using <b>io_uring_peek_cqe</b>(3) or similar functions.</p> <h3>Performance considerations</h3>
<ul> <li><b>CPU usage:</b> The polling thread consumes CPU while active. If I/O is sporadic, the thread may waste cycles polling an empty queue. Set <i>sq_thread_idle</i> appropriately for your workload.</li> <li><b>Idle timeout tradeoff:</b> A shorter idle timeout saves CPU but may increase latency when the thread needs to wake up. A longer timeout (or 0 for never sleeping) uses more CPU but provides consistent low latency.</li> <li><b>Batching:</b> Even with SQPOLL, batching submissions by adding multiple SQEs before updating the tail pointer can improve throughput.</li> <li><b>CPU affinity:</b> Pinning the polling thread to a CPU near the application's CPU can improve cache behavior and reduce cross-CPU communication.</li>
</ul> <h2>NOTES</h2>
<ul> <li>The polling thread is per-ring (unless shared via <b>IORING_SETUP_ATTACH_WQ</b>). Creating many SQPOLL rings without sharing can consume significant kernel resources.</li> <li>SQPOLL rings still require system calls for:</li>
</ul> <ul> <li>Waiting for completions (unless busy-polling the CQ)</li> <li>Waking the thread when it has gone idle</li> <li>Registration operations</li>
</ul> <ul> <li>The polling thread inherits resource limits and cgroup membership from the creating process.</li> <li>If the polling thread encounters an error it cannot recover from, <b>IORING_SQ_CQ_OVERFLOW</b> may be set in <i>sq-&gt;kflags</i>.</li> <li>SQPOLL works well in combination with registered files and buffers, which further reduce per-I/O overhead.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>io_uring</b>(7), <b>io_uring_setup</b>(2), <b>io_uring_enter</b>(2), <b>io_uring_queue_init_params</b>(3), <b>io_uring_register_files</b>(3), <b>io_uring_registered_buffers</b>(7)</p>
