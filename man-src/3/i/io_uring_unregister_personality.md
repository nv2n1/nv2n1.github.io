---
title: "io_uring_unregister_personality(3)"
name: "io_uring_unregister_personality"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_unregister_personality/"
description: "io_uring_unregister_personality – unregister a personality from io_uring"
---

<p>io_uring_unregister_personality – unregister a personality from io_uring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_unregister_personality(struct io_uring *ring, int id);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_unregister_personality</b>(3) function unregisters a previously registered personality from the io_uring instance specified by <i>ring</i>. The <i>id</i> argument is the personality ID returned from a previous call to <b>io_uring_register_personality</b>(3).</p>
<p>After unregistering, the personality ID is no longer valid and must not be used in future submissions.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success. On error, a negative errno value is returned.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_register_personality</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2)</p>
