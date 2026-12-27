---
title: "io_uring_register_personality(3)"
name: "io_uring_register_personality"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_personality/"
description: "io_uring_register_personality – register credentials with io_uring"
---

<p>io_uring_register_personality – register credentials with io_uring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_personality(struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_personality</b>(3) function registers the credentials of the calling application with the io_uring instance specified by <i>ring</i>. This allows a ring to be shared between separate users or processes while maintaining credential separation.</p>
<p>The returned personality ID can be used in the <i>personality</i> field of a submission queue entry to execute that request with the registered credentials.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a positive personality ID on success that can be used in future operations. On error, a negative errno value is returned.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_unregister_personality</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2)</p>
