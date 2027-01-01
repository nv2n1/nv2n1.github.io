---
title: "qb_ipcc_connect(3)"
name: "qb_ipcc_connect"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qb_ipcc_connect/"
description: "qb_ipcc_connect – Create a connection to an IPC service."
---

<p>qb_ipcc_connect – Create a connection to an IPC service.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;qb/qbipcc.h&gt;
qb_ipcc_connection_t * qb_ipcc_connect(
    const char   *name,          /* name of the service. */
    size_t        max_msg_size   /* biggest msg size. */
);</code></pre><h2>PARAMS</h2>
<p><b>name </b><i>name of the service. </i></p>
<p><b>max_msg_size </b><i>biggest msg size. </i></p>  <h2>RETURN VALUE</h2>
<p>NULL (error: see errno) or a connection object.</p> <h2>NOTE</h2>
<p>It is recommended to do a one time check on the max_msg_size value using qb_ipcc_verify_dgram_max_msg_size <b>BEFORE</b> calling the connect function when IPC_SOCKET is in use. Some distributions while allow large message buffers to be set on the socket, but not actually honor them because of kernel state values. The qb_ipcc_verify_dgram_max_msg_size function both sets the socket buffer size and verifies it by doing a send/recv.</p> <h2>SEE ALSO</h2>
<p><i>qb_ipcc_send</i>(3), <i>qb_ipcc_sendv_recv</i>(3), <i>qb_ipcc_recv</i>(3), <i>qb_ipcc_event_recv</i>(3), <i>qb_ipcc_connect_async</i>(3), <i>qb_ipcc_fc_enable_max_set</i>(3), <i>qb_ipcc_is_connected</i>(3), <i>qb_ipcc_connect_continue</i>(3), <i>qb_ipcc_auth_get</i>(3), <i>qb_ipcc_sendv</i>(3), <i>qb_ipcc_context_set</i>(3), <i>qb_ipcc_context_get</i>(3), <i>qb_ipcc_verify_dgram_max_msg_size</i>(3), <i>qb_ipcc_get_buffer_size</i>(3), <i>qb_ipcc_disconnect</i>(3), <i>qb_ipcc_fd_get</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2020 Red Hat, Inc.</p>
