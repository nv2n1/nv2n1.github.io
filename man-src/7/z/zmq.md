---
title: "zmq(7)"
name: "zmq"
section: "7"
letter: "z"
url: "/docs/linux/man/7-zmq/"
description: "zmq – 0MQ lightweight messaging kernel"
---

<p>zmq – 0MQ lightweight messaging kernel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zmq.h&gt;</code></pre><p>cc [flags] files -lzmq [libraries]</p><h2>DESCRIPTION</h2>
<p>The 0MQ lightweight messaging kernel is a library which extends the standard socket interfaces with features traditionally provided by specialised <i>messaging middleware</i> products. 0MQ sockets provide an abstraction of asynchronous <i>message queues</i>, multiple <i>messaging patterns</i>, message filtering (<i>subscriptions</i>), seamless access to multiple <i>transport protocols</i> and more.</p>
<p>This documentation presents an overview of 0MQ concepts, describes how 0MQ abstracts standard sockets and provides a reference manual for the functions provided by the 0MQ library.</p> <h3>Context</h3>
<p>The 0MQ <i>context</i> keeps the list of sockets and manages the async I/O thread and internal queries.</p>
<p>Before using any 0MQ library functions you must create a 0MQ <i>context</i>. When you exit your application you must destroy the <i>context</i>. These functions let you work with <i>contexts</i>:</p>
<p>Create a new 0MQ context</p>
<p><b><a href="/docs/linux/man/3-zmq_ctx_new/">zmq_ctx_new</a></b>(3)</p>
<p>Work with context properties</p>
<p><b><a href="/docs/linux/man/3-zmq_ctx_set/">zmq_ctx_set</a></b>(3) <b><a href="/docs/linux/man/3-zmq_ctx_get/">zmq_ctx_get</a></b>(3)</p>
<p>Destroy a 0MQ context</p>
<p><b><a href="/docs/linux/man/3-zmq_ctx_shutdown/">zmq_ctx_shutdown</a></b>(3) <b><a href="/docs/linux/man/3-zmq_ctx_term/">zmq_ctx_term</a></b>(3)</p>
<p><b>Thread safety</b> <br/>
</p> <p>A 0MQ <i>context</i> is thread safe and may be shared among as many application threads as necessary, without any additional locking required on the part of the caller.</p>
<p>Individual 0MQ <i>sockets</i> are <i>not</i> thread safe except in the case where full memory barriers are issued when migrating a socket from one thread to another. In practice this means applications can create a socket in one thread with <i>zmq_socket()</i> and then pass it to a <i>newly created</i> thread as part of thread initialisation, for example via a structure passed as an argument to <i>pthread_create()</i>.</p> <p><b>Multiple contexts</b> <br/>
</p> <p>Multiple <i>contexts</i> may coexist within a single application. Thus, an application can use 0MQ directly and at the same time make use of any number of additional libraries or components which themselves make use of 0MQ as long as the above guidelines regarding thread safety are adhered to.</p> <h3>Messages</h3>
<p>A 0MQ message is a discrete unit of data passed between applications or components of the same application. 0MQ messages have no internal structure and from the point of view of 0MQ itself they are considered to be opaque binary data.</p>
<p>The following functions are provided to work with messages:</p>
<p>Initialise a message</p>
<p><b><a href="/docs/linux/man/3-zmq_msg_init/">zmq_msg_init</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_init_size/">zmq_msg_init_size</a></b>(3) <b>zmq_msg_init_buffer</b>(3) <b><a href="/docs/linux/man/3-zmq_msg_init_data/">zmq_msg_init_data</a></b>(3)</p>
<p>Sending and receiving a message</p>
<p><b><a href="/docs/linux/man/3-zmq_msg_send/">zmq_msg_send</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_recv/">zmq_msg_recv</a></b>(3)</p>
<p>Release a message</p>
<p><b><a href="/docs/linux/man/3-zmq_msg_close/">zmq_msg_close</a></b>(3)</p>
<p>Access message content</p>
<p><b><a href="/docs/linux/man/3-zmq_msg_data/">zmq_msg_data</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_size/">zmq_msg_size</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_more/">zmq_msg_more</a></b>(3)</p>
<p>Work with message properties</p>
<p><b><a href="/docs/linux/man/3-zmq_msg_gets/">zmq_msg_gets</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_get/">zmq_msg_get</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_set/">zmq_msg_set</a></b>(3)</p>
<p>Message manipulation</p>
<p><b><a href="/docs/linux/man/3-zmq_msg_copy/">zmq_msg_copy</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_move/">zmq_msg_move</a></b>(3)</p> <h3>Sockets</h3>
<p>0MQ sockets present an abstraction of an asynchronous <i>message queue</i>, with the exact queueing semantics depending on the socket type in use. See <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) for the socket types provided.</p>
<p>The following functions are provided to work with sockets:</p>
<p>Creating a socket</p>
<p><b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3)</p>
<p>Closing a socket</p>
<p><b><a href="/docs/linux/man/3-zmq_close/">zmq_close</a></b>(3)</p>
<p>Manipulating socket options</p>
<p><b><a href="/docs/linux/man/3-zmq_getsockopt/">zmq_getsockopt</a></b>(3) <b><a href="/docs/linux/man/3-zmq_setsockopt/">zmq_setsockopt</a></b>(3)</p>
<p>Establishing a message flow</p>
<p><b><a href="/docs/linux/man/3-zmq_bind/">zmq_bind</a></b>(3) <b><a href="/docs/linux/man/3-zmq_connect/">zmq_connect</a></b>(3)</p>
<p>Sending and receiving messages</p>
<p><b><a href="/docs/linux/man/3-zmq_msg_send/">zmq_msg_send</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_recv/">zmq_msg_recv</a></b>(3) <b><a href="/docs/linux/man/3-zmq_send/">zmq_send</a></b>(3) <b><a href="/docs/linux/man/3-zmq_recv/">zmq_recv</a></b>(3) <b><a href="/docs/linux/man/3-zmq_send_const/">zmq_send_const</a></b>(3)</p>
<p>Monitoring socket events</p>
<p><b><a href="/docs/linux/man/3-zmq_socket_monitor/">zmq_socket_monitor</a></b>(3)</p>
<p><b>Input/output multiplexing</b>. 0MQ provides a mechanism for applications to multiplex input/output events over a set containing both 0MQ sockets and standard sockets. This mechanism mirrors the standard <i>poll()</i> system call, and is described in detail in <b><a href="/docs/linux/man/3-zmq_poll/">zmq_poll</a></b>(3). This API is deprecated, however.</p>
<p>There is a new DRAFT API with multiple zmq_poller_* function, which is described in <b>zmq_poller</b>(3).</p> <h3>Transports</h3>
<p>A 0MQ socket can use multiple different underlying transport mechanisms. Each transport mechanism is suited to a particular purpose and has its own advantages and drawbacks.</p>
<p>The following transport mechanisms are provided:</p>
<p>Unicast transport using TCP</p>
<p><b><a href="/docs/linux/man/7-zmq_tcp/">zmq_tcp</a></b>(7)</p>
<p>Reliable multicast transport using PGM</p>
<p><b><a href="/docs/linux/man/7-zmq_pgm/">zmq_pgm</a></b>(7)</p>
<p>Local inter-process communication transport</p>
<p><b><a href="/docs/linux/man/7-zmq_ipc/">zmq_ipc</a></b>(7)</p>
<p>Local in-process (inter-thread) communication transport</p>
<p><b><a href="/docs/linux/man/7-zmq_inproc/">zmq_inproc</a></b>(7)</p>
<p>Virtual Machine Communications Interface (VMC) transport</p>
<p><b>zmq_vmci</b>(7)</p>
<p>Unreliable unicast and multicast using UDP</p>
<p><b>zmq_udp</b>(7)</p> <h3>Proxies</h3>
<p>0MQ provides <i>proxies</i> to create fanout and fan-in topologies. A proxy connects a <i>frontend</i> socket to a <i>backend</i> socket and switches all messages between the two sockets, opaquely. A proxy may optionally capture all traffic to a third socket. To start a proxy in an application thread, use <b><a href="/docs/linux/man/3-zmq_proxy/">zmq_proxy</a></b>(3).</p> <h3>Security</h3>
<p>A 0MQ socket can select a security mechanism. Both peers must use the same security mechanism.</p>
<p>The following security mechanisms are provided for IPC and TCP connections:</p>
<p>Null security</p>
<p><b><a href="/docs/linux/man/7-zmq_null/">zmq_null</a></b>(7)</p>
<p>Plain-text authentication using username and password</p>
<p><b><a href="/docs/linux/man/7-zmq_plain/">zmq_plain</a></b>(7)</p>
<p>Elliptic curve authentication and encryption</p>
<p><b><a href="/docs/linux/man/7-zmq_curve/">zmq_curve</a></b>(7)</p>
<p>Generate a CURVE keypair in armored text format</p>
<p><b><a href="/docs/linux/man/3-zmq_curve_keypair/">zmq_curve_keypair</a></b>(3)</p>
<p>Derive a CURVE public key from a secret key: <b>zmq_curve_public</b>(3)</p>
<p>Converting keys to/from armoured text strings</p>
<p><b><a href="/docs/linux/man/3-zmq_z85_decode/">zmq_z85_decode</a></b>(3) <b><a href="/docs/linux/man/3-zmq_z85_encode/">zmq_z85_encode</a></b>(3)</p> <h2>ERROR HANDLING</h2>
<p>The 0MQ library functions handle errors using the standard conventions found on POSIX systems. Generally, this means that upon failure a 0MQ library function shall return either a NULL value (if returning a pointer) or a negative value (if returning an integer), and the actual error code shall be stored in the <i>errno</i> variable.</p>
<p>On non-POSIX systems some users may experience issues with retrieving the correct value of the <i>errno</i> variable. The <i>zmq_errno()</i> function is provided to assist in these cases; for details refer to <b><a href="/docs/linux/man/3-zmq_errno/">zmq_errno</a></b>(3).</p>
<p>The <i>zmq_strerror()</i> function is provided to translate 0MQ-specific error codes into error message strings; for details refer to <b><a href="/docs/linux/man/3-zmq_strerror/">zmq_strerror</a></b>(3).</p> <h2>UTILITY</h2>
<p>The following utility functions are provided:</p>
<p>Working with atomic counters</p>
<p><b>zmq_atomic_counter_new</b>(3) <b>zmq_atomic_counter_set</b>(3) <b>zmq_atomic_counter_inc</b>(3) <b>zmq_atomic_counter_dec</b>(3) <b>zmq_atomic_counter_value</b>(3) <b>zmq_atomic_counter_destroy</b>(3)</p> <h2>MISCELLANEOUS</h2>
<p>The following miscellaneous functions are provided:</p>
<p>Report 0MQ library version</p>
<p><b><a href="/docs/linux/man/3-zmq_version/">zmq_version</a></b>(3)</p> <h2>LANGUAGE BINDINGS</h2>
<p>The 0MQ library provides interfaces suitable for calling from programs in any language; this documentation documents those interfaces as they would be used by C programmers. The intent is that programmers using 0MQ from other languages shall refer to this documentation alongside any documentation provided by the vendor of their language binding.</p>
<p>Language bindings (C++, Python, PHP, Ruby, Java and more) are provided by members of the 0MQ community and pointers can be found on the 0MQ website.</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p> <h2>RESOURCES</h2>
<p>Main web site: <b>http://www.zeromq.org/</b></p>
<p>Report bugs to the 0MQ development mailing list: &lt;<b>zeromq-dev@lists.zeromq.org</b>[1]&gt;</p> <h2>LICENSE</h2>
<p>Free use of this software is granted under the terms of the Mozilla Public License Version 2.0 (MPL-2.0). For details see the file LICENSE included with the 0MQ distribution.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>zeromq-dev@lists.zeromq.org</dd>
</dl>
<p>mailto:zeromq-dev@lists.zeromq.org</p>
