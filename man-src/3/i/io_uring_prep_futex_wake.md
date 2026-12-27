---
title: "io_uring_prep_futex_wake(3)"
name: "io_uring_prep_futex_wake"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_futex_wake/"
description: "io_uring_prep_futex_wake – prepare a futex wake request"
---

<p>io_uring_prep_futex_wake – prepare a futex wake request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;
#include &lt;unistd.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_futex_wake(struct io_uring_sqe *sqe,
                              const uint32_t *futex,
                              uint64_t val,
                              uint64_t mask,
                              uint32_t futex_flags,
                              unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_futex_wake</b>(3) function prepares a futex wake request. The submission queue entry <i>sqe</i> is setup for waking any waiters on the futex indicated by <i>futex</i> and at most <i>val</i> futexes. <i>futex_flags</i> indicates the <b>futex2</b>(2) modifier flags, and io_uring futex flags of <i>flags .</i></p>
<p>If a given bitset for who to wake is desired, then that must be set in <i>mask .</i> Use <b>FUTEX_BITSET_MATCH_ANY</b> to match any waiter on the given futex.</p>
<p><i>flags</i> are currently unused and hence <b>0</b> must be passed.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2) wake request. See that man page for details. Note that the io_uring futex wake request is similar to the <b>FUTEX_WAKE_BITSET</b> operation, as <b>FUTEX_WAKE</b> is a strict subset of that.</p>
<p>Available since kernel 6.7.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. On success, the value will be the index into <i>futexv</i> which received a wakeup. See the related man page for details on possible values for errors. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_prep_futex_wait</b>(3), <b>io_uring_prep_futex_waitv</b>(3), <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2) <b>futex2</b>(2)</p>
