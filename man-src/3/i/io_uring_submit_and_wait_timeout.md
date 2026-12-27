---
title: "io_uring_submit_and_wait_timeout(3)"
name: "io_uring_submit_and_wait_timeout"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_submit_and_wait_timeout/"
description: "io_uring_submit_and_wait_timeout – submit requests to the submission queue and wait for the completion with timeout"
---

<p>io_uring_submit_and_wait_timeout – submit requests to the submission queue and wait for the completion with timeout</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_submit_and_wait_timeout(struct io_uring *ring,
                                     struct io_uring_cqe **cqe_ptr,
                                     unsigned wait_nr,
                                     struct __kernel_timespec *ts,
                                     sigset_t *sigmask);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_submit_and_wait_timeout</b>(3) function submits the next requests from the submission queue belonging to the <i>ring</i> and waits for <i>wait_nr</i> completion events, or until the timeout <i>ts</i> expires. The completion events are stored in the <i>cqe_ptr</i> array.</p>
<p>The <i>sigmask</i> specifies the set of signals to block. If set, it is equivalent to atomically executing the following calls:</p>

<pre>sigset_t origmask;
pthread_sigmask(SIG_SETMASK, &amp;sigmask, &amp;origmask);
ret = io_uring_submit_and_wait_timeout(ring, cqe, wait_nr, ts, NULL);
pthread_sigmask(SIG_SETMASK, &amp;origmask, NULL);
</pre><p>After the caller retrieves a submission queue entry (SQE) with <b>io_uring_get_sqe</b>(3) and prepares the SQE, it can be submitted with <b>io_uring_submit_and_wait_timeout</b>(3)<b>.</b></p>
<p>Ideally used with a ring setup with <b>IORING_SETUP_SINGLE_ISSUER</b>|<b>IORING_SETUP_DEFER_TASKRUN</b> as that will greatly reduce the number of context switches that an application will see waiting on multiple requests.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_submit_and_wait_timeout</b>(3) returns the number of submitted submission queue entries. On failure it returns <b>-errno</b>. Note that in earlier versions of the liburing library, the return value was 0 on success. The most common failure case is not receiving a completion within the specified timeout, <b>-ETIME</b> is returned in this case.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_queue_init_params</b>(3), <b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_submit_and_wait</b>(3), <b>io_uring_wait_cqe</b>(3)</p>
