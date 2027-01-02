---
title: "NanoMsg::Raw(3)"
name: "nanomsg-raw"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nanomsg-raw/"
description: "NanoMsg::Raw – Low-level interface to the nanomsg scalability protocols library"
---

<p>NanoMsg::Raw – Low-level interface to the nanomsg scalability protocols library</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::More;
    use NanoMsg::Raw;
    my $sb = nn_socket(AF_SP, NN_PAIR);
    nn_bind($sb, 'inproc://foo');
    my $sc = nn_socket(AF_SP, NN_PAIR);
    nn_connect($sc, 'inproc://foo');
    nn_send($sb, 'bar');
    nn_recv($sc, my $buf);
    is $buf, 'bar';</code></pre><h2>WARNING</h2>
<p><b>nanomsg, the c library this module is based on, is still in beta stage!</b></p> <h2>DESCRIPTION</h2>
<p>&quot;NanoMsg::Raw&quot; is a binding to the &quot;nanomsg&quot; C library. The goal of this module is to provide a very low-level and manual interface to all the functionality of the nanomsg library. It doesn't intend to provide a convenient high-level API, integration with event loops, or the like. Those are intended to be implemented as separate abstractions on top of &quot;NanoMsg::Raw&quot;.</p>
<p>The nanomsg C library is a high-performance implementation of several &quot;scalability protocols&quot;. Scalability protocol's job is to define how multiple applications communicate to form a single distributed application. Implementation of following scalability protocols is available at the moment:</p>
<ul> <li>&quot;PAIR&quot; simple one-to-one communication</li> <li>&quot;BUS&quot; simple many-to-many communication</li> <li>&quot;REQREP&quot; allows one to build clusters of stateless services to process user requests</li> <li>&quot;PUBSUB&quot; distributes messages to large sets of interested subscribers</li> <li>&quot;PIPELINE&quot; aggregates messages from multiple sources and load balances them among many destinations</li> <li>&quot;SURVEY&quot; allows one to query state of multiple applications in a single go</li>
</ul>
<p>Scalability protocols are layered on top of transport layer in the network stack. At the moment, nanomsg library supports following transports:</p>
<ul> <li>&quot;INPROC&quot; transport within a process (between threads, modules etc.)</li> <li>&quot;IPC&quot; transport between processes on a single machine</li> <li>&quot;TCP&quot; network transport via TCP</li>
</ul>
<dl> 
<dt>nn_socket($domain, $protocol)</dt> 
<dd> <pre>    my $s = nn_socket(AF_SP, NN_PAIR);
    die nn_errno unless defined $s;
    </pre> <p>Creates a nanomsg socket with specified $domain and $protocol. Returns a file descriptor for the newly created socket.</p> <p>Following domains are defined at the moment:</p> </dd>
</dl> <ul> <li>&quot;AF_SP&quot; Standard full-blown SP socket.</li> <li>&quot;AF_SP_RAW&quot; Raw SP socket. Raw sockets omit the end-to-end functionality found in &quot;AF_SP&quot; sockets and thus can be used to implement intermediary devices in SP topologies.</li>
</ul> <p>The $protocol parameter defines the type of the socket, which in turn determines the exact semantics of the socket. See &quot;Protocols&quot; to get the list of available protocols and their socket types.</p>
<p>The newly created socket is initially not associated with any endpoints. In order to establish a message flow at least one endpoint has to be added to the socket using &quot;nn_bind&quot; or &quot;nn_connect&quot;.</p>
<p>Also note that type argument as found in standard &quot;socket&quot; function is omitted from &quot;nn_socket&quot;. All the SP sockets are message-based and thus of &quot;SOCK_SEQPACKET&quot; type.</p>
<p>If the function succeeds file descriptor of the new socket is returned. Otherwise, &quot;undef&quot; is returned and &quot;nn_errno&quot; is set to to one of the values defined below.</p>
<ul> <li>&quot;EAFNOSUPPORT&quot; Specified address family is not supported.</li> <li>&quot;EINVAL&quot; Unknown protocol.</li> <li>&quot;EMFILE&quot; The limit on the total number of open SP sockets or OS limit for file descriptors has been reached.</li> <li>&quot;ETERM&quot; The library is terminating. <p>Note that file descriptors returned by &quot;nn_socket&quot; function are not standard file descriptors and will exhibit undefined behaviour when used with system functions. Moreover, it may happen that a system file descriptor and file descriptor of an SP socket will incidentally collide (be equal).</p> </li>
</ul> 
<dl> 
<dt>nn_close($s)</dt> 
<dd> <pre>    nn_close($s) or die nn_errno;
    </pre> <p>Closes the socket $s. Any buffered inbound messages that were not yet received by the application will be discarded. The library will try to deliver any outstanding outbound messages for the time specified by &quot;NN_LINGER&quot; socket option. The call will block in the meantime.</p> <p>If the function succeeds, a true value is returned. Otherwise, &quot;undef&quot; is returned and &quot;nn_errno&quot; is set to to one of the values defined below.</p> </dd>
</dl> <ul> <li>&quot;EBADF&quot; The provided socket is invalid.</li> <li>&quot;EINTR&quot; Operation was interrupted by a signal. The socket is not fully closed yet. Operation can be re-started by calling &quot;nn_close&quot; again.</li>
</ul> 
<dl> 
<dt>nn_setsockopt($s, $level, $option, $value)</dt> 
<dd> <pre>    nn_setsockopt($s, NN_SOL_SOCKET, NN_LINGER, 1000) or die nn_errno;
    nn_setsockopt($s, NN_SOL_SOCKET, NN_SUB_SUBSCRIBE, 'ABC') or die nn_errno;
    </pre> <p>Sets the $value of the socket option $option. The $level argument specifies the protocol level at which the option resides. For generic socket-level options use the &quot;NN_SOL_SOCKET&quot; level. For socket-type-specific options use the socket type for the $level argument (e.g. &quot;NN_SUB&quot;). For transport-specific options use the ID of the transport as the $level argument (e.g. &quot;NN_TCP&quot;).</p> <p>If the function succeeds a true value is returned. Otherwise, &quot;undef&quot; is returned and &quot;nn_errno&quot; is set to to one of the values defined below.</p> </dd>
</dl> <ul> <li>&quot;EBADF&quot; The provided socket is invalid.</li> <li>&quot;ENOPROTOOPT&quot; The option is unknown at the level indicated.</li> <li>&quot;EINVAL&quot; The specified option value is invalid.</li> <li>&quot;ETERM&quot; The library is terminating.</li>
</ul> <p>These are the generic socket-level (&quot;NN_SOL_SOCKET&quot; level) options:</p>
<ul> <li>&quot;NN_LINGER&quot; Specifies how long the socket should try to send pending outbound messages after &quot;nn_close&quot; has been called, in milliseconds. Negative values mean infinite linger. The type of the option is int. The default value is 1000 (1 second).</li> <li>&quot;NN_SNDBUF&quot; Size of the send buffer, in bytes. To prevent blocking for messages larger than the buffer, exactly one message may be buffered in addition to the data in the send buffer. The type of this option is int. The default value is 128kB.</li> <li>&quot;NN_RCVBUF&quot; Size of the receive buffer, in bytes. To prevent blocking for messages larger than the buffer, exactly one message may be buffered in addition to the data in the receive buffer. The type of this option is int. The default value is 128kB.</li> <li>&quot;NN_SNDTIMEO&quot; The timeout for send operation on the socket, in milliseconds. If a message cannot be sent within the specified timeout, an &quot;EAGAIN&quot; error is returned. Negative values mean infinite timeout. The type of the option is int. The default value is -1.</li> <li>&quot;NN_RCVTIMEO&quot; The timeout for recv operation on the socket, in milliseconds. If a message cannot be received within the specified timeout, an &quot;EAGAIN&quot; error is returned. Negative values mean infinite timeout. The type of the option is int. The default value is -1.</li> <li>&quot;NN_RECONNECT_IVL&quot; For connection-based transports such as TCP, this option specifies how long to wait, in milliseconds, when connection is broken before trying to re-establish it. Note that actual reconnect interval may be randomised to some extent to prevent severe reconnection storms. The type of the option is int. The default value is 100 (0.1 second).</li> <li>&quot;NN_RECONNECT_IVL_MAX&quot; This option is to be used only in addition to &quot;NN_RECONNECT_IVL&quot; option. It specifies maximum reconnection interval. On each reconnect attempt, the previous interval is doubled until &quot;NN_RECONNECT_IVL_MAX&quot; is reached. A value of zero means that no exponential backoff is performed and reconnect interval is based only on &quot;NN_RECONNECT_IVL&quot;. If &quot;NN_RECONNECT_IVL_MAX&quot; is less than &quot;NN_RECONNECT_IVL&quot;, it is ignored. The type of the option is int. The default value is 0.</li> <li>&quot;NN_SNDPRIO&quot; Sets outbound priority for endpoints subsequently added to the socket. This option has no effect on socket types that send messages to all the peers. However, if the socket type sends each message to a single peer (or a limited set of peers), peers with high priority take precedence over peers with low priority. The type of the option is int. The highest priority is 1, the lowest priority is 16. The default value is 8.</li> <li>&quot;NN_IPV4ONLY&quot; If set to 1, only IPv4 addresses are used. If set to 0, both IPv4 and IPv6 addresses are used. The default value is 1.</li>
</ul> 
<dl> 
<dt>nn_getsockopt($s, $level, $option)</dt> 
<dd> <pre>    my $linger = unpack 'i', nn_getsockopt($s, NN_SOL_SOCKET, NN_LINGER) || die nn_errno;
    </pre> <p>Retrieves the value for the socket option $option. The $level argument specifies the protocol level at which the option resides. For generic socket-level options use the &quot;NN_SOL_SOCKET&quot; level. For socket-type-specific options use the socket type for the $level argument (e.g. &quot;NN_SUB&quot;). For transport-specific options use ID of the transport as the $level argument (e.g. &quot;NN_TCP&quot;).</p> <p>The function returns a packed string representing the requested socket option, or &quot;undef&quot; on error, with one of the following reasons for the error placed in &quot;nn_errno&quot;.</p> </dd>
</dl> <ul> <li>&quot;EBADF&quot; The provided socket is invalid.</li> <li>&quot;ENOPROTOOPT&quot; The option is unknown at the $level indicated.</li> <li>&quot;ETERM&quot; The library is terminating.</li>
</ul> <p>Just what is in the packed string depends on $level and $option; see the list of socket options for details; A common case is that the option is an integer, in which case the result is a packed integer, which you can decode using &quot;unpack&quot; with the &quot;i&quot; (or &quot;I&quot;) format.</p>
<p>This function can be used to retrieve the values for all the generic socket-level (&quot;NN_SOL_SOCKET&quot;) options documented in &quot;nn_getsockopt&quot; and also supports these additional generic socket-level options that can only be retrieved but not set:</p>
<ul> <li>&quot;NN_DOMAIN&quot; Returns the domain constant as it was passed to &quot;nn_socket&quot;.</li> <li>&quot;NN_PROTOCOL&quot; Returns the protocol constant as it was passed to &quot;nn_socket&quot;.</li> <li>&quot;NN_SNDFD&quot; Retrieves a file descriptor that is readable when a message can be sent to the socket. The descriptor should be used only for polling and never read from or written to. The type of the option is int. The descriptor becomes invalid and should not be used any more once the socket is closed. This socket option is not available for unidirectional recv-only socket types.</li> <li>&quot;NN_RCVFD&quot; Retrieves a file descriptor that is readable when a message can be received from the socket. The descriptor should be used only for polling and never read from or written to. The type of the option is int. The descriptor becomes invalid and should not be used any more once the socket is closed. This socket option is not available for unidirectional send-only socket types.</li>
</ul> 
<dl> 
<dt>nn_bind($s, $addr)</dt> 
<dd> <pre>    my $eid = nn_bind($s, 'inproc://test');
    die nn_errno unless defined $eid;
    </pre> <p>Adds a local endpoint to the socket $s. The endpoint can be then used by other applications to connect to.</p> <p>The $addr argument consists of two parts as follows: &quot;transport://address&quot;. The &quot;transport&quot; specifies the underlying transport protocol to use. The meaning of the &quot;address&quot; part is specific to the underlying transport protocol.</p> <p>See &quot;Transports&quot; for a list of available transport protocols.</p> <p>The maximum length of the $addr parameter is specified by &quot;NN_SOCKADDR_MAX&quot; constant.</p> <p>Note that &quot;nn_bind&quot; and &quot;nn_connect&quot; may be called multiple times on the same socket thus allowing the socket to communicate with multiple heterogeneous endpoints.</p> <p>If the function succeeds, an endpoint ID is returned. Endpoint ID can be later used to remove the endpoint from the socket via &quot;nn_shutdown&quot; function.</p> <p>If the function fails, &quot;undef&quot; is returned and &quot;nn_errno&quot; is set to to one of the values defined below.</p> </dd>
</dl> <ul> <li>&quot;EBADF&quot; The provided socket is invalid.</li> <li>&quot;EMFILE&quot; Maximum number of active endpoints was reached.</li> <li>&quot;EINVAL&quot; The syntax of the supplied address is invalid.</li> <li>&quot;ENAMETOOLONG&quot; The supplied address is too long.</li> <li>&quot;EPROTONOSUPPORT&quot; The requested transport protocol is not supported.</li> <li>&quot;EADDRNOTAVAIL&quot; The requested endpoint is not local.</li> <li>&quot;ENODEV&quot; Address specifies a nonexistent interface.</li> <li>&quot;EADDRINUSE&quot; The requested local endpoint is already in use.</li> <li>&quot;ETERM&quot; The library is terminating.</li>
</ul> 
<dl> 
<dt>nn_connect($s, $addr)</dt> 
<dd> <pre>    my $eid = nn_connect($s, 'inproc://test');
    die nn_errno unless defined $eid;
    </pre> <p>Adds a remote endpoint to the socket $s. The library would then try to connect to the specified remote endpoint.</p> <p>The $addr argument consists of two parts as follows: &quot;transport://address&quot;. The &quot;transport&quot; specifies the underlying transport protocol to use. The meaning of the &quot;address&quot; part is specific to the underlying transport protocol.</p> <p>See &quot;Protocols&quot; for a list of available transport protocols.</p> <p>The maximum length of the $addr parameter is specified by &quot;NN_SOCKADDR_MAX&quot; constant.</p> <p>Note that &quot;nn_connect&quot; and &quot;nn_bind&quot; may be called multiple times on the same socket thus allowing the socket to communicate with multiple heterogeneous endpoints.</p> <p>If the function succeeds, an endpoint ID is returned. Endpoint ID can be later used to remove the endpoint from the socket via &quot;nn_shutdown&quot; function.</p> <p>If the function fails, &quot;undef&quot; is returned and &quot;nn_errno&quot; is set to to one of the values defined below.</p> </dd>
</dl> <ul> <li>&quot;EBADF&quot; The provided socket is invalid.</li> <li>&quot;EMFILE&quot; Maximum number of active endpoints was reached.</li> <li>&quot;EINVAL&quot; The syntax of the supplied address is invalid.</li> <li>&quot;ENAMETOOLONG&quot; The supplied address is too long.</li> <li>&quot;EPROTONOSUPPORT&quot; The requested transport protocol is not supported.</li> <li>&quot;ENODEV&quot; Address specifies a nonexistent interface.</li> <li>&quot;ETERM&quot; The library is terminating.</li>
</ul> 
<dl> 
<dt>nn_shutdown($s, $eid)</dt> 
<dd> <pre>    nn_shutdown($s, $eid) or die nn_errno;
    </pre> <p>Removes an endpoint from socket $s. The &quot;eid&quot; parameter specifies the ID of the endpoint to remove as returned by prior call to &quot;nn_bind&quot; or &quot;nn_connect&quot;.</p> <p>The &quot;nn_shutdown&quot; call will return immediately. However, the library will try to deliver any outstanding outbound messages to the endpoint for the time specified by the &quot;NN_LINGER&quot; socket option.</p> <p>If the function succeeds, a true value is returned. Otherwise, &quot;undef&quot; is returned and &quot;nn_errno&quot; is set to to one of the values defined below.</p> </dd>
</dl> <ul> <li>&quot;EBADF&quot; The provided socket is invalid.</li> <li>&quot;EINVAL&quot; The how parameter doesn't correspond to an active endpoint.</li> <li>&quot;EINTR&quot; Operation was interrupted by a signal. The endpoint is not fully closed yet. Operation can be re-started by calling &quot;nn_shutdown&quot; again.</li> <li>&quot;ETERM&quot; The library is terminating.</li>
</ul> 
<dl> 
<dt>nn_send($s, $data, $flags=0)</dt> 
<dd> <pre>    my $bytes_sent = nn_send($s, 'foo');
    die nn_errno unless defined $bytes_sent;
    </pre> <p>This function will send a message containing the provided $data to the socket $s.</p> <p>$data can either be anything that can be used as a byte string in perl or a message buffer instance allocated by &quot;nn_allocmsg&quot;. In case of a message buffer instance the instance will be deallocated and invalidated by the &quot;nn_send&quot; function. The buffer will be an instance of &quot;NanoMsg::Raw::Message::Freed&quot; after the call to &quot;nn_send&quot;.</p> <p>Which of the peers the message will be sent to is determined by the particular socket type.</p> <p>The $flags argument, which defaults to 0, is a combination of the flags defined below:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;NN_DONTWAIT&quot; Specifies that the operation should be performed in non-blocking mode. If the message cannot be sent straight away, the function will fail with &quot;nn_errno&quot; set to &quot;EAGAIN&quot;.</dd>
</dl> <p>If the function succeeds, the number of bytes in the message is returned. Otherwise, a &quot;undef&quot; is returned and &quot;nn_errno&quot; is set to to one of the values defined below.</p>
<ul> <li>&quot;EBADF&quot; The provided socket is invalid.</li> <li>&quot;ENOTSUP&quot; The operation is not supported by this socket type.</li> <li>&quot;EFSM&quot; The operation cannot be performed on this socket at the moment because the socket is not in the appropriate state. This error may occur with socket types that switch between several states.</li> <li>&quot;EAGAIN&quot; Non-blocking mode was requested and the message cannot be sent at the moment.</li> <li>&quot;EINTR&quot; The operation was interrupted by delivery of a signal before the message was sent.</li> <li>&quot;ETIMEDOUT&quot; Individual socket types may define their own specific timeouts. If such timeout is hit, this error will be returned.</li> <li>&quot;ETERM&quot; The library is terminating.</li>
</ul> 
<dl> 
<dt>nn_recv($s, $data, $length=NN_MSG, $flags=0)</dt> 
<dd> <pre>    my $bytes_received = nn_recv($s, my $buf, 256);
    die nn_errno unless defined $bytes_received;
    </pre> <p>Receive a message from the socket $s and store it in the buffer $buf. Any bytes exceeding the length specified by the $length argument will be truncated.</p> <p>Alternatively, &quot;nn_recv&quot; can allocate a message buffer instance for you. To do so, set the $length parameter to &quot;NN_MSG&quot; (the default).</p> <p>The $flags argument, which defaults to 0, is a combination of the flags defined below:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;NN_DONTWAIT&quot; Specifies that the operation should be performed in non-blocking mode. If the message cannot be received straight away, the function will fail with &quot;nn_errno&quot; set to &quot;EAGAIN&quot;.</dd>
</dl> <p>If the function succeeds number of bytes in the message is returned. Otherwise, &quot;undef&quot; is returned and &quot;nn_errno&quot; is set to to one of the values defined below.</p>
<ul> <li>&quot;EBADF&quot; The provided socket is invalid.</li> <li>&quot;ENOTSUP&quot; The operation is not supported by this socket type.</li> <li>&quot;EFSM&quot; The operation cannot be performed on this socket at the moment because socket is not in the appropriate state. This error may occur with socket types that switch between several states.</li> <li>&quot;EAGAIN&quot; Non-blocking mode was requested and there's no message to receive at the moment.</li> <li>&quot;EINTR&quot; The operation was interrupted by delivery of a signal before the message was received.</li> <li>&quot;ETIMEDOUT&quot; Individual socket types may define their own specific timeouts. If such timeout is hit this error will be returned.</li> <li>&quot;ETERM&quot; The library is terminating.</li>
</ul> 
<dl> 
<dt>nn_sendmsg($s, $flags, $data1, $data2, ..., $dataN)</dt> 
<dd> <pre>    my $bytes_sent = nn_sendmsg($s, 0, 'foo', 'bar');
    die nn_errno unless defined $bytes_sent;
    </pre> <p>This function is a fine-grained alternative to &quot;nn_send&quot;. It allows sending multiple data buffers that make up a single message without having to create another temporary buffer to hold the concatenation of the different message parts.</p> <p>The scalars containing the data to be sent ($data1, $data2, ..., $dataN) can either be anything that can be used as a byte string in perl or a message buffer instance allocated by &quot;nn_allocmsg&quot;. In case of a message buffer instance the instance will be deallocated and invalidated by the &quot;nn_sendmsg&quot; function. The buffers will be a instances of &quot;NanoMsg::Raw::Message::Freed&quot; after the call to &quot;nn_sendmsg&quot;.</p> <p>When using message buffer instances, only one buffer may be provided.</p> <p>To which of the peers will the message be sent to is determined by the particular socket type.</p> <p>The $flags argument is a combination of the flags defined below:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;NN_DONTWAIT&quot; Specifies that the operation should be performed in non-blocking mode. If the message cannot be sent straight away, the function will fail with &quot;nn_errno&quot; set to &quot;EAGAIN&quot;.</dd>
</dl> <p>If the function succeeds number of bytes in the message is returned. Otherwise, &quot;undef&quot; is returned and &quot;nn_errno&quot; is set to to one of the values defined below.</p>
<ul> <li>&quot;EBADF&quot; The provided socket is invalid.</li> <li>&quot;ENOTSUP&quot; The operation is not supported by this socket type.</li> <li>&quot;EFSM&quot; The operation cannot be performed on this socket at the moment because socket is not in the appropriate state. This error may occur with socket types that switch between several states.</li> <li>&quot;EAGAIN&quot; Non-blocking mode was requested and the message cannot be sent at the moment.</li> <li>&quot;EINTR&quot; The operation was interrupted by delivery of a signal before the message was sent.</li> <li>&quot;ETIMEDOUT&quot; Individual socket types may define their own specific timeouts. If such timeout is hit this error will be returned.</li> <li>&quot;ETERM&quot; The library is terminating.</li>
</ul> <p>In the future, &quot;nn_sendmsg&quot; might allow for sending along additional control data.</p> <dl> 
<dt>nn_recvmsg($s, $flags, $data1 =&gt; $len1, $data2 =&gt; $len2, ..., $dataN =&gt; $lenN)</dt> 
<dd> <pre>    my $bytes_received = nn_recvmsg($s, 0, my $buf1 =&gt; 256, my $buf2 =&gt; 1024);
    die nn_errno unless defined $bytes_received;
    </pre> <p>This function is a fine-grained alternative to &quot;nn_recv&quot;. It allows receiving a single message into multiple data buffers of different sizes, eliminating the need to create copies of part of the received message in some cases.</p> <p>The scalars in which to receive the message data ($buf1, $buf2, ..., $bufN) will be filled with as many bytes of data as is specified by the length parameter following them in the argument list ($len1, $len2, ..., $lenN).</p> <p>Alternatively, &quot;nn_recvmsg&quot; can allocate a message buffer instance for you. To do so, set the length parameter of a buffer to to &quot;NN_MSG&quot;. In this case, only one receive buffer can be provided.</p> <p>The $flags argument is a combination of the flags defined below:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;NN_DONTWAIT&quot; Specifies that the operation should be performed in non-blocking mode. If the message cannot be received straight away, the function will fail with &quot;nn_errno&quot; set to &quot;EAGAIN&quot;.</dd>
</dl> <p>In the future, &quot;nn_recvmsg&quot; might allow for receiving additional control data.</p> <dl> 
<dt>nn_allocmsg($size, $type)</dt> 
<dd> <pre>    my $msg = nn_allocmsg(3, 0) or die nn_errno;
    $msg-&gt;copy('foo');
    nn_send($s, $msg);
    </pre> <p>Allocate a message of the specified $size to be sent in zero-copy fashion. The content of the message is undefined after allocation and it should be filled in by the user. While &quot;nn_send&quot; and &quot;nn_sendmsg&quot; allow one to send arbitrary buffers, buffers allocated using &quot;nn_allocmsg&quot; can be more efficient for large messages as they allow for using zero-copy techniques.</p> <p>The $type parameter specifies type of allocation mechanism to use. Zero is the default one. However, individual transport mechanisms may define their own allocation mechanisms, such as allocating in shared memory or allocating a memory block pinned down to a physical memory address. Such allocation, when used with the transport that defines them, should be more efficient than the default allocation mechanism.</p> <p>If the function succeeds a newly allocated message buffer instance (an object instance of the class NanoMsg::Raw::Message) is returned. Otherwise, &quot;undef&quot; is returned and &quot;nn_errno&quot; is set to to one of the values defined below.</p> </dd>
</dl> <ul> <li>&quot;EINVAL&quot; Supplied allocation type is invalid.</li> <li>&quot;ENOMEM&quot; Not enough memory to allocate the message.</li>
</ul> 
<dl> 
<dt><b>nn_errno()</b></dt> 
<dd>Returns value of &quot;errno&quot; after the last call to any nanomsg function in the current thread. This function can be used in the same way the $! global variable is be used for many other system and library calls. <p>The return value can be used in numeric context, for example to compare it with error code constants such as &quot;EAGAIN&quot;, or in a string context, to retrieve a textual message describing the error.</p> </dd> 
<dt>nn_strerror($errno)</dt> 
<dd>Returns a textual representation of the error described by the nummeric $errno provided. It shouldn't normally be necessary to ever call this function, as using &quot;nn_errno&quot; in string context is basically equivalent to nn_strerror(nn_errno).</dd> 
<dt>nn_device($s1, $s2)</dt> 
<dd> <pre>    nn_device($s1, $s2) or die;
    </pre> <p>Starts a device to forward messages between two sockets. If both sockets are valid, the &quot;nn_device&quot; function loops and sends and messages received from $s1 to $s2 and vice versa. If only one socket is valid and the other is &quot;undef&quot;, &quot;nn_device&quot; works in a loopback mode - it loops and sends any messages received from the socket back to itself.</p> <p>The function loops until it hits an error. In such case it returns &quot;undef&quot; and sets &quot;nn_errno&quot; to one of the values defined below.</p> </dd>
</dl> <ul> <li>&quot;EBADF&quot; One of the provided sockets is invalid.</li> <li>&quot;EINVAL&quot; Either one of the socket is not an &quot;AF_SP_RAW&quot; socket; or the two sockets don't belong to the same protocol; or the directionality of the sockets doesn't fit (e.g. attempt to join two SINK sockets to form a device).</li> <li>&quot;EINTR&quot; The operation was interrupted by delivery of a signal.</li> <li>&quot;ETERM&quot; The library is terminating.</li>
</ul> 
<dl> 
<dt><b>nn_term()</b></dt> 
<dd> <pre>    nn_term();
    </pre> <p>To help with shutdown of multi-threaded programs the &quot;nn_term&quot; function is provided. It informs all the open sockets that process termination is underway.</p> <p>If a socket is blocked inside a blocking function, such as &quot;nn_recv&quot;, it will be unblocked and the &quot;ETERM&quot; error will be returned to the user. Similarly, any subsequent attempt to invoke a socket function other than &quot;nn_close&quot; after &quot;nn_term&quot; was called will result in an &quot;ETERM&quot; error.</p> <p>If waiting for &quot;NN_SNDFD&quot; or &quot;NN_RCVFD&quot; using a polling function, such as &quot;poll&quot; or &quot;select&quot;, the call will unblock with both &quot;NN_SNDFD&quot; and &quot;NN_RCVFD&quot; signaled.</p> <p>The &quot;nn_term&quot; function itself is non-blocking.</p> </dd>
</dl> <h2>Protocols</h2> <h3>One-to-one protocol</h3>
<p>Pair protocol is the simplest and least scalable scalability protocol. It allows scaling by breaking the application in exactly two pieces. For example, if a monolithic application handles both accounting and agenda of HR department, it can be split into two applications (accounting vs. HR) that are run on two separate servers. These applications can then communicate via PAIR sockets.</p>
<p>The downside of this protocol is that its scaling properties are very limited. Splitting the application into two pieces allows one to scale to two servers. To add the third server to the cluster, application has to be split once more, say be separating HR functionality into hiring module and salary computation module. Whenever possible, try to use one of the more scalable protocols instead.</p>
<p><i>Socket Types</i></p>
<dl> 
<dt>•</dt> 
<dd>&quot;NN_PAIR&quot; Socket for communication with exactly one peer. Each party can send messages at any time. If the peer is not available or send buffer is full subsequent calls to &quot;nn_send&quot; will block until it's possible to send the message.</dd>
</dl>
<p><i>Socket Options</i></p>
<p>No protocol-specific socket options are defined at the moment.</p> <h3>Request/reply protocol</h3>
<p>This protocol is used to distribute the workload among multiple stateless workers.</p>
<p><i>Socket Types</i></p>
<ul> <li>&quot;NN_REQ&quot; Used to implement the client application that sends requests and receives replies.</li> <li>&quot;NN_REP&quot; Used to implement the stateless worker that receives requests and sends replies.</li>
</ul>
<p><i>Socket Options</i></p>
<dl> 
<dt>•</dt> 
<dd>&quot;NN_REQ_RESEND_IVL&quot; This option is defined on the full REQ socket. If a reply is not received in specified amount of milliseconds, the request will be automatically resent. The type of this option is int. Default value is 60000 (1 minute).</dd>
</dl> <h3>Publish/subscribe protocol</h3>
<p>Broadcasts messages to multiple destinations.</p>
<p><i>Socket Types</i></p>
<ul> <li>&quot;NN_PUB&quot; This socket is used to distribute messages to multiple destinations. Receive operation is not defined.</li> <li>&quot;NN_SUB&quot; Receives messages from the publisher. Only messages that the socket is subscribed to are received. When the socket is created there are no subscriptions and thus no messages will be received. Send operation is not defined on this socket.</li>
</ul>
<p><i>Socket Options</i></p>
<ul> <li>&quot;NN_SUB_SUBSCRIBE&quot; Defined on full SUB socket. Subscribes for a particular topic. Type of the option is string.</li> <li>&quot;NN_SUB_UNSUBSCRIBE&quot; Defined on full SUB socket. Unsubscribes from a particular topic. Type of the option is string.</li>
</ul> <h3>Survey protocol</h3>
<p>allows one to broadcast a survey to multiple locations and gather the responses.</p>
<p><i>Socket Types</i></p>
<ul> <li>&quot;NN_SURVEYOR&quot; Used to send the survey. The survey is delivered to all the connected respondents. Once the query is sent, the socket can be used to receive the responses. When the survey deadline expires, receive will return the &quot;ETIMEDOUT&quot; error.</li> <li>&quot;NN_RESPONDENT&quot; Use to respond to the survey. Survey is received using receive function, response is sent using send function. This socket can be connected to at most one peer.</li>
</ul>
<p><i>Socket Options</i></p>
<dl> 
<dt>•</dt> 
<dd>&quot;NN_SURVEYOR_DEADLINE&quot; Specifies how long to wait for responses to the survey. Once the deadline expires, receive function will return the &quot;ETIMEDOUT&quot; error and all subsequent responses to the survey will be silently dropped. The deadline is measured in milliseconds. Option type is int. Default value is 1000 (1 second).</dd>
</dl> <h3>Pipeline protocol</h3>
<p>Fair queues messages from the previous processing step and load balances them among instances of the next processing step.</p>
<p><i>Socket Types</i></p>
<ul> <li>&quot;NN_PUSH&quot; This socket is used to send messages to a cluster of load-balanced nodes. Receive operation is not implemented on this socket type.</li> <li>&quot;NN_PULL&quot; This socket is used to receive a message from a cluster of nodes. Send operation is not implemented on this socket type.</li>
</ul>
<p><i>Socket Options</i></p>
<p>No protocol-specific socket options are defined at the moment.</p> <h3>Message bus protocol</h3>
<p>Broadcasts messages from any node to all other nodes in the topology. The socket should never receives messages that it sent itself.</p>
<p>This pattern scales only to local level (within a single machine or within a single LAN). Trying to scale it further can result in overloading individual nodes with messages.</p>
<p><b>WARNING</b>: For bus topology to function correctly, the user is responsible for ensuring that path from each node to any other node exists within the topology.</p>
<p>Raw (&quot;AF_SP_RAW&quot;) BUS socket never send the message to the peer it was received from.</p>
<p><i>Socket Types</i></p>
<dl> 
<dt>•</dt> 
<dd>&quot;NN_BUS&quot; Sent messages are distributed to all nodes in the topology. Incoming messages from all other nodes in the topology are fair-queued in the socket.</dd>
</dl>
<p><i>Socket Options</i></p>
<p>There are no options defined at the moment.</p> <h2>Transports</h2> <h3>In-process transport</h3>
<p>The in-process transport allows one to send messages between threads or modules inside a process. In-process address is an arbitrary case-sensitive string preceded by &quot;inproc://&quot; protocol specifier. All in-process addresses are visible from any module within the process. They are not visible from outside of the process.</p>
<p>The overall buffer size for an inproc connection is determined by the &quot;NN_RCVBUF&quot; socket option on the receiving end of the connection. The &quot;NN_SNDBUF&quot; socket option is ignored. In addition to the buffer, one message of arbitrary size will fit into the buffer. That way, even messages larger than the buffer can be transferred via inproc connection.</p>
<p>This transport's ID is &quot;NN_INPROC&quot;.</p> <h3>Inter-process transport</h3>
<p>The inter-process transport allows for sending messages between processes within a single box. The implementation uses native IPC mechanism provided by the local operating system and the IPC addresses are thus OS-specific.</p>
<p>On POSIX-compliant systems, UNIX domain sockets are used and IPC addresses are file references. Note that both relative (&quot;ipc://test.ipc&quot;) and absolute (&quot;ipc:///tmp/test.ipc&quot;) paths may be used. Also note that access rights on the IPC files must be set in such a way that the appropriate applications can actually use them.</p>
<p>On Windows, named pipes are used for IPC. IPC address is an arbitrary case-insensitive string containing any character except for backslash. Internally, address &quot;ipc://test&quot; means that named pipe &quot;\\.\pipe\test&quot; will be used.</p>
<p>This transport's ID is &quot;NN_IPC&quot;.</p> <h3>TCP transport</h3>
<p>The TCP transport allows for passing message over the network using simple reliable one-to-one connections. TCP is the most widely used transport protocol, it is virtually ubiquitous and thus the transport of choice for communication over the network.</p>
<p>When binding a TCP socket address of the form &quot;tcp://interface:port&quot; should be used. Port is the TCP port number to use. Interface is one of the following (optionally placed within square brackets):</p>
<ul> <li>Asterisk character (*) meaning all local network interfaces.</li> <li>IPv4 address of a local network interface in numeric form (192.168.0.111).</li> <li>IPv6 address of a local network interface in numeric form (::1).</li> <li>Interface name, as defined by operating system.</li>
</ul>
<p>When connecting a TCP socket address of the form &quot;tcp://interface;address:port&quot; should be used. Port is the TCP port number to use. Interface is optional and specifies which local network interface to use. If not specified, OS will select an appropriate interface itself. If specified it can be one of the following (optionally placed within square brackets):</p>
<ul> <li>IPv4 address of a local network interface in numeric form (192.168.0.111).</li> <li>IPv6 address of a local network interface in numeric form (::1).</li> <li>Interface name, as defined by operating system (eth0).</li>
</ul>
<p>Finally, address specifies the remote address to connect to. It can be one of the following (optionally placed within square brackets):</p>
<ul> <li>IPv4 address of a remote network interface in numeric form (192.168.0.111).</li> <li>IPv6 address of a remote network interface in numeric form (::1).</li> <li>The DNS name of the remote box.</li>
</ul>
<p>This transport's ID is &quot;NN_TCP&quot;.</p>
<p><i>Socket Options</i></p>
<dl> 
<dt>•</dt> 
<dd>&quot;NN_TCP_NODELAY&quot; This option, when set to 1, disables Nagle's algorithm. It also disables delaying of TCP acknowledgments. Using this option improves latency at the expense of throughput. Type of this option is int. The default value is 0.</dd>
</dl> <h2>Constants</h2>
<p>In addition to all the error constants and &quot;NN_&quot; constants used in the documentation of the individual functions, protocols, and transports, the following constants are available:</p>
<ul> <li>&quot;NN_VERSION_CURRENT&quot; The current interface version.</li> <li>&quot;NN_VERSION_REVISION&quot; The latest revision of the current interface.</li> <li>&quot;NN_VERSION_AGE&quot; How many past interface versions are still supported.</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>The nanomsg C library documentation at &lt;http://nanomsg.org/v0.1/nanomsg.7.html&gt; The API this module provides is very close to the C library's interface, so the C documentation is likely to be useful to developers using Perl, too. Additionally, most of this module's documentation is copied from the C library documentation, so the upstream documentation might be somewhat more recent.</li> <li>NanoMsg::Raw::Message</li>
</ul>
