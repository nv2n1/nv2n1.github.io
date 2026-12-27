---
title: "io_uring_submit_and_get_events(3)"
name: "io_uring_submit_and_get_events"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_submit_and_get_events/"
description: "io_uring_submit_and_get_events – submit requests to the submission queue and flush completions"
---

<p>io_uring_submit_and_get_events – submit requests to the submission queue and flush completions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_submit_and_get_events(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_submit_and_get_events</b>(3) function submits the next events to the submission queue as with <b>io_uring_submit</b>(3)<b>.</b> After submission it will flush CQEs as with <b>io_uring_get_events</b>(3)<b>.</b></p>
<p>The benefit of this function is that it does both with only one system call.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_submit_and_get_events</b>(3) returns the number of submitted submission queue entries. On failure it returns <b>-errno</b>.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_submit</b>(3), <b>io_uring_get_events</b>(3)</p>
