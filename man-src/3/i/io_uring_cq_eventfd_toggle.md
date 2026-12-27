---
title: "io_uring_cq_eventfd_toggle(3)"
name: "io_uring_cq_eventfd_toggle"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_cq_eventfd_toggle/"
description: "io_uring_cq_eventfd_toggle – toggle eventfd notifications on or off"
---

<p>io_uring_cq_eventfd_toggle – toggle eventfd notifications on or off</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_cq_eventfd_toggle(struct io_uring *ring, bool enabled);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_cq_eventfd_toggle</b>(3) function toggles eventfd notifications for the io_uring instance specified by <i>ring</i>. If <i>enabled</i> is <b>true</b>, eventfd notifications are enabled. If <i>enabled</i> is <b>false</b>, they are disabled.</p>
<p>An eventfd must first be registered with the ring using <b>io_uring_register_eventfd</b>(3) or <b>io_uring_register_eventfd_async</b>(3) before this function can be used.</p>
<p>This can be useful when the application wants to temporarily stop receiving eventfd notifications, for example during a batch processing phase.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success. On error, a negative errno value is returned:</p>
<dl> 
<dt><b>-EOPNOTSUPP</b></dt> 
<dd>The kernel does not support toggling eventfd notifications, or no eventfd is registered.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io_uring_register_eventfd</b>(3), <b>io_uring_register_eventfd_async</b>(3), <b>io_uring_cq_eventfd_enabled</b>(3)</p>
