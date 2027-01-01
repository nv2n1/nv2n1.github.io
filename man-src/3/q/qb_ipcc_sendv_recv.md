---
title: "qb_ipcc_sendv_recv(3)"
name: "qb_ipcc_sendv_recv"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcc_sendv_recv/"
description: "qb_ipcc_sendv_recv – This is a convenience function that simply sends and then recvs."
---

<p>qb_ipcc_sendv_recv – This is a convenience function that simply sends and then recvs.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcc.h&gt;
ssize_t qb_ipcc_sendv_recv(
    qb_ipcc_connection_t   *c,           /* connection instance */
    const struct iovec     *iov,         /* pointer to an iovec struct to send */
    uint32_t                iov_len,     /* the number of iovecs used */
    void                   *msg_ptr,     /* pointer to a message buffer to receive into */
    size_t                  msg_len,     /* the size of the buffer */
    int32_t                 ms_timeout   /* max time to wait for a response*/
);</code></pre><h2>PARAMS</h2>
<p><b>c </b><i>connection instance </i></p>
<p><b>iov </b><i>pointer to an iovec struct to send </i></p>
<p><b>iov_len </b><i>the number of iovecs used </i></p>
<p><b>msg_ptr </b><i>pointer to a message buffer to receive into </i></p>
<p><b>msg_len </b><i>the size of the buffer </i></p>
<p><b>ms_timeout </b><i>max time to wait for a response</i></p>  <h2>NOTE</h2>
<p>that msg_ptr will include a <i>qb_ipc_response_header</i> at the top of the message.</p> <h2>SEE ALSO</h2>
<p><i>qb_ipcc_send</i>(3), <i>qb_ipcc_recv</i>(3), <i>qb_ipcc_event_recv</i>(3), <i>qb_ipcc_connect_async</i>(3), <i>qb_ipcc_fc_enable_max_set</i>(3), <i>qb_ipcc_is_connected</i>(3), <i>qb_ipcc_connect_continue</i>(3), <i>qb_ipcc_auth_get</i>(3), <i>qb_ipcc_sendv</i>(3), <i>qb_ipcc_context_set</i>(3), <i>qb_ipcc_context_get</i>(3), <i>qb_ipcc_verify_dgram_max_msg_size</i>(3), <i>qb_ipcc_get_buffer_size</i>(3), <i>qb_ipcc_connect</i>(3), <i>qb_ipcc_disconnect</i>(3), <i>qb_ipcc_fd_get</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
