---
title: "io_uring_sq_space_left(3)"
name: "io_uring_sq_space_left"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_sq_space_left/"
description: "io_uring_sq_space_left – free space in the SQ ring"
---

<p>io_uring_sq_space_left – free space in the SQ ring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
unsigned io_uring_sq_space_left(const struct io_uring *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_sq_space_left</b>(3) function returns how much space is left in the SQ ring belonging to the <i>ring</i> param.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the number of availables entries in the SQ ring.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_sq_ready</b>(3)</p>
