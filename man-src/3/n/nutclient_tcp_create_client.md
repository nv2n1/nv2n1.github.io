---
title: "nutclient_tcp_create_client(3)"
name: "nutclient_tcp_create_client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nutclient_tcp_create_client/"
description: "nutclient_tcp_create_client – TCP protocol related function for Network UPS Tools high-level client access library"
---

<p>libnutclient_tcp, nutclient_tcp_create_client, nutclient_tcp_is_connected, nutclient_tcp_disconnect, nutclient_tcp_reconnect, nutclient_tcp_set_timeout, nutclient_tcp_get_timeout – TCP protocol related function for Network UPS Tools high-level client access library</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;nutclient.h&gt;
        #include &lt;cstdint&gt; /* uint16_t */
        #include &lt;ctime&gt; /* time_t */
        typedef NUTCLIENT_t NUTCLIENT_TCP_t;
        NUTCLIENT_TCP_t nutclient_tcp_create_client(
                const char* host, uint16_t port);
        int nutclient_tcp_is_connected(NUTCLIENT_TCP_t client);
        void nutclient_tcp_disconnect(NUTCLIENT_TCP_t client);
        int nutclient_tcp_reconnect(NUTCLIENT_TCP_t client);
        void nutclient_tcp_set_timeout(NUTCLIENT_TCP_t client, time_t timeout);
        time_t nutclient_tcp_get_timeout(NUTCLIENT_TCP_t client);</code></pre><h2>DESCRIPTION</h2>
<p>These functions allow to manage connections to <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) using NUT TCP protocol.</p>

<p>•The <b>nutclient_tcp_create_client()</b> function create the <i>NUTCLIENT_TCP_t</i> context and intend to connect to upsd at <i>host</i> and <i>port</i>.</p><p>The context must be freed by <i>nutclient_destroy()</i>.</p>

<p>•<i>host</i> can be a sever name or a valid IPv4 or IPv6 address like &quot;localhost&quot;, &quot;127.0.0.1&quot; or &quot;::1&quot;.</p>

<p>•<i>port</i> is a valid TCP port, generally <i>3493</i>.</p> 
<p>•The <b>nutclient_tcp_is_connected()</b> function test if the connection is valid.</p>

<p>•The <b>nutclient_tcp_disconnect()</b> function force to disconnect the specified connection.</p>

<p>•The <b>nutclient_tcp_reconnect()</b> function force to reconnect a connection, disconnecting it if needed.</p>

<p>•The <b>nutclient_tcp_set_timeout()</b> function set the timeout duration for I/O operations.</p>

<p>•The <b>nutclient_tcp_get_timeout()</b> function retrieve the timeout duration for I/O operations.</p><p><i>timeout</i> values are specified in seconds, use negative values for blocking.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libnutclient/">libnutclient</a></b>(3) <b><a href="/docs/linux/man/3-libnutclient_general/">libnutclient_general</a></b>(3)</p>
