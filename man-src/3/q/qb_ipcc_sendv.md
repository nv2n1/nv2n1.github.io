---
title: "qb_ipcc_sendv(3)"
name: "qb_ipcc_sendv"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcc_sendv/"
description: "qb_ipcc_sendv – Send a message (iovec)."
---

<p>qb_ipcc_sendv – Send a message (iovec).</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcc.h&gt;
ssize_t qb_ipcc_sendv(
    qb_ipcc_connection_t   *c,        /* connection instance */
    const struct iovec     *iov,      /* pointer to an iovec struct to send */
    size_t                  iov_len   /* the number of iovecs used */
);</code></pre><h2>PARAMS</h2>
<p><b>c </b><i>connection instance </i></p>
<p><b>iov </b><i>pointer to an iovec struct to send </i></p>
<p><b>iov_len </b><i>the number of iovecs used </i></p>  <h2>RETURN VALUE</h2>
<p>(size sent, -errno == error)</p> <h2>NOTE</h2>
<p>the iov[0] must be a <i>qb_ipc_request_header</i>. The server will read the size field to determine how much to recv.</p> <h2>SEE ALSO</h2>
<p><i>qb_ipcc_send</i>(3), <i>qb_ipcc_sendv_recv</i>(3), <i>qb_ipcc_recv</i>(3), <i>qb_ipcc_event_recv</i>(3), <i>qb_ipcc_connect_async</i>(3), <i>qb_ipcc_fc_enable_max_set</i>(3), <i>qb_ipcc_is_connected</i>(3), <i>qb_ipcc_connect_continue</i>(3), <i>qb_ipcc_auth_get</i>(3), <i>qb_ipcc_context_set</i>(3), <i>qb_ipcc_context_get</i>(3), <i>qb_ipcc_verify_dgram_max_msg_size</i>(3), <i>qb_ipcc_get_buffer_size</i>(3), <i>qb_ipcc_connect</i>(3), <i>qb_ipcc_disconnect</i>(3), <i>qb_ipcc_fd_get</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
