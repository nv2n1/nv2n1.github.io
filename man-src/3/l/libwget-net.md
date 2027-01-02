---
title: "libwget-net(3)"
name: "libwget-net"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-net/"
description: "libwget-net – TCP sockets"
---

<p>libwget-net – TCP sockets</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int wget_net_init (void)
int wget_net_deinit (void)
void wget_tcp_set_dns (wget_tcp *tcp, wget_dns *dns)
void wget_tcp_set_tcp_fastopen (wget_tcp *tcp, bool tcp_fastopen)
bool wget_tcp_get_tcp_fastopen (wget_tcp *tcp)
void wget_tcp_set_tls_false_start (wget_tcp *tcp, bool false_start)
bool wget_tcp_get_tls_false_start (wget_tcp *tcp)
void wget_tcp_set_protocol (wget_tcp *tcp, int protocol)
int wget_tcp_get_protocol (wget_tcp *tcp)
void wget_tcp_set_preferred_family (wget_tcp *tcp, int family)
int wget_tcp_get_preferred_family (wget_tcp *tcp)
void wget_tcp_set_family (wget_tcp *tcp, int family)
int wget_tcp_get_family (wget_tcp *tcp)
int wget_tcp_get_local_port (wget_tcp *tcp)
void wget_tcp_set_connect_timeout (wget_tcp *tcp, int timeout)
void wget_tcp_set_timeout (wget_tcp *tcp, int timeout)
int wget_tcp_get_timeout (wget_tcp *tcp)
void wget_tcp_set_bind_address (wget_tcp *tcp, const char *bind_address)
void wget_tcp_set_bind_interface (wget_tcp *tcp, const char *bind_interface)
void wget_tcp_set_ssl (wget_tcp *tcp, bool ssl)
bool wget_tcp_get_ssl (wget_tcp *tcp)
const char * wget_tcp_get_ip (wget_tcp *tcp)
void wget_tcp_set_ssl_hostname (wget_tcp *tcp, const char *hostname)
const char * wget_tcp_get_ssl_hostname (wget_tcp *tcp)
wget_tcp * wget_tcp_init (void)
void wget_tcp_deinit (wget_tcp **_tcp)
int wget_tcp_ready_2_transfer (wget_tcp *tcp, int flags)
int wget_tcp_connect (wget_tcp *tcp, const char *host, uint16_t port)
int wget_tcp_tls_start (wget_tcp *tcp)
void wget_tcp_tls_stop (wget_tcp *tcp)
ssize_t wget_tcp_read (wget_tcp *tcp, char *buf, size_t count)
ssize_t wget_tcp_write (wget_tcp *tcp, const char *buf, size_t count)
ssize_t wget_tcp_vprintf (wget_tcp *tcp, const char *fmt, va_list args)
ssize_t wget_tcp_printf (wget_tcp *tcp, const char *fmt,...)
void wget_tcp_close (wget_tcp *tcp)</code></pre><h2>Detailed Description</h2>
<p>TCP sockets and DNS cache management functions.</p>

<p>The following features are supported:</p>

<ul> <li>TCP Fast Open (RFC 7413)</li> <li>SSL/TLS</li>
</ul>
<p>Most functions here take a wget_tcp structure as argument.</p>

<p>The wget_tcp structure represents a TCP connection. You create it with <b>wget_tcp_init()</b> and destroy it with <b>wget_tcp_deinit()</b>. You can connect to a remote host with <b>wget_tcp_connect()</b>, or listen for incoming connections (and accept them) with wget_tcp_listen() and wget_tcp_accept(). You end a connection with <b>wget_tcp_close()</b>.</p>

<p>There are several knobs you can use to customize the behavior of most functions here. The list that follows describes the most important parameters, although you can look at the getter and setter functions here to see them all (wget_tcp_get_xxx, wget_tcp_set_xxx).</p>

<ul> <li>Timeout: maximum time to wait for an operation to complete. For example, for <b>wget_tcp_read()</b>, it sets the maximum time to wait until some data is available to read. Most functions here can be non-blocking (with timeout = 0) returning immediately or they can block indefinitely until something happens (with timeout = -1). For any value greater than zero, the timeout is taken as milliseconds.</li> <li>Family and preferred family: these are used to determine which address family should be used when resolving a host name or IP address. You probably use AF_INET or AF_INET6 most of the time. The first one forces the library to use that family, failing if it cannot find any IP address with it. The second one is just a hint, about which family you would prefer; it will try to get an address of that family if possible, and will get another one if not.</li> <li>SSL/TLS: do you want to use TLS?</li>
</ul>
<p>When you create a new wget_tcp with <b>wget_tcp_init()</b>, it is initialized with the following parameters:</p>

<ul> <li>Timeout: -1</li> <li>Connection timeout (max. time to wait for a connection to be accepted by the remote host): -1</li> <li>DNS timeout (max. time to wait for a DNS query to return): -1</li> <li>Family: AF_UNSPEC (basically means &quot;I don't care, pick the first one available&quot;).</li>
</ul> <h2>Function Documentation</h2> <h3>int wget_net_init (void )</h3>
<p><b>Returns</b></p>
<p>0 for success, else failure</p>
<p>Initialize the resources needed for network operations.</p> <h3>int wget_net_deinit (void )</h3>
<p><b>Returns</b></p>
<p>0 for success, else failure</p>
<p>Free the resources allocated by <b>wget_net_init()</b>.</p> <h3>void wget_tcp_set_dns (wget_tcp * tcp, wget_dns * dns)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>.
<br/>
<i>protocol</i> The protocol, either WGET_PROTOCOL_HTTP_2_0 or WGET_PROTOCOL_HTTP_1_1.</p>
<p>Set the protocol for the connection provided, or globally.</p>

<p>If tcp is NULL, theprotocol will be set globally (for all connections). Otherwise, only for the provided connection (tcp).</p> <h3>void wget_tcp_set_tcp_fastopen (wget_tcp * tcp, bool tcp_fastopen)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>. Might be NULL.
<br/>
<i>tcp_fastopen</i> 1 or 0, whether to enable or disable TCP Fast Open.</p>
<p>Enable or disable TCP Fast Open (RFC 7413), if available.</p>

<p>This function is a no-op on systems where TCP Fast Open is not supported.</p>

<p>If tcp is NULL, TCP Fast Open is enabled or disabled globally.</p> <h3>bool wget_tcp_get_tcp_fastopen (wget_tcp * tcp)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>. Might be NULL.</p>
<p><b>Returns</b></p>
<p>1 if TCP Fast Open is enabled, 0 otherwise.</p>
<p>Tells whether TCP Fast Open is enabled or not.</p>

<p>You can enable and disable it with <b>wget_tcp_set_tcp_fastopen()</b>.</p> <h3>void wget_tcp_set_tls_false_start (wget_tcp * tcp, bool false_start)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>. Might be NULL.
<br/>
<i>false_start</i> 1 or 0, whether to enable or disable TLS False Start.</p>
<p>Enable or disable TLS False Start (RFC 7918).</p>

<p>If tcp is NULL, TLS False Start is enabled or disabled globally.</p> <h3>bool wget_tcp_get_tls_false_start (wget_tcp * tcp)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>. Might be NULL.</p>
<p><b>Returns</b></p>
<p>1 if TLS False Start is enabled, 0 otherwise.</p>
<p>Tells whether TLS False Start is enabled or not.</p>

<p>You can enable and disable it with <b>wget_tcp_set_tls_false_start()</b>.</p> <h3>void wget_tcp_set_protocol (wget_tcp * tcp, int protocol)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>.
<br/>
<i>protocol</i> The protocol, either WGET_PROTOCOL_HTTP_2_0 or WGET_PROTOCOL_HTTP_1_1.</p>
<p>Set the protocol for the connection provided, or globally.</p>

<p>If tcp is NULL, theprotocol will be set globally (for all connections). Otherwise, only for the provided connection (tcp).</p> <h3>int wget_tcp_get_protocol (wget_tcp * tcp)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>.</p>
<p><b>Returns</b></p>
<p>The protocol with this connection, currently WGET_PROTOCOL_HTTP_2_0 or WGET_PROTOCOL_HTTP_1_1.</p>
<p>Get protocol used with the provided connection, or globally (if tcp is NULL).</p> <h3>void wget_tcp_set_preferred_family (wget_tcp * tcp, int family)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>. Might be NULL.
<br/>
<i>family</i> One of the socket families defined in &lt;socket.h&gt;, such as AF_INET or AF_INET6.</p>
<p>Tells the preferred address family that should be used when establishing a TCP connection.</p>

<p>wget_tcp_resolve() will favor that and pick an address of that family if possible.</p>

<p>If tcp is NULL, the preferred address family will be set globally.</p> <h3>int wget_tcp_get_preferred_family (wget_tcp * tcp)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>. Might be NULL.</p>
<p><b>Returns</b></p>
<p>One of the socket families defined in &lt;socket.h&gt;, such as AF_INET or AF_INET6.</p>
<p>Get the preferred address family that was previously set with <b>wget_tcp_set_preferred_family()</b>.</p> <h3>void wget_tcp_set_family (wget_tcp * tcp, int family)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>. Might be NULL.
<br/>
<i>family</i> One of the socket families defined in &lt;socket.h&gt;, such as AF_INET or AF_INET6.</p>
<p>Tell the address family that will be used when establishing a TCP connection.</p>

<p>wget_tcp_resolve() will pick an address of that family, or fail if it cannot find one.</p>

<p>If tcp is NULL, the address family will be set globally.</p> <h3>int wget_tcp_get_family (wget_tcp * tcp)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>. Might be NULL.</p>
<p><b>Returns</b></p>
<p>One of the socket families defined in &lt;socket.h&gt;, such as AF_INET or AF_INET6.</p>
<p>Get the address family that was previously set with <b>wget_tcp_set_family()</b>.</p> <h3>int wget_tcp_get_local_port (wget_tcp * tcp)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>. Might be NULL.</p>
<p><b>Returns</b></p>
<p>The local port.</p>
<p>Get the port number the TCP connection tcp is bound to on the local machine.</p> <h3>void wget_tcp_set_connect_timeout (wget_tcp * tcp, int timeout)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A TCP connection.
<br/>
<i>timeout</i> The timeout value.</p>
<p>Set the timeout for the TCP connection.</p>

<p>This is the maximum time to wait until the remote host accepts our connection.</p>

<p>The following two values are special:</p>

<ul> <li>0: No timeout, immediate.</li> <li>-1: Infinite timeout. Wait indefinitely.</li>
</ul> <h3>void wget_tcp_set_timeout (wget_tcp * tcp, int timeout)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A TCP connection.
<br/>
<i>timeout</i> The timeout value.</p>
<p>Set the timeout (in milliseconds) for <b>wget_tcp_read()</b>, <b>wget_tcp_write()</b> and wget_tcp_accept().</p>

<p>The following two values are special:</p>

<ul> <li>0: No timeout, immediate.</li> <li>-1: Infinite timeout. Wait indefinitely.</li>
</ul> <h3>int wget_tcp_get_timeout (wget_tcp * tcp)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A TCP connection.</p>
<p><b>Returns</b></p>
<p>The timeout value that was set with <b>wget_tcp_set_timeout()</b>.</p>
<p>Get the timeout value that was set with <b>wget_tcp_set_timeout()</b>.</p> <h3>void wget_tcp_set_bind_address (wget_tcp * tcp, const char * bind_address)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A TCP connection. Might be NULL.
<br/>
<i>bind_address</i> An IP address or host name.</p>
<p>Set the IP address/hostname the socket tcp will bind to on the local machine when connecting to a remote host.</p>

<p>The hostname can explicitly set the port after a colon (':').</p>

<p>This is mainly relevant to <b>wget_tcp_connect()</b>.</p> <h3>void wget_tcp_set_bind_interface (wget_tcp * tcp, const char * bind_interface)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A TCP connection. Might be NULL.
<br/>
<i>bind_interface</i> A network interface name.</p>
<p>Set the Network Interface the socket tcp will bind to on the local machine when connecting to a remote host.</p>

<p>This is mainly relevant to <b>wget_tcp_connect()</b>.</p> <h3>void wget_tcp_set_ssl (wget_tcp * tcp, bool ssl)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>.
<br/>
<i>ssl</i> Flag to enable or disable SSL/TLS on the given connection.</p>
<p>Enable or disable SSL/TLS.</p>

<p>If tcp is NULL, TLS will be enabled globally. Otherwise, TLS will be enabled only for the provided connection.</p> <h3>bool wget_tcp_get_ssl (wget_tcp * tcp)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>.</p>
<p><b>Returns</b></p>
<p>1 if TLs is enabled, 0 otherwise.</p>
<p>Tells whether TLS is enabled or not.</p> <h3>const char * wget_tcp_get_ip (wget_tcp * tcp)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>.</p>
<p><b>Returns</b></p>
<p>IP address as string, NULL if not available.</p>
<p>Returns the IP address of a wget_tcp instance.</p> <h3>void wget_tcp_set_ssl_hostname (wget_tcp * tcp, const char * hostname)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>. Might be NULL.
<br/>
<i>hostname</i> A hostname. The value of the SNI field.</p>
<p>Sets the TLS Server Name Indication (SNI). For more info see RFC 6066, sect. 3.</p>

<p>SNI basically does at the TLS layer what the Host: header field does at the application (HTTP) layer. The server might use this information to locate an appropriate X.509 certificate from a pool of certificates, or to direct the request to a specific virtual host, for instance.</p> <h3>const char * wget_tcp_get_ssl_hostname (wget_tcp * tcp)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>. Might be NULL.</p>
<p><b>Returns</b></p>
<p>A hostname. The value of the SNI field.</p>
<p>Returns the value that was set to SNI with a previous call to <b>wget_tcp_set_ssl_hostname()</b>.</p> <h3>wget_tcp * wget_tcp_init (void )</h3>
<p><b>Returns</b></p>
<p>A new wget_tcp structure, with pre-defined parameters.</p>
<p>Create a new wget_tcp structure, that represents a TCP connection. It can be destroyed with <b>wget_tcp_deinit()</b>.</p>

<p>This function does not establish or modify a TCP connection in any way. That can be done with the other functions in this file, such as <b>wget_tcp_connect()</b> or wget_tcp_listen() and wget_tcp_accept().</p> <h3>void wget_tcp_deinit (wget_tcp ** _tcp)</h3>
<p><b>Parameters</b></p>
<p><i>_tcp</i> A <b>pointer</b> to a wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>. Might be NULL.</p>
<p>Release a TCP connection (created with <b>wget_tcp_init()</b>).</p>

<p>The wget_tcp structure will be freed and _tcp will be set to NULL.</p>

<p>If _tcp is NULL, the SNI field will be cleared.</p>

<p>Does not free the internal DNS cache, so that other connections can reuse it. Call <b>wget_dns_cache_free()</b> if you want to free it.</p> <h3>int wget_tcp_ready_2_transfer (wget_tcp * tcp, int flags)</h3>
<p>Test whether the given connection (tcp) is ready to read or write.</p>

<p>The parameter flags can have one or both (with bitwise OR) of the following values:</p>

<ul> <li>WGET_IO_READABLE: Is data available for reading?</li> <li>WGET_IO_WRITABLE: Can we write immediately (without having to wait until the TCP buffer frees)?</li>
</ul> <h3>int wget_tcp_connect (wget_tcp * tcp, const char * host, uint16_t port)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> A wget_tcp structure representing a TCP connection, returned by <b>wget_tcp_init()</b>.
<br/>
<i>host</i> Hostname or IP address to connect to.
<br/>
<i>port</i> port number</p>
<p><b>Returns</b></p>
<p>WGET_E_SUCCESS (0) on success, or a negative integer on error (some of WGET_E_XXX defined in &lt;<b>wget.h</b>&gt;<b>).</b></p>
<p>Open a TCP connection with a remote host.</p>

<p>This function will use TLS if it has been enabled for this wget_tcp. You can enable it with <b>wget_tcp_set_ssl()</b>. Additionally, you can also use <b>wget_tcp_set_ssl_hostname()</b> to set the Server Name Indication (SNI).</p>

<p>You can set which IP address and port on the local machine will the socket be bound to with <b>wget_tcp_set_bind_address()</b>. Otherwise the socket will bind to any address and port chosen by the operating system.</p>

<p>You can also set which Network Interface on the local machine will the socket be bound to with wget_tcp_bind_interface().</p>

<p>This function will try to use TCP Fast Open if enabled and available. If TCP Fast Open fails, it will fall back to the normal TCP handshake, without raising an error. You can enable TCP Fast Open with <b>wget_tcp_set_tcp_fastopen()</b>.</p>

<p>If the connection fails, WGET_E_CONNECT is returned.</p> <h3>int wget_tcp_tls_start (wget_tcp * tcp)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> An active connection.</p>
<p><b>Returns</b></p>
<p>WGET_E_SUCCESS (0) on success, or a negative integer on error (one of WGET_E_XXX, defined in &lt;<b>wget.h</b>&gt;<b>). Start TLS for this connection.</b></p>
<p>This will typically be called by wget_tcp_accept().</p>

<p>If the socket is listening (e.g. wget_tcp_listen(), wget_tcp_accept()), it will expect the client to perform a TLS handshake, and fail if it doesn't.</p>

<p>If this is a client connection (e.g. <b>wget_tcp_connect()</b>), it will try perform a TLS handshake with the server.</p> <h3>void wget_tcp_tls_stop (wget_tcp * tcp)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> An active connection.</p>
<p>Stops TLS, but does not close the connection. Data will be transmitted in the clear from now on.</p> <h3>ssize_t wget_tcp_read (wget_tcp * tcp, char * buf, size_t count)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> An active TCP connection.
<br/>
<i>buf</i> Destination buffer, at least count bytes long.
<br/>
<i>count</i> Length of the buffer buf.</p>
<p><b>Returns</b></p>
<p>Number of bytes read</p>
<p>Read count bytes of data from the TCP connection represented by tcp and store them in the buffer buf.</p>

<p>This function knows whether the provided connection is over TLS or not and it will do the right thing.</p>

<p>The tcp-&gt;timeout parameter is taken into account by this function as well. It specifies how long should this function wait until there's data available to read (in milliseconds). The default timeout is -1, which means to wait indefinitely.</p>

<p>The following two values are special:</p>

<ul> <li>0: No timeout, immediate.</li> <li>-1: Infinite timeout. Wait indefinitely until a new connection comes.</li>
</ul>
<p>You can set the timeout with <b>wget_tcp_set_timeout()</b>.</p>

<p>In particular, the returned value will be zero if no data was available for reading before the timeout elapsed.</p> <h3>ssize_t wget_tcp_write (wget_tcp * tcp, const char * buf, size_t count)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> An active TCP connection.
<br/>
<i>buf</i> A buffer, at least count bytes long.
<br/>
<i>count</i> Number of bytes from buf to send through tcp.</p>
<p><b>Returns</b></p>
<p>The number of bytes written, or -1 on error.</p>
<p>Write count bytes of data from the buffer buf to the TCP connection represented by tcp.</p>

<p>This function knows whether the provided connection is over TLS or not and it will do the right thing.</p>

<p>TCP Fast Open will be used if it's available and enabled. You can enable TCP Fast Open with <b>wget_tcp_set_tcp_fastopen()</b>.</p>

<p>This function honors the timeout parameter. If the write operation fails because the socket buffer is full, then it will wait at most that amount of milliseconds. If after the timeout the socket is still unavailable for writing, this function returns zero.</p>

<p>The following two values are special:</p>

<ul> <li>0: No timeout. The socket must be available immediately.</li> <li>-1: Infinite timeout. Wait indefinitely until the socket becomes available.</li>
</ul>
<p>You can set the timeout with <b>wget_tcp_set_timeout()</b>.</p> <h3>ssize_t wget_tcp_vprintf (wget_tcp * tcp, const char * fmt, va_list args)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> An active TCP connection.
<br/>
<i>fmt</i> Format string (like in <a href="/docs/linux/man/3-printf/">printf</a>(3)).
<br/>
<i>args</i> va_args argument list (like in <a href="/docs/linux/man/3-vprintf/">vprintf</a>(3))</p>
<p>Write data in vprintf-style format, to the connection tcp.</p>

<p>It uses <b>wget_tcp_write()</b>.</p> <h3>ssize_t wget_tcp_printf (wget_tcp * tcp, const char * fmt, ...)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> An active TCP connection.
<br/>
<i>fmt</i> Format string (like in <a href="/docs/linux/man/3-printf/">printf</a>(3)).</p>
<p>Write data in printf-style format, to the connection tcp.</p>

<p>It uses <b>wget_tcp_vprintf()</b>, which in turn uses <b>wget_tcp_write()</b>.</p> <h3>void wget_tcp_close (wget_tcp * tcp)</h3>
<p><b>Parameters</b></p>
<p><i>tcp</i> An active TCP connection</p>
<p>Close a TCP connection.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
