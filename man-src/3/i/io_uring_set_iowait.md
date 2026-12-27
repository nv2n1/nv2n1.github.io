---
title: "io_uring_set_iowait(3)"
name: "io_uring_set_iowait"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_set_iowait/"
description: "io_uring_set_iowait – toggle of iowait usage when waiting on CQEs"
---

<p>io_uring_set_iowait – toggle of iowait usage when waiting on CQEs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_set_iowait(struct io_uring *ring,
                        bool enable_iowait);</code></pre><h2>DESCRIPTION</h2>
<p>By default, io_uring marks a waiting task as being in iowait if it's sleeping waiting on events and there are pending requests. This isn't necessarily always useful, and may be confusing on non-storage setups where iowait isn't expected. It can also cause extra power usage by preventing the CPU from entering lower sleep states.</p>
<p>The <b>io_uring_set_iowait</b>(3) function allows the user to toggle this behavior. If <b>enable_iowait</b> is set to true, the iowait behavior is enabled. If it is set to false, the iowait behavior is disabled. The iowait behavior is enabled by default when a ring is created.</p>
<p>If the iowait is disabled, the submit functions will set <b>IORING_ENTER_NO_IOWAIT</b> in the <b>flags</b> argument to <b><a href="/docs/linux/man/2-io_uring_enter/">io_uring_enter</a></b>(2).</p>
<p>If the kernel supports this feature, it will be marked by having the <b>IORING_FEAT_NO_IOWAIT</b> feature flag set.</p>
<p>Available since kernel 6.15.</p>

 <h2>RETURN VALUE</h2>
<p>On success, <b>io_uring_set_iowait</b>(3) returns 0. On failure, it returns <b>-EOPNOTSUPP</b>.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_uring_enter/">io_uring_enter</a></b>(2), <b>io_uring_submit</b>(3), <b>io_uring_submit_and_wait</b>(3)</p>
