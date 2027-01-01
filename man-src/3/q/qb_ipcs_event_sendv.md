---
title: "qb_ipcs_event_sendv(3)"
name: "qb_ipcs_event_sendv"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcs_event_sendv/"
description: "qb_ipcs_event_sendv – Send an asynchronous event message to the client."
---

<p>qb_ipcs_event_sendv – Send an asynchronous event message to the client.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcs.h&gt;
ssize_t qb_ipcs_event_sendv(
    qb_ipcs_connection_t   *c,        /* connection instance */
    /*
     * the iovec struct that points to the message to send
     */
    const struct iovec     *iov,
    size_t                  iov_len   /* the number of iovecs. */
);</code></pre><h2>PARAMS</h2>
<p><b>c </b><i>connection instance </i></p>
<p><b>iov </b><i>the iovec struct that points to the message to send </i></p>
<p><b>iov_len </b><i>the number of iovecs. </i></p>  <h2>RETURN VALUE</h2>
<p>size sent or -errno for errors</p> <h2>NOTE</h2>
<p>When send returns -EMSGSIZE, this means the msg is too large and will never succeed. To determine the max msg size a client can be sent, use <i>qb_ipcs_connection_get_buffer_size()</i></p> <h2>SEE ALSO</h2>
<p><i>qb_ipcs_response_send</i>(3), <i>qb_ipcs_ref</i>(3), <i>qb_ipcs_unref</i>(3), <i>qb_ipcs_connection_auth_set</i>(3), <i>qb_ipcs_service_context_get</i>(3), <i>qb_ipcs_connection_ref</i>(3), <i>qb_ipcs_connection_next_get</i>(3), <i>qb_ipcs_stats_get</i>(3), <i>qb_ipcs_connection_unref</i>(3), <i>qb_ipcs_context_set</i>(3), <i>qb_ipcs_poll_handlers_set</i>(3), <i>qb_ipcs_request_rate_limit</i>(3), <i>qb_ipcs_disconnect</i>(3), <i>qb_ipcs_connection_first_get</i>(3), <i>qb_ipcs_enforce_buffer_size</i>(3), <i>qb_ipcs_destroy</i>(3), <i>qb_ipcs_event_send</i>(3), <i>qb_ipcs_connection_stats_get_2</i>(3), <i>qb_ipcs_service_context_set</i>(3), <i>qb_ipcs_connection_stats_get</i>(3), <i>qb_ipcs_service_id_get</i>(3), <i>qb_ipcs_context_get</i>(3), <i>qb_ipcs_connection_get_buffer_size</i>(3), <i>qb_ipcs_create</i>(3), <i>qb_ipcs_run</i>(3), <i>qb_ipcs_connection_service_context_get</i>(3), <i>qb_ipcs_response_sendv</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
