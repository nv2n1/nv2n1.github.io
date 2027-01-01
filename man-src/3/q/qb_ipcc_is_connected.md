---
title: "qb_ipcc_is_connected(3)"
name: "qb_ipcc_is_connected"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcc_is_connected/"
description: "qb_ipcc_is_connected – Is the connection connected?"
---

<p>qb_ipcc_is_connected – Is the connection connected?</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcc.h&gt;
int32_t qb_ipcc_is_connected(
    qb_ipcc_connection_t   *c   /* connection instance */
);</code></pre><h2>PARAMS</h2>
<p><b>c </b><i>connection instance </i></p>  <h2>RETURN VALUE</h2>
<p><b>QB_TRUE </b>when connected</p>
<p><b>QB_FALSE </b>when not connected</p> <h2>SEE ALSO</h2>
<p><i>qb_ipcc_send</i>(3), <i>qb_ipcc_sendv_recv</i>(3), <i>qb_ipcc_recv</i>(3), <i>qb_ipcc_event_recv</i>(3), <i>qb_ipcc_connect_async</i>(3), <i>qb_ipcc_fc_enable_max_set</i>(3), <i>qb_ipcc_connect_continue</i>(3), <i>qb_ipcc_auth_get</i>(3), <i>qb_ipcc_sendv</i>(3), <i>qb_ipcc_context_set</i>(3), <i>qb_ipcc_context_get</i>(3), <i>qb_ipcc_verify_dgram_max_msg_size</i>(3), <i>qb_ipcc_get_buffer_size</i>(3), <i>qb_ipcc_connect</i>(3), <i>qb_ipcc_disconnect</i>(3), <i>qb_ipcc_fd_get</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
