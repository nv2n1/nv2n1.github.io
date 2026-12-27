---
title: "io_uring_cq_eventfd_enabled(3)"
name: "io_uring_cq_eventfd_enabled"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_cq_eventfd_enabled/"
description: "io_uring_cq_eventfd_enabled – check if eventfd notifications are enabled"
---

<p>io_uring_cq_eventfd_enabled – check if eventfd notifications are enabled</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
bool io_uring_cq_eventfd_enabled(const struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_cq_eventfd_enabled</b>(3) function returns whether eventfd notifications are currently enabled for the io_uring instance specified by <i>ring</i>.</p>
<p>An eventfd can be registered with a ring using <b>io_uring_register_eventfd</b>(3) or <b>io_uring_register_eventfd_async</b>(3). Once registered, notifications can be temporarily disabled using <b>io_uring_cq_eventfd_toggle</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Returns <b>true</b> if eventfd notifications are enabled, or <b>false</b> if disabled.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_register_eventfd</b>(3), <b>io_uring_register_eventfd_async</b>(3), <b>io_uring_cq_eventfd_toggle</b>(3)</p>
