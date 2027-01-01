---
title: "ares_set_socket_configure_callback(3)"
name: "ares_set_socket_configure_callback"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_set_socket_configure_callback/"
description: "ares_set_socket_configure_callback – Set a socket configuration callback"
---

<p>ares_set_socket_configure_callback – Set a socket configuration callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
typedef int (*ares_sock_config_callback)(ares_socket_t socket_fd,
                                         int type,
                                         void *userdata)
void ares_set_socket_configure_callback(ares_channel_t *channel,
                                        ares_sock_config_callback callback,
                                        void *userdata)</code></pre><h2>DESCRIPTION</h2>
<p>This function sets a <i>callback</i> in the given ares channel handle. Cannot be used when <b>ARES_OPT_EVENT_THREAD</b> is passed to <i><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</i>.</p>
<p>This callback function will be invoked after the socket has been created, but before it has been connected to the remote server, which is an ideal time to configure various socket options. The callback must return ARES_SUCCESS if things are fine, or return -1 to signal an error. A returned error will abort the ares operation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3), <b><a href="/docs/linux/man/3-ares_set_socket_callback/">ares_set_socket_callback</a></b>(3)</p> <h2>AVAILABILITY</h2>
<p>ares_set_socket_configure_callback(3) was added in c-ares 1.11.0</p>
