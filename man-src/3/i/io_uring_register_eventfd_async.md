---
title: "io_uring_register_eventfd_async(3)"
name: "io_uring_register_eventfd_async"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_eventfd_async/"
description: "io_uring_register_eventfd – register an eventfd with a ring"
---

<p>io_uring_register_eventfd – register an eventfd with a ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_eventfd(struct io_uring *ring,
                              int fd);
int io_uring_register_eventfd_async(struct io_uring *ring,
                                    int fd);
int io_uring_unregister_eventfd(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p><b>io_uring_register_eventfd</b>(3) registers the eventfd file descriptor <i>fd</i> with the ring identified by <i>ring</i>.</p>
<p>Whenever completions are posted to the CQ ring, an eventfd notification is generated with the registered eventfd descriptor. If <b>io_uring_register_eventfd_async</b>(3) is used, only events that completed out-of-line will trigger a notification.</p>
<p>If notifications are no longer desired, <b>io_uring_unregister_eventfd</b>(3) may be called to remove the eventfd registration. No eventfd argument is needed, as a ring can only have a single eventfd registered.</p>
 <h2>NOTES</h2>
<p>While io_uring generally takes care to avoid spurious events, they can occur. Similarly, batched completions of CQEs may only trigger a single eventfd notification even if multiple CQEs are posted. The application should make no assumptions on number of events being available having a direct correlation to eventfd notifications posted. An eventfd notification must thus only be treated as a hint to check the CQ ring for completions.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or <b>-errno</b> on error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-eventfd/">eventfd</a></b>(2)</p>
