---
title: "zmq_getsockopt(3)"
name: "zmq_getsockopt"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_getsockopt/"
description: "zmq_getsockopt – get 0MQ socket options"
---

<p>zmq_getsockopt – get 0MQ socket options</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_getsockopt (void *socket, int
    option_name, void *option_value,
    size_t *option_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_getsockopt()</i> function shall retrieve the value for the option specified by the <i>option_name</i> argument for the 0MQ socket pointed to by the <i>socket</i> argument, and store it in the buffer pointed to by the <i>option_value</i> argument. The <i>option_len</i> argument is the size in bytes of the buffer pointed to by <i>option_value</i>; upon successful completion <i>zmq_getsockopt()</i> shall modify the <i>option_len</i> argument to indicate the actual size of the option value stored in the buffer.</p>
<p>The following options can be retrieved with the <i>zmq_getsockopt()</i> function:</p> <h3>ZMQ_AFFINITY: Retrieve I/O thread affinity</h3>
<p>The <i>ZMQ_AFFINITY</i> option shall retrieve the I/O thread affinity for newly created connections on the specified <i>socket</i>.</p>
<p>Affinity determines which threads from the 0MQ I/O thread pool associated with the socket’s <i>context</i> shall handle newly created connections. A value of zero specifies no affinity, meaning that work shall be distributed fairly among all 0MQ I/O threads in the thread pool. For non-zero values, the lowest bit corresponds to thread 1, second lowest bit to thread 2 and so on. For example, a value of 3 specifies that subsequent connections on <i>socket</i> shall be handled exclusively by I/O threads 1 and 2.</p>
<p>See also <b>zmq_init</b>(3) for details on allocating the number of I/O threads for a specific <i>context</i>.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">uint64_t</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A (bitmap)</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">N/A</td> </tr>
</table>
 <h3>ZMQ_BACKLOG: Retrieve maximum length of the queue of outstanding connections</h3>
<p>The <i>ZMQ_BACKLOG</i> option shall retrieve the maximum length of the queue of outstanding peer connections for the specified <i>socket</i>; this only applies to connection-oriented transports. For details refer to your operating system documentation for the <i>listen</i> function.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">connections</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">100</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, only for connection-oriented transports</td> </tr>
</table>
 <h3>ZMQ_BINDTODEVICE: Retrieve name of device the socket is bound to</h3>
<p>The <i>ZMQ_BINDTODEVICE</i> option retrieves the name of the device this socket is bound to, eg. an interface or VRF. If a socket is bound to an interface, only packets received from that interface are processed by the socket. If device is a VRF device, then subsequent binds/connects to that socket use addresses in the VRF routing table.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">not set</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or UDP transports.</td> </tr>
</table>
 <h3>ZMQ_CONNECT_TIMEOUT: Retrieve connect() timeout</h3>
<p>Retrieves how long to wait before timing-out a connect() system call. The connect() system call normally takes a long time before it returns a time out error. Setting this option allows the library to time out the call at an earlier interval.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (disabled)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_CURVE_PUBLICKEY: Retrieve current CURVE public key</h3>
<p>Retrieves the current long term public key for the socket. You can provide either a 32 byte buffer, to retrieve the binary key value, or a 41 byte buffer, to retrieve the key in a printable Z85 format. NOTE: to fetch a printable key, the buffer must be 41 bytes large to hold the 40-char key value and one null byte.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data or Z85 text string</td> </tr> <tr> <td style="vertical-align: top;">Option value size</td> <td style="vertical-align: top;">32 or 41</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">null</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_CURVE_SECRETKEY: Retrieve current CURVE secret key</h3>
<p>Retrieves the current long term secret key for the socket. You can provide either a 32 byte buffer, to retrieve the binary key value, or a 41 byte buffer, to retrieve the key in a printable Z85 format. NOTE: to fetch a printable key, the buffer must be 41 bytes large to hold the 40-char key value and one null byte.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data or Z85 text string</td> </tr> <tr> <td style="vertical-align: top;">Option value size</td> <td style="vertical-align: top;">32 or 41</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">null</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_CURVE_SERVERKEY: Retrieve current CURVE server key</h3>
<p>Retrieves the current server key for the client socket. You can provide either a 32 byte buffer, to retrieve the binary key value, or a 41-byte buffer, to retrieve the key in a printable Z85 format. NOTE: to fetch a printable key, the buffer must be 41 bytes large to hold the 40-char key value and one null byte.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data or Z85 text string</td> </tr> <tr> <td style="vertical-align: top;">Option value size</td> <td style="vertical-align: top;">32 or 41</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">null</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_EVENTS: Retrieve socket event state</h3>
<p>The <i>ZMQ_EVENTS</i> option shall retrieve the event state for the specified <i>socket</i>. The returned value is a bit mask constructed by OR’ing a combination of the following event flags:</p>
<p><b>ZMQ_POLLIN</b></p>
<p>Indicates that at least one message may be received from the specified socket without blocking.</p>
<p><b>ZMQ_POLLOUT</b></p>
<p>Indicates that at least one message may be sent to the specified socket without blocking.</p>
<p>The combination of a file descriptor returned by the <i>ZMQ_FD</i> option being ready for reading but no actual events returned by a subsequent retrieval of the <i>ZMQ_EVENTS</i> option is valid; applications should simply ignore this case and restart their polling operation/event loop.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A (flags)</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_FD: Retrieve file descriptor associated with the socket</h3>
<p>The <i>ZMQ_FD</i> option shall retrieve the file descriptor associated with the specified <i>socket</i>. The returned file descriptor can be used to integrate the socket into an existing event loop; the 0MQ library shall signal any pending events on the socket in an <i>edge-triggered</i> fashion by making the file descriptor become ready for reading.</p>

<p><br/>
<b>Note</b></p><p>The ability to read from the returned file descriptor does not necessarily indicate that messages are available to be read from, or can be written to, the underlying socket; applications must retrieve the actual event state with a subsequent retrieval of the <i>ZMQ_EVENTS</i> option.</p>
 
<p><br/>
<b>Note</b></p><p>The returned file descriptor is also used internally by the <i>zmq_send</i> and <i>zmq_recv</i> functions. As the descriptor is edge triggered, applications must update the state of <i>ZMQ_EVENTS</i> after each invocation of <i>zmq_send</i> or <i>zmq_recv</i>.To be more explicit: after calling <i>zmq_send</i> the socket may become readable (and vice versa) without triggering a read event on the file descriptor.</p>
 
<p><br/>
<b>Caution</b></p><p>The returned file descriptor is intended for use with a <i>poll</i> or similar system call only. Applications must never attempt to read or write data to it directly, neither should they try to close it.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int on POSIX systems, SOCKET on Windows</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_GSSAPI_PLAINTEXT: Retrieve GSSAPI plaintext or encrypted status</h3>
<p>Returns the <i>ZMQ_GSSAPI_PLAINTEXT</i> option, if any, previously set on the socket. A value of <i>1</i> means that communications will be plaintext. A value of <i>0</i> means communications will be encrypted.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or IPC transports</td> </tr>
</table>
 <h3>ZMQ_GSSAPI_PRINCIPAL: Retrieve the name of the GSSAPI principal</h3>
<p>The <i>ZMQ_GSSAPI_PRINCIPAL</i> option shall retrieve the principal name set for the GSSAPI security mechanism. The returned value shall be a NULL-terminated string and MAY be empty. The returned size SHALL include the terminating null byte.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">NULL-terminated character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">null string</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or IPC transports</td> </tr>
</table>
 <h3>ZMQ_GSSAPI_SERVER: Retrieve current GSSAPI server role</h3>
<p>Returns the <i>ZMQ_GSSAPI_SERVER</i> option, if any, previously set on the socket.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or IPC transports</td> </tr>
</table>
 <h3>ZMQ_GSSAPI_SERVICE_PRINCIPAL: Retrieve the name of the GSSAPI service principal</h3>
<p>The <i>ZMQ_GSSAPI_SERVICE_PRINCIPAL</i> option shall retrieve the principal name of the GSSAPI server to which a GSSAPI client socket intends to connect. The returned value shall be a NULL-terminated string and MAY be empty. The returned size SHALL include the terminating null byte.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">NULL-terminated character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">null string</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or IPC transports</td> </tr>
</table>
 <h3>ZMQ_GSSAPI_SERVICE_PRINCIPAL_NAMETYPE: Retrieve nametype for service principal</h3>
<p>Returns the <i>ZMQ_GSSAPI_SERVICE_PRINCIPAL_NAMETYPE</i> option, if any, previously set on the socket. A value of <i>ZMQ_GSSAPI_NT_HOSTBASED</i> (0) means the name specified with <i>ZMQ_GSSAPI_SERVICE_PRINCIPAL</i> is interpreted as a host based name. A value of <i>ZMQ_GSSAPI_NT_USER_NAME</i> (1) means it is interpreted as a local user name. A value of <i>ZMQ_GSSAPI_NT_KRB5_PRINCIPAL</i> (2) means it is interpreted as an unparsed principal name string (valid only with the krb5 GSSAPI mechanism).</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1, 2</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (ZMQ_GSSAPI_NT_HOSTBASED)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or IPC transports</td> </tr>
</table>
 <h3>ZMQ_GSSAPI_PRINCIPAL_NAMETYPE: Retrieve nametype for service principal</h3>
<p>Returns the <i>ZMQ_GSSAPI_PRINCIPAL_NAMETYPE</i> option, if any, previously set on the socket. A value of <i>ZMQ_GSSAPI_NT_HOSTBASED</i> (0) means the name specified with <i>ZMQ_GSSAPI_PRINCIPAL</i> is interpreted as a host based name. A value of <i>ZMQ_GSSAPI_NT_USER_NAME</i> (1) means it is interpreted as a local user name. A value of <i>ZMQ_GSSAPI_NT_KRB5_PRINCIPAL</i> (2) means it is interpreted as an unparsed principal name string (valid only with the krb5 GSSAPI mechanism).</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1, 2</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (ZMQ_GSSAPI_NT_HOSTBASED)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or IPC transports</td> </tr>
</table>
 <h3>ZMQ_HANDSHAKE_IVL: Retrieve maximum handshake interval</h3>
<p>The <i>ZMQ_HANDSHAKE_IVL</i> option shall retrieve the maximum handshake interval for the specified <i>socket</i>. Handshaking is the exchange of socket configuration information (socket type, routing id, security) that occurs when a connection is first opened, only for connection-oriented transports. If handshaking does not complete within the configured time, the connection shall be closed. The value 0 means no handshake time limit.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">30000</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all but ZMQ_STREAM, only for connection-oriented transports</td> </tr>
</table>
 <h3>ZMQ_IDENTITY: Retrieve socket identity</h3>
<p>This option name is now deprecated. Use ZMQ_ROUTING_ID instead. ZMQ_IDENTITY remains as an alias for now.</p> <h3>ZMQ_IMMEDIATE: Retrieve attach-on-connect value</h3>
<p>Retrieve the state of the attach on connect value. If set to 1, will delay the attachment of a pipe on connect until the underlying connection has completed. This will cause the socket to block if there are no other connections, but will prevent queues from filling on pipes awaiting connection.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, primarily when using TCP/IPC transports.</td> </tr>
</table>
 <h3>ZMQ_INVERT_MATCHING: Retrieve inverted filtering status</h3>
<p>Returns the value of the <i>ZMQ_INVERT_MATCHING</i> option. A value of 1 means the socket uses inverted prefix matching.</p>
<p>On <i>PUB</i> and <i>XPUB</i> sockets, this causes messages to be sent to all connected sockets <i>except</i> those subscribed to a prefix that matches the message. On <i>SUB</i> sockets, this causes only incoming messages that do <i>not</i> match any of the socket’s subscriptions to be received by the user.</p>
<p>Whenever <i>ZMQ_INVERT_MATCHING</i> is set to 1 on a <i>PUB</i> socket, all <i>SUB</i> sockets connecting to it must also have the option set to 1. Failure to do so will have the <i>SUB</i> sockets reject everything the <i>PUB</i> socket sends them. <i>XSUB</i> sockets do not need to do this because they do not filter incoming messages.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0,1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_PUB, ZMQ_XPUB, ZMQ_SUB</td> </tr>
</table>
 <h3>ZMQ_IPV4ONLY: Retrieve IPv4-only socket override status</h3>
<p>Retrieve the IPv4-only option for the socket. This option is deprecated. Please use the ZMQ_IPV6 option.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1 (true)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_IPV6: Retrieve IPv6 socket status</h3>
<p>Retrieve the IPv6 option for the socket. A value of 1 means IPv6 is enabled on the socket, while 0 means the socket will use only IPv4. When IPv6 is enabled the socket will connect to, or accept connections from, both IPv4 and IPv6 hosts.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_LAST_ENDPOINT: Retrieve the last endpoint set</h3>
<p>The <i>ZMQ_LAST_ENDPOINT</i> option shall retrieve the last endpoint bound for TCP and IPC transports. The returned value will be a string in the form of a ZMQ DSN. Note that if the TCP host is INADDR_ANY, indicated by a *, then the returned address will be 0.0.0.0 (for IPv4). Note: not supported on GNU/Hurd with IPC due to non-working getsockname().</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">NULL-terminated character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">NULL</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when binding TCP or IPC transports</td> </tr>
</table>
 <h3>ZMQ_LINGER: Retrieve linger period for socket shutdown</h3>
<p>The <i>ZMQ_LINGER</i> option shall retrieve the linger period for the specified <i>socket</i>. The linger period determines how long pending messages which have yet to be sent to a peer shall linger in memory after a socket is closed with <b><a href="/docs/linux/man/3-zmq_close/">zmq_close</a></b>(3), and further affects the termination of the socket’s context with <b><a href="/docs/linux/man/3-zmq_ctx_term/">zmq_ctx_term</a></b>(3). The following outlines the different behaviours:</p>

<p>•The default value of <i>-1</i> specifies an infinite linger period. Pending messages shall not be discarded after a call to <i>zmq_close()</i>; attempting to terminate the socket’s context with <i>zmq_ctx_term()</i> shall block until all pending messages have been sent to a peer.</p>

<p>•The value of <i>0</i> specifies no linger period. Pending messages shall be discarded immediately when the socket is closed with <i>zmq_close()</i>.</p>

<p>•Positive values specify an upper bound for the linger period in milliseconds. Pending messages shall not be discarded after a call to <i>zmq_close()</i>; attempting to terminate the socket’s context with <i>zmq_ctx_term()</i> shall block until either all pending messages have been sent to a peer, or the linger period expires, after which any pending messages shall be discarded.</p><table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (infinite)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_MAXMSGSIZE: Maximum acceptable inbound message size</h3>
<p>The option shall retrieve limit for the inbound messages. If a peer sends a message larger than ZMQ_MAXMSGSIZE it is disconnected. Value of -1 means <i>no limit</i>.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int64_t</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_MECHANISM: Retrieve current security mechanism</h3>
<p>The <i>ZMQ_MECHANISM</i> option shall retrieve the current security mechanism for the socket.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">ZMQ_NULL, ZMQ_PLAIN, ZMQ_CURVE, or ZMQ_GSSAPI</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">ZMQ_NULL</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or IPC transports</td> </tr>
</table>
 <h3>ZMQ_MULTICAST_HOPS: Maximum network hops for multicast packets</h3>
<p>The option shall retrieve time-to-live used for outbound multicast packets. The default of 1 means that the multicast packets don’t leave the local network.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">network hops</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using multicast transports</td> </tr>
</table>
 <h3>ZMQ_MULTICAST_MAXTPDU: Maximum transport data unit size for multicast packets</h3>
<p>The <i>ZMQ_MULTICAST_MAXTPDU</i> option shall retrieve the maximum transport data unit size used for outbound multicast packets.</p>
<p>This must be set at or below the minimum Maximum Transmission Unit (MTU) for all network paths over which multicast reception is required.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1500</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using multicast transports</td> </tr>
</table>
 <h3>ZMQ_PLAIN_PASSWORD: Retrieve current password</h3>
<p>The <i>ZMQ_PLAIN_PASSWORD</i> option shall retrieve the last password set for the PLAIN security mechanism. The returned value shall be a NULL-terminated string and MAY be empty. The returned size SHALL include the terminating null byte.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">NULL-terminated character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">null string</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or IPC transports</td> </tr>
</table>
 <h3>ZMQ_PLAIN_SERVER: Retrieve current PLAIN server role</h3>
<p>Returns the <i>ZMQ_PLAIN_SERVER</i> option, if any, previously set on the socket.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or IPC transports</td> </tr>
</table>
 <h3>ZMQ_PLAIN_USERNAME: Retrieve current PLAIN username</h3>
<p>The <i>ZMQ_PLAIN_USERNAME</i> option shall retrieve the last username set for the PLAIN security mechanism. The returned value shall be a NULL-terminated string and MAY be empty. The returned size SHALL include the terminating null byte.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">NULL-terminated character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">null string</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or IPC transports</td> </tr>
</table>
 <h3>ZMQ_USE_FD: Retrieve the pre-allocated socket file descriptor</h3>
<p>The <i>ZMQ_USE_FD</i> option shall retrieve the pre-allocated file descriptor that has been assigned to a ZMQ socket, if any. -1 shall be returned if a pre-allocated file descriptor was not set for the socket.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">file descriptor</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all bound sockets, when using IPC or TCP transport</td> </tr>
</table>

<p>ZMQ_PRIORITY: Retrieve the Priority on socket</p>
 <pre>Gets the protocol-defined priority for all packets to be sent on this
socket, where supported by the OS.
[horizontal]
Option value type:: int
Option value unit:: &gt;0
Default value:: 0
Applicable socket types:: all, only for connection-oriented transports
ZMQ_RATE: Retrieve multicast data rate</pre> <p>The <i>ZMQ_RATE</i> option shall retrieve the maximum send or receive data rate for multicast transports using the specified <i>socket</i>.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">kilobits per second</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">100</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using multicast transports</td> </tr>
</table>
 <h3>ZMQ_RCVBUF: Retrieve kernel receive buffer size</h3>
<p>The <i>ZMQ_RCVBUF</i> option shall retrieve the underlying kernel receive buffer size for the specified <i>socket</i>. For details refer to your operating system documentation for the <i>SO_RCVBUF</i> socket option.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">8192</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_RCVHWM: Retrieve high water mark for inbound messages</h3>
<p>The <i>ZMQ_RCVHWM</i> option shall return the high water mark for inbound messages on the specified <i>socket</i>. The high water mark is a hard limit on the maximum number of outstanding messages 0MQ shall queue in memory for any single peer that the specified <i>socket</i> is communicating with. A value of zero means no limit.</p>
<p>If this limit has been reached the socket shall enter an exceptional state and depending on the socket type, 0MQ shall take appropriate action such as blocking or dropping sent messages. Refer to the individual socket descriptions in <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) for details on the exact action taken for each socket type.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">messages</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1000</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_RCVMORE: More message data parts to follow</h3>
<p>The <i>ZMQ_RCVMORE</i> option shall return True (1) if the message part last received from the <i>socket</i> was a data part with more parts to follow. If there are no data parts to follow, this option shall return False (0).</p>
<p>Refer to <b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) and <b><a href="/docs/linux/man/3-zmq_recv/">zmq_recv</a></b>(3) for a detailed description of multi-part messages.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_RCVTIMEO: Maximum time before a socket operation returns with EAGAIN</h3>
<p>Retrieve the timeout for recv operation on the socket. If the value is 0, <i><a href="/docs/linux/man/3-zmq_recv/">zmq_recv</a>(3)</i> will return immediately, with a EAGAIN error if there is no message to receive. If the value is -1, it will block until a message is available. For all other values, it will wait for a message for that amount of time before returning with an EAGAIN error.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (infinite)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_RECONNECT_IVL: Retrieve reconnection interval</h3>
<p>The <i>ZMQ_RECONNECT_IVL</i> option shall retrieve the initial reconnection interval for the specified <i>socket</i>. The reconnection interval is the period 0MQ shall wait between attempts to reconnect disconnected peers when using connection-oriented transports. The value -1 means no reconnection.</p>

<p><br/>
<b>Note</b></p><p>The reconnection interval may be randomized by 0MQ to prevent reconnection storms in topologies with a large number of peers per socket.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">100</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, only for connection-oriented transports</td> </tr>
</table>
 <h3>ZMQ_RECONNECT_IVL_MAX: Retrieve max reconnection interval</h3>
<p>The <i>ZMQ_RECONNECT_IVL_MAX</i> option shall retrieve the max reconnection interval for the specified <i>socket</i>. 0MQ shall wait at most the configured interval between reconnection attempts. The interval grows exponentionally (i.e.: it is doubled) with each attempt until it reaches ZMQ_RECONNECT_IVL_MAX. Default value means that the reconnect interval is based exclusively on ZMQ_RECONNECT_IVL and no exponential backoff is performed.</p>

<p><br/>
<b>Note</b></p><p>Value has to be greater or equal than ZMQ_RECONNECT_IVL, or else it will be ignored.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (ZMQ_RECONNECT_IVL will be used)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, only for connection-oriented transport</td> </tr>
</table>
 <h3>ZMQ_RECONNECT_STOP: Retrieve condition where reconnection will stop</h3>
<p>The <i>ZMQ_RECONNECT_STOP</i> option shall retrieve the conditions under which automatic reconnection will stop.</p>
<p>The <i>ZMQ_RECONNECT_STOP_CONN_REFUSED</i> option will stop reconnection when 0MQ receives the ECONNREFUSED return code from the connect. This indicates that there is no code bound to the specified endpoint.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;"><i>ZMQ_RECONNECT_STOP_CONN_REFUSED</i></td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, only for connection-oriented transports</td> </tr>
</table>
 <h3>ZMQ_RECOVERY_IVL: Get multicast recovery interval</h3>
<p>The <i>ZMQ_RECOVERY_IVL</i> option shall retrieve the recovery interval for multicast transports using the specified <i>socket</i>. The recovery interval determines the maximum time in milliseconds that a receiver can be absent from a multicast group before unrecoverable data loss will occur.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">10000</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using multicast transports</td> </tr>
</table>
 <h3>ZMQ_ROUTING_ID: Retrieve socket routing id</h3>
<p>The <i>ZMQ_ROUTING_ID</i> option shall retrieve the routing id of the specified <i>socket</i>. Routing ids are used only by the request/reply pattern. Specifically, it can be used in tandem with ROUTER socket to route messages to the peer with a specific routing id.</p>
<p>A routing id must be at least one byte and at most 255 bytes long. Identities starting with a zero byte are reserved for use by the 0MQ infrastructure.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">NULL</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_REP, ZMQ_REQ, ZMQ_ROUTER, ZMQ_DEALER.</td> </tr>
</table>
 <h3>ZMQ_SNDBUF: Retrieve kernel transmit buffer size</h3>
<p>The <i>ZMQ_SNDBUF</i> option shall retrieve the underlying kernel transmit buffer size for the specified <i>socket</i>. For details refer to your operating system documentation for the <i>SO_SNDBUF</i> socket option.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">8192</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_SNDHWM: Retrieves high water mark for outbound messages</h3>
<p>The <i>ZMQ_SNDHWM</i> option shall return the high water mark for outbound messages on the specified <i>socket</i>. The high water mark is a hard limit on the maximum number of outstanding messages 0MQ shall queue in memory for any single peer that the specified <i>socket</i> is communicating with. A value of zero means no limit.</p>
<p>If this limit has been reached the socket shall enter an exceptional state and depending on the socket type, 0MQ shall take appropriate action such as blocking or dropping sent messages. Refer to the individual socket descriptions in <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) for details on the exact action taken for each socket type.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">messages</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1000</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_SNDTIMEO: Maximum time before a socket operation returns with EAGAIN</h3>
<p>Retrieve the timeout for send operation on the socket. If the value is 0, <i><a href="/docs/linux/man/3-zmq_send/">zmq_send</a>(3)</i> will return immediately, with a EAGAIN error if the message cannot be sent. If the value is -1, it will block until the message is sent. For all other values, it will try to send the message for that amount of time before returning with an EAGAIN error.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (infinite)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_SOCKS_PROXY: Retrieve SOCKS5 proxy address</h3>
<p>The <i>ZMQ_SOCKS_PROXY</i> option shall retrieve the SOCKS5 proxy address in string format. The returned value shall be a NULL-terminated string and MAY be empty. The returned size SHALL include the terminating null byte.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">NULL-terminated character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">null string</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports</td> </tr>
</table>
 <h3>ZMQ_TCP_KEEPALIVE: Override SO_KEEPALIVE socket option</h3>
<p>Override <i>SO_KEEPALIVE</i> socket option(where supported by OS). The default value of -1 means to skip any overrides and leave it to OS default.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">-1,0,1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (leave to OS default)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_TCP_KEEPALIVE_CNT: Override TCP_KEEPCNT socket option</h3>
<p>Override <i>TCP_KEEPCNT</i> socket option(where supported by OS). The default value of -1 means to skip any overrides and leave it to OS default.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">-1,&gt;0</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (leave to OS default)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_TCP_KEEPALIVE_IDLE: Override TCP_KEEPIDLE (or TCP_KEEPALIVE on some OS)</h3>
<p>Override <i>TCP_KEEPIDLE</i>(or <i>TCP_KEEPALIVE</i> on some OS) socket option (where supported by OS). The default value of -1 means to skip any overrides and leave it to OS default.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">-1,&gt;0</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (leave to OS default)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_TCP_KEEPALIVE_INTVL: Override TCP_KEEPINTVL socket option</h3>
<p>Override <i>TCP_KEEPINTVL</i> socket option(where supported by OS). The default value of -1 means to skip any overrides and leave it to OS default.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">-1,&gt;0</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (leave to OS default)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_TCP_MAXRT: Retrieve Max TCP Retransmit Timeout</h3>
<p>On OSes where it is supported, retrieves how long before an unacknowledged TCP retransmit times out. The system normally attempts many TCP retransmits following an exponential backoff strategy. This means that after a network outage, it may take a long time before the session can be re-established. Setting this option allows the timeout to happen at a shorter interval.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (leave to OS default)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_THREAD_SAFE: Retrieve socket thread safety</h3>
<p>The <i>ZMQ_THREAD_SAFE</i> option shall retrieve a boolean value indicating whether or not the socket is threadsafe. See <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) for which sockets are thread-safe.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_TOS: Retrieve the Type-of-Service socket override status</h3>
<p>Retrieve the IP_TOS option for the socket.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">&gt;0</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, only for connection-oriented transports</td> </tr>
</table>
 <h3>ZMQ_TYPE: Retrieve socket type</h3>
<p>The <i>ZMQ_TYPE</i> option shall retrieve the socket type for the specified <i>socket</i>. The socket type is specified at socket creation time and cannot be modified afterwards.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_ZAP_DOMAIN: Retrieve RFC 27 authentication domain</h3>
<p>The <i>ZMQ_ZAP_DOMAIN</i> option shall retrieve the last ZAP domain set for the socket. The returned value shall be a NULL-terminated string and MAY be empty. An empty string means that ZAP authentication is disabled. The returned size SHALL include the terminating null byte.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">not set</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_ZAP_ENFORCE_DOMAIN: Retrieve ZAP domain handling mode</h3>
<p>The <i>ZMQ_ZAP_ENFORCE_DOMAIN</i> option shall retrieve the flag that determines whether a ZAP domain is strictly required or not.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using ZAP</td> </tr>
</table>
 <h3>ZMQ_VMCI_BUFFER_SIZE: Retrieve buffer size of the VMCI socket</h3>
<p>The ZMQ_VMCI_BUFFER_SIZE option shall retrieve the size of the underlying buffer for the socket. Used during negotiation before the connection is established.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">uint64_t</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">65546</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using VMCI transport</td> </tr>
</table>
 <h3>ZMQ_VMCI_BUFFER_MIN_SIZE: Retrieve min buffer size of the VMCI socket</h3>
<p>The ZMQ_VMCI_BUFFER_MIN_SIZE option shall retrieve the min size of the underlying buffer for the socket. Used during negotiation before the connection is established.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">uint64_t</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">128</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using VMCI transport</td> </tr>
</table>
 <h3>ZMQ_VMCI_BUFFER_MAX_SIZE: Retrieve max buffer size of the VMCI socket</h3>
<p>The ZMQ_VMCI_BUFFER_MAX_SIZE option shall retrieve the max size of the underlying buffer for the socket. Used during negotiation before the connection is established.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">uint64_t</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">262144</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using VMCI transport</td> </tr>
</table>
 <h3>ZMQ_VMCI_CONNECT_TIMEOUT: Retrieve connection timeout of the VMCI socket</h3>
<p>The ZMQ_VMCI_CONNECT_TIMEOUT option shall retrieve connection timeout for the socket.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using VMCI transport</td> </tr>
</table>
 <h3>ZMQ_MULTICAST_LOOP: Retrieve multicast local loopback configuration</h3>
<p>Retrieve the current multicast loopback configuration. A value of 1 means that the multicast packets sent on this socket will be looped back to local listening interface.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_RADIO, when using UDP multicast transport</td> </tr>
</table>
 <h3>ZMQ_ROUTER_NOTIFY: Retrieve router socket notification settings</h3>
<p>Retrieve the current notification settings of a router socket. The returned value is a bitmask composed of ZMQ_NOTIFY_CONNECT and ZMQ_NOTIFY_DISCONNECT flags, meaning connect and disconnect notifications are enabled, respectively. A value of <i>0</i> means the notifications are off.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, ZMQ_NOTIFY_CONNECT, ZMQ_NOTIFY_DISCONNECT, ZMQ_NOTIFY_CONNECT | ZMQ_NOTIFY_DISCONNECT</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_ROUTER</td> </tr>
</table>
 <h3>ZMQ_IN_BATCH_SIZE: Maximal receive batch size</h3>
<p>Gets the maximal amount of messages that can be received in a single <i>recv</i> system call.</p>
<p>Cannot be zero.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">messages</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">8192</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using TCP, IPC, PGM or NORM transport.</td> </tr>
</table>
 <h3>ZMQ_OUT_BATCH_SIZE: Maximal send batch size</h3>
<p>Gets the maximal amount of messages that can be sent in a single <i>send</i> system call.</p>
<p>Cannot be zero.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">messages</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">8192</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using TCP, IPC, PGM or NORM transport.</td> </tr>
</table>
 <h3>ZMQ_TOPICS_COUNT: Number of topic subscriptions received</h3>
<p>Gets the number of topic (prefix) subscriptions either * received on a (X)PUB socket from all the connected (X)SUB sockets or * acknowledged on an (X)SUB socket from all the connected (X)PUB sockets</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_PUB, ZMQ_XPUB, ZMQ_SUB, ZMQ_XSUB</td> </tr>
</table>
 <h3>ZMQ_NORM_MODE: Retrieve NORM Sender Mode</h3>
<p>Gets the NORM sender mode to control the operation of the NORM transport. NORM supports fixed rate operation (0=<i>ZMQ_NORM_FIXED</i>), congestion control mode (1=<i>ZMQ_NORM_CC</i>), loss-tolerant congestion control (2=<i>ZMQ_NORM_CCL</i>), explicit congestion notification (ECN)-enabled congestion control (3=<i>ZMQ_NORM_CCE</i>), and ECN-only congestion control (4=<i>ZMQ_NORM_CCE_ECNONLY</i>). The default value is TCP-friendly congestion control mode. Fixed rate mode (using datarate set by <i>ZMQ_RATE</i>) offers better performance, but care must be taken to prevent data loss.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1, 2, 3, 4</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1 (<i>ZMQ_NORM_CC</i>)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_UNICAST_NACK: Retrieve NORM Unicast NACK mode</h3>
<p>Retrieves status of NORM unicast NACK mode setting for multicast receivers. If set, NORM receiver will send Negative ACKnowledgements (NACKs) back to the sender using unicast instead of multicast. NORM transport endpoints specifying a unicast address will use unicast NACKs by default (without setting <i>ZMQ_NORM_UNICAST_NACK</i>).</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_BUFFER_SIZE: Retrieve NORM buffer size</h3>
<p>Gets NORM buffer size for NORM transport sender, receiver, and stream.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">kilobytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">2048</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_SEGMENT_SIZE: Retrieve NORM segment size</h3>
<p>Gets NORM sender segment size, which is the maximum message payload size of individual NORM messages (ZMQ messages may be split over multiple NORM messages). Ideally, this value should fit within the system/network maximum transmission unit (MTU) after accounting for additional NORM message headers (up to 48 bytes).</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1400</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_BLOCK_SIZE: Retrieve NORM block size</h3>
<p>Gets NORM sender block size, which is the number of segments in a NORM FEC coding block. NORM repair operations take place at block boundaries. Maximum value is 255, but parity packets (<i>ZMQ_NORM_NUM_PARITY</i>) are limited to a value of (255 - <i>ZMQ_NORM_BLOCK_SIZE</i>). Minimum value is (<i>ZMQ_NORM_NUM_PARITY</i> + 1). Effective value may be different based on the settings of <i>ZMQ_NORM_NUM_PARITY</i> and <i>ZMQ_NORM_NUM_AUTOPARITY</i> if invalid settings are provided.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">&gt;0, ⟨255</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">16</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_NUM_PARITY: Retrieve NORM parity segment setting</h3>
<p>Gets the maximum number of NORM parity symbol segments that the sender is willing to calculate per FEC coding block for the purpose of reparing lost data. Maximum value is 255, but is further limited to a value of (255 - <i>ZMQ_NORM_BLOCK_SIZE</i>). Minimum value is <i>ZMQ_NORM_NUM_AUTOPARITY</i>. Effective value may be different based on the setting of <i>ZMQ_NORM_NUM_AUTOPARITY</i> if invalid settings are provided.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">&gt;0, &lt;255</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">4</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_NUM_AUTOPARITY: Retrieve proactive NORM parity segment setting</h3>
<p>Gets the number of NORM parity symbol segments that the sender will proactively send at the end of each FEC coding block. By default, no proactive parity segments will be sent; instead, parity segments will only be sent in response to repair requests (NACKs). Maximum value is 255, but is further limited to a maximum value of <i>ZMQ_NORM_NUM_PARITY</i>.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">&gt;=0, &lt;255</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_PUSH: Retrieve NORM push mode</h3>
<p>Gets status of NORM stream push mode, which alters the behavior of the sender when enqueueing new data. By default, NORM will stop accepting new messages while waiting for old data to be transmitted and/or repaired. Enabling push mode discards the oldest data (which may be pending repair or may never have been transmitted) in favor of accepting new data. This may be useful in cases where it is more important to quickly deliver new data instead of reliably delivering older data.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_getsockopt()</i> function shall return zero if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b></p>
<p>The requested option <i>option_name</i> is unknown, or the requested <i>option_len</i> or <i>option_value</i> is invalid, or the size of the buffer pointed to by <i>option_value</i>, as specified by <i>option_len</i>, is insufficient for storing the option value.</p>
<p><b>ETERM</b></p>
<p>The 0MQ <i>context</i> associated with the specified <i>socket</i> was terminated.</p>
<p><b>ENOTSOCK</b></p>
<p>The provided <i>socket</i> was invalid.</p>
<p><b>EINTR</b></p>
<p>The operation was interrupted by delivery of a signal.</p> <h2>EXAMPLE</h2>
<p><b>Retrieving the high water mark for outgoing messages</b>.</p>
 <pre>/* Retrieve high water mark into sndhwm */
int sndhwm;
size_t sndhwm_size = sizeof (sndhwm);
rc = zmq_getsockopt (socket, ZMQ_SNDHWM, &amp;sndhwm, &amp;sndhwm_size);
assert (rc == 0);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3) <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
