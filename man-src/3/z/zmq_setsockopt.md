---
title: "zmq_setsockopt(3)"
name: "zmq_setsockopt"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_setsockopt/"
description: "zmq_setsockopt – set 0MQ socket options"
---

<p>zmq_setsockopt – set 0MQ socket options</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_setsockopt (void *socket, int
    option_name, const void
    *option_value, size_t
    option_len);</code></pre><p>Caution: All options, with the exception of ZMQ_SUBSCRIBE, ZMQ_UNSUBSCRIBE, ZMQ_LINGER, ZMQ_ROUTER_HANDOVER, ZMQ_ROUTER_MANDATORY, ZMQ_PROBE_ROUTER, ZMQ_XPUB_VERBOSE, ZMQ_XPUB_VERBOSER, ZMQ_REQ_CORRELATE, ZMQ_REQ_RELAXED, ZMQ_SNDHWM and ZMQ_RCVHWM, only take effect for subsequent socket bind/connects.</p><p>Specifically, security options take effect for subsequent bind/connect calls, and can be changed at any time to affect subsequent binds and/or connects.</p><h2>DESCRIPTION</h2>
<p>The <i>zmq_setsockopt()</i> function shall set the option specified by the <i>option_name</i> argument to the value pointed to by the <i>option_value</i> argument for the 0MQ socket pointed to by the <i>socket</i> argument. The <i>option_len</i> argument is the size of the option value in bytes. For options taking a value of type &quot;character string&quot;, the provided byte data should either contain no zero bytes, or end in a single zero byte (terminating ASCII NUL character).</p>
<p>The following socket options can be set with the <i>zmq_setsockopt()</i> function:</p> <h3>ZMQ_AFFINITY: Set I/O thread affinity</h3>
<p>The <i>ZMQ_AFFINITY</i> option shall set the I/O thread affinity for newly created connections on the specified <i>socket</i>.</p>
<p>Affinity determines which threads from the 0MQ I/O thread pool associated with the socket’s <i>context</i> shall handle newly created connections. A value of zero specifies no affinity, meaning that work shall be distributed fairly among all 0MQ I/O threads in the thread pool. For non-zero values, the lowest bit corresponds to thread 1, second lowest bit to thread 2 and so on. For example, a value of 3 specifies that subsequent connections on <i>socket</i> shall be handled exclusively by I/O threads 1 and 2.</p>
<p>See also <b>zmq_init</b>(3) for details on allocating the number of I/O threads for a specific <i>context</i>.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">uint64_t</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A (bitmap)</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">N/A</td> </tr>
</table>
 <h3>ZMQ_BACKLOG: Set maximum length of the queue of outstanding connections</h3>
<p>The <i>ZMQ_BACKLOG</i> option shall set the maximum length of the queue of outstanding peer connections for the specified <i>socket</i>; this only applies to connection-oriented transports. For details refer to your operating system documentation for the <i>listen</i> function.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">connections</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">100</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, only for connection-oriented transports.</td> </tr>
</table>
 <h3>ZMQ_BINDTODEVICE: Set name of device to bind the socket to</h3>
<p>The <i>ZMQ_BINDTODEVICE</i> option binds this socket to a particular device, eg. an interface or VRF. If a socket is bound to an interface, only packets received from that particular interface are processed by the socket. If device is a VRF device, then subsequent binds/connects to that socket use addresses in the VRF routing table.</p>

<p><br/>
<b>Note</b></p><p>requires setting CAP_NET_RAW on the compiled program.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">not set</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or UDP transports.</td> </tr>
</table>
 <h3>ZMQ_BUSY_POLL: This removes delays caused by the interrupt and the resultant context switch.</h3>
<p>Busy polling helps reduce latency in the network receive path by allowing socket layer code to poll the receive queue of a network device, and disabling network interrupts. This removes delays caused by the interrupt and the resultant context switch. However, it also increases CPU utilization. Busy polling also prevents the CPU from sleeping, which can incur additional power consumption.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0,1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_CONNECT_RID: Assign the next outbound connection id</h3>
<p>This option name is now deprecated. Use ZMQ_CONNECT_ROUTING_ID instead. ZMQ_CONNECT_RID remains as an alias for now.</p> <h3>ZMQ_CONNECT_ROUTING_ID: Assign the next outbound routing id</h3>
<p>The <i>ZMQ_CONNECT_ROUTING_ID</i> option sets the peer id of the peer connected via the next zmq_connect() call, such that that connection is immediately ready for data transfer with the given routing id. This option applies only to the first subsequent call to zmq_connect(), zmq_connect() calls thereafter use the default connection behaviour.</p>
<p>Typical use is to set this socket option ahead of each zmq_connect() call. Each connection MUST be assigned a unique routing id. Assigning a routing id that is already in use is not allowed.</p>
<p>Useful when connecting ROUTER to ROUTER, or STREAM to STREAM, as it allows for immediate sending to peers. Outbound routing id framing requirements for ROUTER and STREAM sockets apply.</p>
<p>The routing id must be from 1 to 255 bytes long and MAY NOT start with a zero byte (such routing ids are reserved for internal use by the 0MQ infrastructure).</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">NULL</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_ROUTER, ZMQ_STREAM</td> </tr>
</table>
 <h3>ZMQ_CONFLATE: Keep only last message</h3>
<p>If set, a socket shall keep only one message in its inbound/outbound queue, this message being the last message received/the last message to be sent. Ignores <i>ZMQ_RCVHWM</i> and <i>ZMQ_SNDHWM</i> options. Does not support multi-part messages, in particular, only one part of it is kept in the socket internal queue.</p>

<p><br/>
<b>Note</b></p><p>If recv is not called on the inbound socket, the queue and memory will grow with each message received. Use <b><a href="/docs/linux/man/3-zmq_getsockopt/">zmq_getsockopt</a></b>(3) with ZMQ_EVENTS to trigger the conflation of the messages.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_PULL, ZMQ_PUSH, ZMQ_SUB, ZMQ_PUB, ZMQ_DEALER</td> </tr>
</table>
 <h3>ZMQ_CONNECT_TIMEOUT: Set connect() timeout</h3>
<p>Sets how long to wait before timing-out a connect() system call. The connect() system call normally takes a long time before it returns a time out error. Setting this option allows the library to time out the call at an earlier interval.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (disabled)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_CURVE_PUBLICKEY: Set CURVE public key</h3>
<p>Sets the socket’s long term public key. You must set this on CURVE client sockets, see <b><a href="/docs/linux/man/7-zmq_curve/">zmq_curve</a></b>(7). You can provide the key as 32 binary bytes, or as a 40-character string encoded in the Z85 encoding format and terminated in a null byte. The public key must always be used with the matching secret key. To generate a public/secret key pair, use <b><a href="/docs/linux/man/3-zmq_curve_keypair/">zmq_curve_keypair</a></b>(3). To derive the public key from a secret key, use <b>zmq_curve_public</b>(3).</p>

<p><br/>
<b>Note</b></p><p>an option value size of 40 is supported for backwards compatibility, though is deprecated.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data or Z85 text string</td> </tr> <tr> <td style="vertical-align: top;">Option value size</td> <td style="vertical-align: top;">32 or 41</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">NULL</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_CURVE_SECRETKEY: Set CURVE secret key</h3>
<p>Sets the socket’s long term secret key. You must set this on both CURVE client and server sockets, see <b><a href="/docs/linux/man/7-zmq_curve/">zmq_curve</a></b>(7). You can provide the key as 32 binary bytes, or as a 40-character string encoded in the Z85 encoding format and terminated in a null byte. To generate a public/secret key pair, use <b><a href="/docs/linux/man/3-zmq_curve_keypair/">zmq_curve_keypair</a></b>(3). To derive the public key from a secret key, use <b>zmq_curve_public</b>(3).</p>

<p><br/>
<b>Note</b></p><p>an option value size of 40 is supported for backwards compatibility, though is deprecated.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data or Z85 text string</td> </tr> <tr> <td style="vertical-align: top;">Option value size</td> <td style="vertical-align: top;">32 or 41</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">NULL</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_CURVE_SERVER: Set CURVE server role</h3>
<p>Defines whether the socket will act as server for CURVE security, see <b><a href="/docs/linux/man/7-zmq_curve/">zmq_curve</a></b>(7). A value of <i>1</i> means the socket will act as CURVE server. A value of <i>0</i> means the socket will not act as CURVE server, and its security role then depends on other option settings. Setting this to <i>0</i> shall reset the socket security to NULL. When you set this you must also set the server’s secret key using the ZMQ_CURVE_SECRETKEY option. A server socket does not need to know its own public key.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_CURVE_SERVERKEY: Set CURVE server key</h3>
<p>Sets the socket’s long term server key. You must set this on CURVE client sockets, see <b><a href="/docs/linux/man/7-zmq_curve/">zmq_curve</a></b>(7). You can provide the key as 32 binary bytes, or as a 40-character string encoded in the Z85 encoding format and terminated in a null byte. This key must have been generated together with the server’s secret key. To generate a public/secret key pair, use <b><a href="/docs/linux/man/3-zmq_curve_keypair/">zmq_curve_keypair</a></b>(3).</p>

<p><br/>
<b>Note</b></p><p>an option value size of 40 is supported for backwards compatibility, though is deprecated.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data or Z85 text string</td> </tr> <tr> <td style="vertical-align: top;">Option value size</td> <td style="vertical-align: top;">32 or 41</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">NULL</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_DISCONNECT_MSG: set a disconnect message that the socket will generate when accepted peer disconnect</h3>
<p>When set, the socket will generate a disconnect message when accepted peer has been disconnected. You may set this on ROUTER, SERVER and PEER sockets. The combination with ZMQ_HEARTBEAT_IVL is powerful and simplify protocols, when heartbeat recognize a connection drop it will generate a disconnect message that can match the protocol of the application.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">NULL</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_ROUTER, ZMQ_SERVER and ZMQ_PEER</td> </tr>
</table>
 <h3>ZMQ_HICCUP_MSG: set a hiccup message that the socket will generate when connected peer temporarily disconnect</h3>
<p>When set, the socket will generate a hiccup message when connect peer has been disconnected. You may set this on DEALER, CLIENT and PEER sockets. The combination with ZMQ_HEARTBEAT_IVL is powerful and simplify protocols, when heartbeat recognize a connection drop it will generate a hiccup message that can match the protocol of the application.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">NULL</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_DEALER, ZMQ_CLIENT and ZMQ_PEER</td> </tr>
</table>
 <h3>ZMQ_GSSAPI_PLAINTEXT: Disable GSSAPI encryption</h3>
<p>Defines whether communications on the socket will be encrypted, see <b>zmq_gssapi</b>(7). A value of <i>1</i> means that communications will be plaintext. A value of <i>0</i> means communications will be encrypted.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_GSSAPI_PRINCIPAL: Set name of GSSAPI principal</h3>
<p>Sets the name of the principal for whom GSSAPI credentials should be acquired.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">not set</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_GSSAPI_SERVER: Set GSSAPI server role</h3>
<p>Defines whether the socket will act as server for GSSAPI security, see <b>zmq_gssapi</b>(7). A value of <i>1</i> means the socket will act as GSSAPI server. A value of <i>0</i> means the socket will act as GSSAPI client.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_GSSAPI_SERVICE_PRINCIPAL: Set name of GSSAPI service principal</h3>
<p>Sets the name of the principal of the GSSAPI server to which a GSSAPI client intends to connect.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">not set</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_GSSAPI_SERVICE_PRINCIPAL_NAMETYPE: Set name type of service principal</h3>
<p>Sets the name type of the GSSAPI service principal. A value of <i>ZMQ_GSSAPI_NT_HOSTBASED</i> (0) means the name specified with <i>ZMQ_GSSAPI_SERVICE_PRINCIPAL</i> is interpreted as a host based name. A value of <i>ZMQ_GSSAPI_NT_USER_NAME</i> (1) means it is interpreted as a local user name. A value of <i>ZMQ_GSSAPI_NT_KRB5_PRINCIPAL</i> (2) means it is interpreted as an unparsed principal name string (valid only with the krb5 GSSAPI mechanism).</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1, 2</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (ZMQ_GSSAPI_NT_HOSTBASED)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or IPC transport</td> </tr>
</table>
 <h3>ZMQ_GSSAPI_PRINCIPAL_NAMETYPE: Set name type of principal</h3>
<p>Sets the name type of the GSSAPI principal. A value of <i>ZMQ_GSSAPI_NT_HOSTBASED</i> (0) means the name specified with <i>ZMQ_GSSAPI_PRINCIPAL</i> is interpreted as a host based name. A value of <i>ZMQ_GSSAPI_NT_USER_NAME</i> (1) means it is interpreted as a local user name. A value of <i>ZMQ_GSSAPI_NT_KRB5_PRINCIPAL</i> (2) means it is interpreted as an unparsed principal name string (valid only with the krb5 GSSAPI mechanism).</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1, 2</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (ZMQ_GSSAPI_NT_HOSTBASED)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP or IPC transport</td> </tr>
</table>
 <h3>ZMQ_HANDSHAKE_IVL: Set maximum handshake interval</h3>
<p>The <i>ZMQ_HANDSHAKE_IVL</i> option shall set the maximum handshake interval for the specified <i>socket</i>. Handshaking is the exchange of socket configuration information (socket type, routing id, security) that occurs when a connection is first opened, only for connection-oriented transports. If handshaking does not complete within the configured time, the connection shall be closed. The value 0 means no handshake time limit.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">30000</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all but ZMQ_STREAM, only for connection-oriented transports</td> </tr>
</table>
 <h3>ZMQ_HELLO_MSG: set an hello message that will be sent when a new peer connect</h3>
<p>When set, the socket will automatically send an hello message when a new connection is made or accepted. You may set this on DEALER, ROUTER, CLIENT, SERVER and PEER sockets. The combination with ZMQ_HEARTBEAT_IVL is powerful and simplify protocols, as now heartbeat and sending the hello message can be left out of protocols and be handled by zeromq.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">NULL</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_ROUTER, ZMQ_DEALER, ZMQ_CLIENT, ZMQ_SERVER and ZMQ_PEER</td> </tr>
</table>
 <h3>ZMQ_HEARTBEAT_IVL: Set interval between sending ZMTP heartbeats</h3>
<p>The <i>ZMQ_HEARTBEAT_IVL</i> option shall set the interval between sending ZMTP heartbeats for the specified <i>socket</i>. If this option is set and is greater than 0, then a <i>PING</i> ZMTP command will be sent every <i>ZMQ_HEARTBEAT_IVL</i> milliseconds.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using connection-oriented transports</td> </tr>
</table>
 <h3>ZMQ_HEARTBEAT_TIMEOUT: Set timeout for ZMTP heartbeats</h3>
<p>The <i>ZMQ_HEARTBEAT_TIMEOUT</i> option shall set how long to wait before timing-out a connection after sending a <i>PING</i> ZMTP command and not receiving any traffic. This option is only valid if <i>ZMQ_HEARTBEAT_IVL</i> is also set, and is greater than 0. The connection will time out if there is no traffic received after sending the <i>PING</i> command, but the received traffic does not have to be a <i>PONG</i> command - any received traffic will cancel the timeout.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 normally, ZMQ_HEARTBEAT_IVL if it is set</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using connection-oriented transports</td> </tr>
</table>
 <h3>ZMQ_HEARTBEAT_TTL: Set the TTL value for ZMTP heartbeats</h3>
<p>The <i>ZMQ_HEARTBEAT_TTL</i> option shall set the timeout on the remote peer for ZMTP heartbeats. If this option is greater than 0, the remote side shall time out the connection if it does not receive any more traffic within the TTL period. This option does not have any effect if <i>ZMQ_HEARTBEAT_IVL</i> is not set or is 0. Internally, this value is rounded down to the nearest decisecond, any value less than 100 will have no effect.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Maximum value</td> <td style="vertical-align: top;">6553599 (which is 2^16-1 deciseconds)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using connection-oriented transports</td> </tr>
</table>
 <h3>ZMQ_IDENTITY: Set socket identity</h3>
<p>This option name is now deprecated. Use ZMQ_ROUTING_ID instead. ZMQ_IDENTITY remains as an alias for now.</p> <h3>ZMQ_IMMEDIATE: Queue messages only to completed connections</h3>
<p>By default queues will fill on outgoing connections even if the connection has not completed. This can lead to &quot;lost&quot; messages on sockets with round-robin routing (REQ, PUSH, DEALER). If this option is set to 1, messages shall be queued only to completed connections. This will cause the socket to block if there are no other connections, but will prevent queues from filling on pipes awaiting connection.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, only for connection-oriented transports.</td> </tr>
</table>
 <h3>ZMQ_INVERT_MATCHING: Invert message filtering</h3>
<p>Reverses the filtering behavior of PUB-SUB sockets, when set to 1.</p>
<p>On <i>PUB</i> and <i>XPUB</i> sockets, this causes messages to be sent to all connected sockets <i>except</i> those subscribed to a prefix that matches the message. On <i>SUB</i> sockets, this causes only incoming messages that do <i>not</i> match any of the socket’s subscriptions to be received by the user.</p>
<p>Whenever <i>ZMQ_INVERT_MATCHING</i> is set to 1 on a <i>PUB</i> socket, all <i>SUB</i> sockets connecting to it must also have the option set to 1. Failure to do so will have the <i>SUB</i> sockets reject everything the <i>PUB</i> socket sends them. <i>XSUB</i> sockets do not need to do this because they do not filter incoming messages.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0,1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_PUB, ZMQ_XPUB, ZMQ_SUB</td> </tr>
</table>
 <h3>ZMQ_IPV6: Enable IPv6 on socket</h3>
<p>Set the IPv6 option for the socket. A value of 1 means IPv6 is enabled on the socket, while 0 means the socket will use only IPv4. When IPv6 is enabled the socket will connect to, or accept connections from, both IPv4 and IPv6 hosts.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_LINGER: Set linger period for socket shutdown</h3>
<p>The <i>ZMQ_LINGER</i> option shall set the linger period for the specified <i>socket</i>. The linger period determines how long pending messages which have yet to be sent to a peer shall linger in memory after a socket is disconnected with <b><a href="/docs/linux/man/3-zmq_disconnect/">zmq_disconnect</a></b>(3) or closed with <b><a href="/docs/linux/man/3-zmq_close/">zmq_close</a></b>(3), and further affects the termination of the socket’s context with <b><a href="/docs/linux/man/3-zmq_ctx_term/">zmq_ctx_term</a></b>(3). The following outlines the different behaviours:</p>

<p>•A value of <i>-1</i> specifies an infinite linger period. Pending messages shall not be discarded after a call to <i>zmq_disconnect()</i> or <i>zmq_close()</i>; attempting to terminate the socket’s context with <i>zmq_ctx_term()</i> shall block until all pending messages have been sent to a peer.</p>

<p>•The value of <i>0</i> specifies no linger period. Pending messages shall be discarded immediately after a call to <i>zmq_disconnect()</i> or <i>zmq_close()</i>.</p>

<p>•Positive values specify an upper bound for the linger period in milliseconds. Pending messages shall not be discarded after a call to <i>zmq_disconnect()</i> or <i>zmq_close()</i>; attempting to terminate the socket’s context with <i>zmq_ctx_term()</i> shall block until either all pending messages have been sent to a peer, or the linger period expires, after which any pending messages shall be discarded.</p><table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (infinite)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_MAXMSGSIZE: Maximum acceptable inbound message size</h3>
<p>Limits the size of the inbound message. If a peer sends a message larger than ZMQ_MAXMSGSIZE it is disconnected. Value of -1 means <i>no limit</i>.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int64_t</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_METADATA: Add application metadata properties to a socket</h3>
<p>The <i>ZMQ_METADATA</i> option shall add application metadata to the specified <i>socket</i>, the metadata is exchanged with peers during connection setup. A metadata property is specified as a string, delimited by a colon, starting with the metadata <i>property</i> followed by the metadata value, for example &quot;X-key:value&quot;. <i>Property</i> names are restricted to maximum 255 characters and must be prefixed by &quot;X-&quot;. Multiple application metadata properties can be added to a socket by executing zmq_setsockopt() multiple times. As the argument is a null-terminated string, binary data must be encoded before it is added e.g. using Z85 (<b><a href="/docs/linux/man/3-zmq_z85_encode/">zmq_z85_encode</a></b>(3)).</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">not set</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_MULTICAST_HOPS: Maximum network hops for multicast packets</h3>
<p>Sets the time-to-live field in every multicast packet sent from this socket. The default is 1 which means that the multicast packets don’t leave the local network.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">network hops</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using multicast transports</td> </tr>
</table>
 <h3>ZMQ_MULTICAST_MAXTPDU: Maximum transport data unit size for multicast packets</h3>
<p>Sets the maximum transport data unit size used for outbound multicast packets.</p>
<p>This must be set at or below the minimum Maximum Transmission Unit (MTU) for all network paths over which multicast reception is required.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1500</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using multicast transports</td> </tr>
</table>
 <h3>ZMQ_PLAIN_PASSWORD: Set PLAIN security password</h3>
<p>Sets the password for outgoing connections over TCP or IPC. If you set this to a non-null value, the security mechanism used for connections shall be PLAIN, see <b><a href="/docs/linux/man/7-zmq_plain/">zmq_plain</a></b>(7). If you set this to a null value, the security mechanism used for connections shall be NULL, see <b>zmq_null</b>(3).</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">not set</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_PLAIN_SERVER: Set PLAIN server role</h3>
<p>Defines whether the socket will act as server for PLAIN security, see <b><a href="/docs/linux/man/7-zmq_plain/">zmq_plain</a></b>(7). A value of <i>1</i> means the socket will act as PLAIN server. A value of <i>0</i> means the socket will not act as PLAIN server, and its security role then depends on other option settings. Setting this to <i>0</i> shall reset the socket security to NULL.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_PLAIN_USERNAME: Set PLAIN security username</h3>
<p>Sets the username for outgoing connections over TCP or IPC. If you set this to a non-null value, the security mechanism used for connections shall be PLAIN, see <b><a href="/docs/linux/man/7-zmq_plain/">zmq_plain</a></b>(7). If you set this to a null value, the security mechanism used for connections shall be NULL, see <b>zmq_null</b>(3).</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">not set</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_USE_FD: Set the pre-allocated socket file descriptor</h3>
<p>When set to a positive integer value before zmq_bind is called on the socket, the socket shall use the corresponding file descriptor for connections over TCP or IPC instead of allocating a new file descriptor. Useful for writing systemd socket activated services. If set to -1 (default), a new file descriptor will be allocated instead (default behaviour).</p>

<p><br/>
<b>Note</b></p><p>if set after calling zmq_bind, this option shall have no effect. NOTE: the file descriptor passed through MUST have been ran through the &quot;bind&quot; and &quot;listen&quot; system calls beforehand. Also, socket option that would normally be passed through zmq_setsockopt like TCP buffers length, IP_TOS or SO_REUSEADDR MUST be set beforehand by the caller, as they must be set before the socket is bound.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">file descriptor</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all bound sockets, when using IPC or TCP transport</td> </tr>
</table>
 <h3>ZMQ_PRIORITY: Set the Priority on socket</h3>
<p>Sets the protocol-defined priority for all packets to be sent on this socket, where supported by the OS. In Linux, values greater than 6 require admin capability (CAP_NET_ADMIN)</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">&gt;0</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, only for connection-oriented transports</td> </tr>
</table>
 <h3>ZMQ_PROBE_ROUTER: bootstrap connections to ROUTER sockets</h3>
<p>When set to 1, the socket will automatically send an empty message when a new connection is made or accepted. You may set this on REQ, DEALER, or ROUTER sockets connected to a ROUTER socket. The application must filter such empty messages. The ZMQ_PROBE_ROUTER option in effect provides the ROUTER application with an event signaling the arrival of a new peer.</p>

<p><br/>
<b>Note</b></p><p>do not set this option on a socket that talks to any other socket types: the results are undefined.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_ROUTER, ZMQ_DEALER, ZMQ_REQ</td> </tr>
</table>
 <h3>ZMQ_RATE: Set multicast data rate</h3>
<p>The <i>ZMQ_RATE</i> option shall set the maximum send or receive data rate for multicast transports such as <b><a href="/docs/linux/man/7-zmq_pgm/">zmq_pgm</a></b>(7) using the specified <i>socket</i>.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">kilobits per second</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">100</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using multicast transports</td> </tr>
</table>
 <h3>ZMQ_RCVBUF: Set kernel receive buffer size</h3>
<p>The <i>ZMQ_RCVBUF</i> option shall set the underlying kernel receive buffer size for the <i>socket</i> to the specified size in bytes. A value of -1 means leave the OS default unchanged. For details refer to your operating system documentation for the <i>SO_RCVBUF</i> socket option.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_RCVHWM: Set high water mark for inbound messages</h3>
<p>The <i>ZMQ_RCVHWM</i> option shall set the high water mark for inbound messages on the specified <i>socket</i>. The high water mark is a hard limit on the maximum number of outstanding messages 0MQ shall queue in memory for any single peer that the specified <i>socket</i> is communicating with. A value of zero means no limit.</p>
<p>If this limit has been reached the socket shall enter an exceptional state and depending on the socket type, 0MQ shall take appropriate action such as blocking or dropping sent messages. Refer to the individual socket descriptions in <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) for details on the exact action taken for each socket type.</p>

<p><br/>
<b>Note</b></p><p>0MQ does not guarantee that the socket will be able to queue as many as ZMQ_RCVHWM messages, and the actual limit may be lower or higher, depending on socket transport. A notable example is for sockets using TCP transport; see <b><a href="/docs/linux/man/7-zmq_tcp/">zmq_tcp</a></b>(7).</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">messages</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1000</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_RCVTIMEO: Maximum time before a recv operation returns with EAGAIN</h3>
<p>Sets the timeout for receive operation on the socket. If the value is 0, <i><a href="/docs/linux/man/3-zmq_recv/">zmq_recv</a>(3)</i> will return immediately, with a EAGAIN error if there is no message to receive. If the value is -1, it will block until a message is available. For all other values, it will wait for a message for that amount of time before returning with an EAGAIN error.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (infinite)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_RECONNECT_IVL: Set reconnection interval</h3>
<p>The <i>ZMQ_RECONNECT_IVL</i> option shall set the initial reconnection interval for the specified <i>socket</i>. The reconnection interval is the period 0MQ shall wait between attempts to reconnect disconnected peers when using connection-oriented transports. The value -1 means no reconnection.</p>

<p><br/>
<b>Note</b></p><p>The reconnection interval may be randomized by 0MQ to prevent reconnection storms in topologies with a large number of peers per socket.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">100</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, only for connection-oriented transports</td> </tr>
</table>
 <h3>ZMQ_RECONNECT_IVL_MAX: Set max reconnection interval</h3>
<p>The <i>ZMQ_RECONNECT_IVL_MAX</i> option shall set the max reconnection interval for the specified <i>socket</i>. 0MQ shall wait at most the configured interval between reconnection attempts. The interval grows exponentionally (i.e.: it is doubled) with each attempt until it reaches ZMQ_RECONNECT_IVL_MAX. Default value means that the reconnect interval is based exclusively on ZMQ_RECONNECT_IVL and no exponential backoff is performed.</p>

<p><br/>
<b>Note</b></p><p>Value has to be greater or equal than ZMQ_RECONNECT_IVL, or else it will be ignored.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (ZMQ_RECONNECT_IVL will be used)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, only for connection-oriented transports</td> </tr>
</table>
 <h3>ZMQ_RECONNECT_STOP: Set condition where reconnection will stop</h3>
<p>The <i>ZMQ_RECONNECT_STOP</i> option shall set the conditions under which automatic reconnection will stop. This can be useful when a process binds to a wild-card port, where the OS supplies an ephemeral port.</p>
<p>The <i>ZMQ_RECONNECT_STOP_CONN_REFUSED</i> option will stop reconnection when 0MQ receives the ECONNREFUSED return code from the connect. This indicates that there is no code bound to the specified endpoint.</p>
<p>The <i>ZMQ_RECONNECT_STOP_HANDSHAKE_FAILED</i> option will stop reconnection if the 0MQ handshake fails. This can be used to detect and/or prevent errant connection attempts to non-0MQ sockets. Note that when specifying this option you may also want to set ZMQ_HANDSHAKE_IVL — the default handshake interval is 30000 (30 seconds), which is typically too large.</p>
<p>The <i>ZMQ_RECONNECT_STOP_AFTER_DISCONNECT</i> option will stop reconnection when zmq_disconnect() has been called. This can be useful when the user’s request failed (server not ready), as the socket does not need to continue to reconnect after user disconnect actively.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, ZMQ_RECONNECT_STOP_CONN_REFUSED, ZMQ_RECONNECT_STOP_HANDSHAKE_FAILED, ZMQ_RECONNECT_STOP_CONN_REFUSED | ZMQ_RECONNECT_STOP_HANDSHAKE_FAILED</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, only for connection-oriented transports (ZMQ_HANDSHAKE_IVL is not applicable for ZMQ_STREAM sockets)</td> </tr>
</table>
 <h3>ZMQ_RECOVERY_IVL: Set multicast recovery interval</h3>
<p>The <i>ZMQ_RECOVERY_IVL</i> option shall set the recovery interval for multicast transports using the specified <i>socket</i>. The recovery interval determines the maximum time in milliseconds that a receiver can be absent from a multicast group before unrecoverable data loss will occur.</p>

<p><br/>
<b>Caution</b></p><p>Exercise care when setting large recovery intervals as the data needed for recovery will be held in memory. For example, a 1 minute recovery interval at a data rate of 1Gbps requires a 7GB in-memory buffer.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">10000</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using multicast transports</td> </tr>
</table>
 <h3>ZMQ_REQ_CORRELATE: match replies with requests</h3>
<p>The default behaviour of REQ sockets is to rely on the ordering of messages to match requests and responses and that is usually sufficient. When this option is set to 1, the REQ socket will prefix outgoing messages with an extra frame containing a request id. That means the full message is (request id, 0, user frames...). The REQ socket will discard all incoming messages that don’t begin with these two frames.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_REQ</td> </tr>
</table>
 <h3>ZMQ_REQ_RELAXED: relax strict alternation between request and reply</h3>
<p>By default, a REQ socket does not allow initiating a new request with <i><a href="/docs/linux/man/3-zmq_send/">zmq_send</a>(3)</i> until the reply to the previous one has been received. When set to 1, sending another message is allowed and previous replies will be discarded if any. The request-reply state machine is reset and a new request is sent to the next available peer.</p>
<p>If set to 1, also enable ZMQ_REQ_CORRELATE to ensure correct matching of requests and replies. Otherwise a late reply to an aborted request can be reported as the reply to the superseding request.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_REQ</td> </tr>
</table>
 <h3>ZMQ_ROUTER_HANDOVER: handle duplicate client routing ids on ROUTER sockets</h3>
<p>If two clients use the same routing id when connecting to a ROUTER, the results shall depend on the ZMQ_ROUTER_HANDOVER option setting. If that is not set (or set to the default of zero), the ROUTER socket shall reject clients trying to connect with an already-used routing id. If that option is set to 1, the ROUTER socket shall hand-over the connection to the new client and disconnect the existing one.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_ROUTER</td> </tr>
</table>
 <h3>ZMQ_ROUTER_MANDATORY: accept only routable messages on ROUTER sockets</h3>
<p>Sets the ROUTER socket behaviour when an unroutable message is encountered. A value of 0 is the default and discards the message silently when it cannot be routed or the peers SNDHWM is reached. A value of 1 returns an <i>EHOSTUNREACH</i> error code if the message cannot be routed or <i>EAGAIN</i> error code if the SNDHWM is reached and ZMQ_DONTWAIT was used. Without ZMQ_DONTWAIT it will block until the SNDTIMEO is reached or a spot in the send queue opens up.</p>
<p>When ZMQ_ROUTER_MANDATORY is set to 1, <i>ZMQ_POLLOUT</i> events will be generated if one or more messages can be sent to at least one of the peers. If ZMQ_ROUTER_MANDATORY is set to 0, the socket will generate a <i>ZMQ_POLLOUT</i> event on every call to <i>zmq_poll</i> resp. <i>zmq_poller_wait_all</i>.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_ROUTER</td> </tr>
</table>
 <h3>ZMQ_ROUTER_RAW: switch ROUTER socket to raw mode</h3>
<p>Sets the raw mode on the ROUTER, when set to 1. When the ROUTER socket is in raw mode, and when using the tcp:// transport, it will read and write TCP data without 0MQ framing. This lets 0MQ applications talk to non-0MQ applications. When using raw mode, you cannot set explicit identities, and the ZMQ_SNDMORE flag is ignored when sending data messages. In raw mode you can close a specific connection by sending it a zero-length message (following the routing id frame).</p>

<p><br/>
<b>Note</b></p><p>This option is deprecated, please use ZMQ_STREAM sockets instead.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_ROUTER</td> </tr>
</table>
 <h3>ZMQ_ROUTING_ID: Set socket routing id</h3>
<p>The <i>ZMQ_ROUTING_ID</i> option shall set the routing id of the specified <i>socket</i> when connecting to a ROUTER socket.</p>
<p>A routing id must be at least one byte and at most 255 bytes long. Identities starting with a zero byte are reserved for use by the 0MQ infrastructure.</p>
<p>If two clients use the same routing id when connecting to a ROUTER, the results shall depend on the ZMQ_ROUTER_HANDOVER option setting. If that is not set (or set to the default of zero), the ROUTER socket shall reject clients trying to connect with an already-used routing id. If that option is set to 1, the ROUTER socket shall hand-over the connection to the new client and disconnect the existing one.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">NULL</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_REQ, ZMQ_REP, ZMQ_ROUTER, ZMQ_DEALER.</td> </tr>
</table>
 <h3>ZMQ_SNDBUF: Set kernel transmit buffer size</h3>
<p>The <i>ZMQ_SNDBUF</i> option shall set the underlying kernel transmit buffer size for the <i>socket</i> to the specified size in bytes. A value of -1 means leave the OS default unchanged. For details please refer to your operating system documentation for the <i>SO_SNDBUF</i> socket option.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_SNDHWM: Set high water mark for outbound messages</h3>
<p>The <i>ZMQ_SNDHWM</i> option shall set the high water mark for outbound messages on the specified <i>socket</i>. The high water mark is a hard limit on the maximum number of outstanding messages 0MQ shall queue in memory for any single peer that the specified <i>socket</i> is communicating with. A value of zero means no limit.</p>
<p>If this limit has been reached the socket shall enter an exceptional state and depending on the socket type, 0MQ shall take appropriate action such as blocking or dropping sent messages. Refer to the individual socket descriptions in <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) for details on the exact action taken for each socket type.</p>

<p><br/>
<b>Note</b></p><p>0MQ does not guarantee that the socket will accept as many as ZMQ_SNDHWM messages, and the actual limit may be as much as 90% lower depending on the flow of messages on the socket. The socket may even be able to accept more messages than the ZMQ_SNDHWM threshold; a notable example is for sockets using TCP transport; see <b><a href="/docs/linux/man/7-zmq_tcp/">zmq_tcp</a></b>(7).</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">messages</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1000</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_SNDTIMEO: Maximum time before a send operation returns with EAGAIN</h3>
<p>Sets the timeout for send operation on the socket. If the value is 0, <i><a href="/docs/linux/man/3-zmq_send/">zmq_send</a>(3)</i> will return immediately, with a EAGAIN error if the message cannot be sent. If the value is -1, it will block until the message is sent. For all other values, it will try to send the message for that amount of time before returning with an EAGAIN error.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (infinite)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all</td> </tr>
</table>
 <h3>ZMQ_SOCKS_PROXY: Set SOCKS5 proxy address</h3>
<p>Sets the SOCKS5 proxy address that shall be used by the socket for the TCP connection(s). Supported authentication methods are: no authentication or basic authentication when setup with ZMQ_SOCKS_USERNAME. If the endpoints are domain names instead of addresses they shall not be resolved and they shall be forwarded unchanged to the SOCKS proxy service in the client connection request message (address type 0x03 domain name).</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">not set</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_SOCKS_USERNAME: Set SOCKS username and select basic authentication</h3>
<p>Sets the username for authenticated connection to the SOCKS5 proxy. If you set this to a non-null and non-empty value, the authentication method used for the SOCKS5 connection shall be basic authentication. In this case, use ZMQ_SOCKS_PASSWORD option in order to set the password. If you set this to a null value or empty value, the authentication method shall be no authentication, the default.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">not set</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_SOCKS_PASSWORD: Set SOCKS basic authentication password</h3>
<p>Sets the password for authenticating to the SOCKS5 proxy server. This is used only when the SOCKS5 authentication method has been set to basic authentication through the ZMQ_SOCKS_USERNAME option. Setting this to a null value (the default) is equivalent to an empty password string.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">not set</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_STREAM_NOTIFY: send connect and disconnect notifications</h3>
<p>Enables connect and disconnect notifications on a STREAM socket, when set to 1. When notifications are enabled, the socket delivers a zero-length message when a peer connects or disconnects.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_STREAM</td> </tr>
</table>
 <h3>ZMQ_SUBSCRIBE: Establish message filter</h3>
<p>The <i>ZMQ_SUBSCRIBE</i> option shall establish a new message filter on a <i>ZMQ_SUB</i> socket. Newly created <i>ZMQ_SUB</i> sockets shall filter out all incoming messages, therefore you should call this option to establish an initial message filter.</p>
<p>An empty <i>option_value</i> of length zero shall subscribe to all incoming messages. A non-empty <i>option_value</i> shall subscribe to all messages beginning with the specified prefix. Multiple filters may be attached to a single <i>ZMQ_SUB</i> socket, in which case a message shall be accepted if it matches at least one filter.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_SUB</td> </tr>
</table>
 <h3>ZMQ_TCP_KEEPALIVE: Override SO_KEEPALIVE socket option</h3>
<p>Override <i>SO_KEEPALIVE</i> socket option (where supported by OS). The default value of -1 means to skip any overrides and leave it to OS default.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">-1,0,1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (leave to OS default)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_TCP_KEEPALIVE_CNT: Override TCP_KEEPCNT socket option</h3>
<p>Override <i>TCP_KEEPCNT</i> socket option (where supported by OS). The default value of -1 means to skip any overrides and leave it to OS default.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">-1,&gt;0</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (leave to OS default)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_TCP_KEEPALIVE_IDLE: Override TCP_KEEPIDLE (or TCP_KEEPALIVE on some OS)</h3>
<p>Override <i>TCP_KEEPIDLE</i> (or <i>TCP_KEEPALIVE</i> on some OS) socket option (where supported by OS). The default value of -1 means to skip any overrides and leave it to OS default.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">-1,&gt;0</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (leave to OS default)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_TCP_KEEPALIVE_INTVL: Override TCP_KEEPINTVL socket option</h3>
<p>Override <i>TCP_KEEPINTVL</i> socket option(where supported by OS). The default value of -1 means to skip any overrides and leave it to OS default.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">-1,&gt;0</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1 (leave to OS default)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_TCP_MAXRT: Set TCP Maximum Retransmit Timeout</h3>
<p>On OSes where it is supported, sets how long before an unacknowledged TCP retransmit times out. The system normally attempts many TCP retransmits following an exponential backoff strategy. This means that after a network outage, it may take a long time before the session can be re-established. Setting this option allows the timeout to happen at a shorter interval.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (leave to OS default)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_TOS: Set the Type-of-Service on socket</h3>
<p>Sets the ToS fields (Differentiated services (DS) and Explicit Congestion Notification (ECN) field of the IP header. The ToS field is typically used to specify a packets priority. The availability of this option is dependent on intermediate network equipment that inspect the ToS field and provide a path for low-delay, high-throughput, highly-reliable service, etc.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">&gt;0</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, only for connection-oriented transports</td> </tr>
</table>
 <h3>ZMQ_UNSUBSCRIBE: Remove message filter</h3>
<p>The <i>ZMQ_UNSUBSCRIBE</i> option shall remove an existing message filter on a <i>ZMQ_SUB</i> socket. The filter specified must match an existing filter previously established with the <i>ZMQ_SUBSCRIBE</i> option. If the socket has several instances of the same filter attached the <i>ZMQ_UNSUBSCRIBE</i> option shall remove only one instance, leaving the rest in place and functional.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_SUB</td> </tr>
</table>
 <h3>ZMQ_XPUB_VERBOSE: pass duplicate subscribe messages on XPUB socket</h3>
<p>Sets the <i>XPUB</i> socket behaviour on new duplicated subscriptions. If enabled, the socket passes all subscribe messages to the caller. If disabled, only the first subscription to each filter will be passed. The default is 0 (disabled).</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_XPUB</td> </tr>
</table>
 <h3>ZMQ_XPUB_VERBOSER: pass duplicate subscribe and unsubscribe messages on XPUB socket</h3>
<p>Sets the <i>XPUB</i> socket behaviour on new duplicated subscriptions and unsubscriptions. If enabled, the socket passes all subscribe and unsubscribe messages to the caller. If disabled, only the first subscription to each filter and the last unsubscription from each filter will be passed. The default is 0 (disabled).</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_XPUB</td> </tr>
</table>
 <h3>ZMQ_XPUB_MANUAL: change the subscription handling to manual</h3>
<p>Sets the <i>XPUB</i> socket subscription handling mode manual/automatic. A value of <i>0</i> is the default and subscription requests will be handled automatically. A value of <i>1</i> will change the subscription requests handling to manual, with manual mode subscription requests are not added to the subscription list. To add subscription the user need to call setsockopt with ZMQ_SUBSCRIBE on XPUB socket.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_XPUB</td> </tr>
</table>
 <h3>ZMQ_XPUB_MANUAL_LAST_VALUE: change the subscription handling to manual</h3>
<p>This option is similar to ZMQ_XPUB_MANUAL. The difference is that ZMQ_XPUB_MANUAL_LAST_VALUE changes the <i>XPUB</i> socket behaviour to send the first message to the last subscriber after the socket receives a subscription and call setsockopt with ZMQ_SUBSCRIBE on <i>XPUB</i> socket. This prevents duplicated messages when using last value caching(LVC).</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_XPUB</td> </tr>
</table>
 <h3>ZMQ_XPUB_NODROP: do not silently drop messages if SENDHWM is reached</h3>
<p>Sets the <i>XPUB</i> socket behaviour to return error EAGAIN if SENDHWM is reached and the message could not be send.</p>
<p>A value of 0 is the default and drops the message silently when the peers SNDHWM is reached. A value of 1 returns an <i>EAGAIN</i> error code if the SNDHWM is reached and ZMQ_DONTWAIT was used.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_XPUB, ZMQ_PUB</td> </tr>
</table>
 <h3>ZMQ_XPUB_WELCOME_MSG: set welcome message that will be received by subscriber when connecting</h3>
<p>Sets a welcome message the will be received by subscriber when connecting. Subscriber must subscribe to the Welcome message before connecting. Welcome message will also be sent on reconnecting. For welcome message to work well user must poll on incoming subscription messages on the XPUB socket and handle them.</p>
<p>Use NULL and length of zero to disable welcome message.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">NULL</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_XPUB</td> </tr>
</table>
 <h3>ZMQ_XSUB_VERBOSE_UNSUBSCRIBE: pass duplicate unsubscribe messages on XSUB socket</h3>
<p>Sets the <i>XSUB</i> socket behaviour on duplicated unsubscriptions. If enabled, the socket passes all unsubscribe messages to the caller. If disabled, only the last unsubscription from each filter will be passed. The default is 0 (disabled).</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_XSUB</td> </tr>
</table>
 <h3>ZMQ_ONLY_FIRST_SUBSCRIBE: Process only first subscribe/unsubscribe in a multipart message</h3>
<p>If set, only the first part of the multipart message is processed as a subscribe/unsubscribe message. The rest are forwarded as user data regardless of message contents.</p>
<p>It not set (default), subscribe/unsubscribe messages in a multipart message are processed as such regardless of their number and order.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_XSUB, ZMQ_XPUB</td> </tr>
</table>
 <h3>ZMQ_ZAP_DOMAIN: Set RFC 27 authentication domain</h3>
<p>Sets the domain for ZAP (ZMQ RFC 27) authentication. A ZAP domain must be specified to enable authentication. When the ZAP domain is empty, which is the default, ZAP authentication is disabled. This is not compatible with previous versions of libzmq, so it can be controlled by ZMQ_ZAP_ENFORCE_DOMAIN which for now is disabled by default. See <b>http://rfc.zeromq.org/spec:27</b> for more details.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">character string</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">empty</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transport</td> </tr>
</table>
 <h3>ZMQ_ZAP_ENFORCE_DOMAIN: Set ZAP domain handling to strictly adhere the RFC</h3>
<p>The ZAP (ZMQ RFC 27) authentication protocol specifies that a domain must always be set. Older versions of libzmq did not follow the spec and allowed an empty domain to be set. This option can be used to enabled or disable the stricter, backward incompatible behaviour. For now it is disabled by default, but in a future version it will be enabled by default.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using ZAP</td> </tr>
</table>
 <h3>ZMQ_TCP_ACCEPT_FILTER: Assign filters to allow new TCP connections</h3>
<p>Assign an arbitrary number of filters that will be applied for each new TCP transport connection on a listening socket. If no filters are applied, then the TCP transport allows connections from any IP address. If at least one filter is applied then new connection source ip should be matched. To clear all filters call zmq_setsockopt(socket, ZMQ_TCP_ACCEPT_FILTER, NULL, 0). Filter is a null-terminated string with ipv6 or ipv4 CIDR.</p>

<p><br/>
<b>Note</b></p><p>This option is deprecated, please use authentication via the ZAP API and IP address allowing / blocking.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">binary data</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">no filters (allow from all)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all listening sockets, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_IPC_FILTER_GID: Assign group ID filters to allow new IPC connections</h3>
<p>Assign an arbitrary number of filters that will be applied for each new IPC transport connection on a listening socket. If no IPC filters are applied, then the IPC transport allows connections from any process. If at least one UID, GID, or PID filter is applied then new connection credentials should be matched. To clear all GID filters call zmq_setsockopt(socket, ZMQ_IPC_FILTER_GID, NULL, 0).</p>

<p><br/>
<b>Note</b></p><p>GID filters are only available on platforms supporting SO_PEERCRED or LOCAL_PEERCRED socket options (currently only Linux and later versions of OS X).</p>
 
<p><br/>
<b>Note</b></p><p>This option is deprecated, please use authentication via the ZAP API and IPC allowing / blocking.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">gid_t</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">no filters (allow from all)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all listening sockets, when using IPC transports.</td> </tr>
</table>
 <h3>ZMQ_IPC_FILTER_PID: Assign process ID filters to allow new IPC connections</h3>
<p>Assign an arbitrary number of filters that will be applied for each new IPC transport connection on a listening socket. If no IPC filters are applied, then the IPC transport allows connections from any process. If at least one UID, GID, or PID filter is applied then new connection credentials should be matched. To clear all PID filters call zmq_setsockopt(socket, ZMQ_IPC_FILTER_PID, NULL, 0).</p>

<p><br/>
<b>Note</b></p><p>PID filters are only available on platforms supporting the SO_PEERCRED socket option (currently only Linux).</p>
 
<p><br/>
<b>Note</b></p><p>This option is deprecated, please use authentication via the ZAP API and IPC allowing / blocking.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">pid_t</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">no filters (allow from all)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all listening sockets, when using IPC transports.</td> </tr>
</table>
 <h3>ZMQ_IPC_FILTER_UID: Assign user ID filters to allow new IPC connections</h3>
<p>Assign an arbitrary number of filters that will be applied for each new IPC transport connection on a listening socket. If no IPC filters are applied, then the IPC transport allows connections from any process. If at least one UID, GID, or PID filter is applied then new connection credentials should be matched. To clear all UID filters call zmq_setsockopt(socket, ZMQ_IPC_FILTER_UID, NULL, 0).</p>

<p><br/>
<b>Note</b></p><p>UID filters are only available on platforms supporting SO_PEERCRED or LOCAL_PEERCRED socket options (currently only Linux and later versions of OS X).</p>
 
<p><br/>
<b>Note</b></p><p>This option is deprecated, please use authentication via the ZAP API and IPC allowing / blocking.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">uid_t</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">N/A</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">no filters (allow from all)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all listening sockets, when using IPC transports.</td> </tr>
</table>
 <h3>ZMQ_IPV4ONLY: Use IPv4-only on socket</h3>
<p>Set the IPv4-only option for the socket. This option is deprecated. Please use the ZMQ_IPV6 option.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1 (true)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using TCP transports.</td> </tr>
</table>
 <h3>ZMQ_VMCI_BUFFER_SIZE: Set buffer size of the VMCI socket</h3>
<p>The ZMQ_VMCI_BUFFER_SIZE option shall set the size of the underlying buffer for the socket. Used during negotiation before the connection is established.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">uint64_t</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">65546</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using VMCI transport</td> </tr>
</table>
 <h3>ZMQ_VMCI_BUFFER_MIN_SIZE: Set min buffer size of the VMCI socket</h3>
<p>The ZMQ_VMCI_BUFFER_MIN_SIZE option shall set the min size of the underlying buffer for the socket. Used during negotiation before the connection is established.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">uint64_t</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">128</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using VMCI transport</td> </tr>
</table>
 <h3>ZMQ_VMCI_BUFFER_MAX_SIZE: Set max buffer size of the VMCI socket</h3>
<p>The ZMQ_VMCI_BUFFER_MAX_SIZE option shall set the max size of the underlying buffer for the socket. Used during negotiation before the connection is established.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">uint64_t</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">262144</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using VMCI transport</td> </tr>
</table>
 <h3>ZMQ_VMCI_CONNECT_TIMEOUT: Set connection timeout of the VMCI socket</h3>
<p>The ZMQ_VMCI_CONNECT_TIMEOUT option shall set connection timeout for the socket.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">milliseconds</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">-1</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">all, when using VMCI transport</td> </tr>
</table>
 <h3>ZMQ_MULTICAST_LOOP: Control multicast local loopback</h3>
<p>For multicast UDP sender sockets this option sets whether the data sent should be looped back on local listening sockets.</p>
<table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_RADIO, when using UDP multicast transport</td> </tr>
</table>
 <h3>ZMQ_ROUTER_NOTIFY: Send connect and disconnect notifications</h3>
<p>Enable connect and disconnect notifications on a ROUTER socket. When enabled, the socket delivers a zero-length message (with routing-id as first frame) when a peer connects or disconnects. It’s possible to notify both events for a peer by OR-ing the flag values. This option only applies to stream oriented (tcp, ipc) transports.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, ZMQ_NOTIFY_CONNECT, ZMQ_NOTIFY_DISCONNECT, ZMQ_NOTIFY_CONNECT | ZMQ_NOTIFY_DISCONNECT</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">ZMQ_ROUTER</td> </tr>
</table>
 <h3>ZMQ_IN_BATCH_SIZE: Maximal receive batch size</h3>
<p>Sets the maximal amount of messages that can be received in a single <i>recv</i> system call. WARNING: this option should almost never be changed. The default has been chosen to offer the best compromise between latency and throughtput. In the vast majority of cases, changing this option will result in worst result if not outright breakages.</p>
<p>Cannot be zero.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">messages</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">8192</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using TCP, IPC, PGM or NORM transport.</td> </tr>
</table>
 <h3>ZMQ_OUT_BATCH_SIZE: Maximal send batch size</h3>
<p>Sets the maximal amount of messages that can be sent in a single <i>send</i> system call. WARNING: this option should almost never be changed. The default has been chosen to offer the best compromise between latency and throughtput. In the vast majority of cases, changing this option will result in worst result if not outright breakages.</p>
<p>Cannot be zero.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">messages</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">8192</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using TCP, IPC, PGM or NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_MODE: NORM Sender Mode</h3>
<p>Sets the NORM sender mode to control the operation of the NORM transport. NORM supports fixed rate operation (0=<i>ZMQ_NORM_FIXED</i>), congestion control mode (1=<i>ZMQ_NORM_CC</i>), loss-tolerant congestion control (2=<i>ZMQ_NORM_CCL</i>), explicit congestion notification (ECN)-enabled congestion control (3=<i>ZMQ_NORM_CCE</i>), and ECN-only congestion control (4=<i>ZMQ_NORM_CCE_ECNONLY</i>). The default value is TCP-friendly congestion control mode. Fixed rate mode (using datarate set by <i>ZMQ_RATE</i>) offers better performance, but care must be taken to prevent data loss. ECN modes will set one of the ECN Capable Transport bits in the given <i>ZMQ_TOS</i> if it is not set already.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">0, 1, 2, 3, 4</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1 (<i>ZMQ_NORM_CC</i>)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_UNICAST_NACK: Set NORM Unicast NACK mode</h3>
<p>If set, NORM receiver will send Negative ACKnowledgements (NACKs) back to the sender using unicast instead of multicast. NORM transport endpoints specifying a unicast address will enable this by default, but it is disabled by default for multicast addresses.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_BUFFER_SIZE: Set NORM buffer size</h3>
<p>Sets NORM buffer size for NORM transport sender, receiver, and stream.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">kilobytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">2048</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_SEGMENT_SIZE: Set NORM segment size</h3>
<p>Sets NORM sender segment size, which is the maximum message payload size of individual NORM messages (ZMQ messages may be split over multiple NORM messages). Ideally, this value should fit within the system/network maximum transmission unit (MTU) after accounting for additional NORM message headers (up to 48 bytes).</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">bytes</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">1400</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_BLOCK_SIZE: Set NORM block size</h3>
<p>Sets NORM sender block size, which is the number of segments in a NORM FEC coding block. NORM repair operations take place at block boundaries. Maximum value is 255, but parity packets (<i>ZMQ_NORM_NUM_PARITY</i>) are limited to a value of (255 - <i>ZMQ_NORM_BLOCK_SIZE</i>). Minimum value is (<i>ZMQ_NORM_NUM_PARITY</i> + 1). Effective value may be different based on the settings of <i>ZMQ_NORM_NUM_PARITY</i> and <i>ZMQ_NORM_NUM_AUTOPARITY</i> if invalid settings are provided.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">&gt;0, ⟨255</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">16</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_NUM_PARITY: Set number of NORM parity segments</h3>
<p>Sets the maximum number of NORM parity symbol segments that the sender is willing to calculate per FEC coding block for the purpose of reparing lost data. Maximum value is 255, but is further limited to a value of (255 - <i>ZMQ_NORM_BLOCK_SIZE</i>). Minimum value is <i>ZMQ_NORM_NUM_AUTOPARITY</i>. Effective value may be different based on the setting of <i>ZMQ_NORM_NUM_AUTOPARITY</i> if invalid settings are provided.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">&gt;0, &lt;255</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">4</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_NUM_AUTOPARITY: Set number of proactive NORM parity segments</h3>
<p>Sets the number of NORM parity symbol segments that the sender will proactively send at the end of each FEC coding block. By default, no proactive parity segments will be sent; instead, parity segments will only be sent in response to repair requests (NACKs). Maximum value is 255, but is further limited to a maximum value of <i>ZMQ_NORM_NUM_PARITY</i>.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">&gt;=0, &lt;255</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h3>ZMQ_NORM_PUSH: Enable NORM push mode</h3>
<p>Enables NORM stream push mode, which alters the behavior of the sender when enqueueing new data. By default, NORM will stop accepting new messages while waiting for old data to be transmitted and/or repaired. Enabling push mode discards the oldest data (which may be pending repair or may never have been transmitted) in favor of accepting new data. This may be useful in cases where it is more important to quickly deliver new data instead of reliably delivering older data.</p>

<p><br/>
<b>Note</b></p><p>in DRAFT state, not yet available in stable releases.</p>
 <table> <tr> <td style="vertical-align: top;">Option value type</td> <td style="vertical-align: top;">int</td> </tr> <tr> <td style="vertical-align: top;">Option value unit</td> <td style="vertical-align: top;">boolean</td> </tr> <tr> <td style="vertical-align: top;">Default value</td> <td style="vertical-align: top;">0 (false)</td> </tr> <tr> <td style="vertical-align: top;">Applicable socket types</td> <td style="vertical-align: top;">All, when using NORM transport.</td> </tr>
</table>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_setsockopt()</i> function shall return zero if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b></p>
<p>The requested option <i>option_name</i> is unknown, or the requested <i>option_len</i> or <i>option_value</i> is invalid.</p>
<p><b>ETERM</b></p>
<p>The 0MQ <i>context</i> associated with the specified <i>socket</i> was terminated.</p>
<p><b>ENOTSOCK</b></p>
<p>The provided <i>socket</i> was invalid.</p>
<p><b>EINTR</b></p>
<p>The operation was interrupted by delivery of a signal.</p> <h2>EXAMPLE</h2>
<p><b>Subscribing to messages on a ZMQ_SUB socket</b>.</p>
 <pre>/* Subscribe to all messages */
rc = zmq_setsockopt (socket, ZMQ_SUBSCRIBE, &quot;&quot;, 0);
assert (rc == 0);
/* Subscribe to messages prefixed with &quot;ANIMALS.CATS&quot; */
rc = zmq_setsockopt (socket, ZMQ_SUBSCRIBE, &quot;ANIMALS.CATS&quot;, 12);</pre> <p><b>Setting I/O thread affinity</b>.</p>
 <pre>int64_t affinity;
/* Incoming connections on TCP port 5555 shall be handled by I/O thread 1 */
affinity = 1;
rc = zmq_setsockopt (socket, ZMQ_AFFINITY, &amp;affinity, sizeof (affinity));
assert (rc);
rc = zmq_bind (socket, &quot;tcp://lo:5555&quot;);
assert (rc);
/* Incoming connections on TCP port 5556 shall be handled by I/O thread 2 */
affinity = 2;
rc = zmq_setsockopt (socket, ZMQ_AFFINITY, &amp;affinity, sizeof (affinity));
assert (rc);
rc = zmq_bind (socket, &quot;tcp://lo:5556&quot;);
assert (rc);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_getsockopt/">zmq_getsockopt</a></b>(3) <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) <b><a href="/docs/linux/man/7-zmq_plain/">zmq_plain</a></b>(7) <b><a href="/docs/linux/man/7-zmq_curve/">zmq_curve</a></b>(7) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
