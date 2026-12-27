---
title: "io_uring_prep_send_set_addr(3)"
name: "io_uring_prep_send_set_addr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_send_set_addr/"
description: "io_uring_prep_send_set_addr – set address details for send requests"
---

<p>io_uring_prep_send_set_addr – set address details for send requests</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_send_set_addr(struct io_uring_sqe *sqe,
                                 const struct sockaddr *dest_addr,
                                 __u16 addr_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_send_set_addr</b>(3) function sets a socket destination address specified by <i>dest_addr</i> and its length using <i>addr_len</i> parameters. It can be used once <i>sqe</i> is prepared using any of the <b><a href="/docs/linux/man/2-send/">send</a></b>(2) io_uring helpers. See man pages of <b>io_uring_prep_send</b>(3) or <b>io_uring_prep_send_zc</b>(3).</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_prep_send</b>(3), <b>io_uring_prep_send_zc</b>(3), <b><a href="/docs/linux/man/2-send/">send</a></b>(2)</p>
