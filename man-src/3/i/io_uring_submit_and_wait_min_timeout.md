---
title: "io_uring_submit_and_wait_min_timeout(3)"
name: "io_uring_submit_and_wait_min_timeout"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_submit_and_wait_min_timeout/"
description: "io_uring_submit_and_wait_min_timeout – submit requests to the submission queue and wait for the completion with both batch and normal timeout"
---

<p>io_uring_submit_and_wait_min_timeout – submit requests to the submission queue and wait for the completion with both batch and normal timeout</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_submit_and_wait_min_timeout(struct io_uring *ring,
                                         struct io_uring_cqe **cqe_ptr,
                                         unsigned wait_nr,
                                         struct __kernel_timespec *ts,
                                         unsigned int min_wait_usec,
                                         sigset_t *sigmask);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_submit_and_wait_min_timeout</b>(3) function submits the next requests from the submission queue belonging to the <i>ring</i> and waits for <i>wait_nr</i> completion events, or until the timeout <i>ts</i> expires. The completion events are stored in the <i>cqe_ptr</i> array. If non-zero, <i>min_wait_usec</i> denotes a timeout for the <i>wait_nr</i> batch.</p>
<p>The <i>sigmask</i> specifies the set of signals to block. If set, it is equivalent to atomically executing the following calls:</p>

<pre>sigset_t origmask;
pthread_sigmask(SIG_SETMASK, &amp;sigmask, &amp;origmask);
ret = io_uring_submit_and_wait_min_timeout(ring, cqe, wait_nr, ts, min_wait, NULL);
pthread_sigmask(SIG_SETMASK, &amp;origmask, NULL);
</pre><p>This works like <b>io_uring_submit_and_wait_timeout</b>(3) with the twist that it applies a minimum timeout for the requested batch size of requests to wait for. While <b>io_uring_submit_and_wait_timeout</b>(3) waits for as long as <i>ts</i> specifies, or until <i>wait_nr</i> of request completions have been received, if <i>min_wait_usec</i> is set, then this is the timeout for the <i>wait_nr</i> number of requests. If the requested number of completions have been received within <i>min_wait_usec</i> number of microseconds, then the function returns successfully. If that isn't the case, once <i>min_wait_usec</i> time has passed, control is returned if any completions have been posted. If no completions have been posted, the kernel switches to a normal wait of up to <i>ts</i> specified amount of time, subtracting the time already waited. If any completions are posted after this happens, control is returned immediately to the application.</p>
<p>This differs from the normal timeout waiting in that waiting continues post the initial timeout, if and only if no completions have been posted. It's meant to be used to optimize batch waiting for requests, where the application allots a budget of <i>min_wait_usec</i> amount of time to receive <i>wait_nr</i> number of completions, but if none are received, then waiting can continue without incurring extra context switches or extra kernel/user transitions.</p>
<p>Can be used with any ring, as long as the kernel supports it. Support is indicated by checking the <b>IORING_FEAT_MIN_TIMEOUT</b> feature flag after the ring has been setup. Ideally used with a ring setup with <b>IORING_SETUP_SINGLE_ISSUER</b>|<b>IORING_SETUP_DEFER_TASKRUN</b> as that will greatly reduce the number of context switches that an application will see waiting on multiple requests.</p>
<p>Available since 6.12.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_submit_and_wait_min_timeout</b>(3) returns the number of submitted submission queue entries. On failure it returns <b>-errno</b>. If the kernel doesn't support this functionality, <b>-EINVAL</b> will be returned. See note on the feature flag. The most common failure case is not receiving a completion within the specified timeout, <b>-ETIME</b> is returned in this case.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_queue_init_params</b>(3), <b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_submit_and_wait</b>(3), <b>io_uring_submit_and_wait_timeout</b>(3), <b>io_uring_wait_cqe</b>(3)</p>
