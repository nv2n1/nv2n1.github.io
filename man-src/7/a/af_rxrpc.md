---
title: "AF_RXRPC(7)"
name: "af_rxrpc"
section: "7"
letter: "a"
url: "/docs/linux/man/7-af_rxrpc/"
description: "rxrpc – Linux RxRPC (AFS) protocol implementation"
---

<p>rxrpc – Linux RxRPC (AFS) protocol implementation</p> <h2>SYNOPSIS</h2>
<pre><code>      #include &lt;sys/socket.h&gt;
      #include &lt;linux/rxrpc.h&gt;
      socket = socket(AF_RXRPC, SOCK_DGRAM, PF_INET);
      socket = socket(AF_RXRPC, SOCK_DGRAM, PF_INET6);</code></pre><h2>DESCRIPTION</h2>
<p>Linux optionally implements the RxRPC transport protocol, as used by the AFS network filesystem. Both client and server ends are support - even on the same socket - and authentication is supported at both ends.</p>
<p>This can be used through the BSD socket interface, using the <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) and <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2) system calls with control data to multiplex calls over the socket and to provide or retrieve call metadata. <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2) is used to find the authentication keys to use in the calling process's keyrings.</p>
<p>The AF_RXRPC driver uses <b><a href="/docs/linux/man/7-udp/">udp</a></b>(7) sockets underneath, either IPv4-only or IPv6 (with IPv4), for transport. Under certain circumstances, the underlying transport sockets may be shared between client-only sockets (but are never shared if a socket is implementing a server).</p> <h3>Address format</h3>
<pre>      struct sockaddr_rxrpc {
          sa_family_t     srx_family;     /* AF_RXRPC */
          uint16_t        srx_service;    /* The service identifier */
          uint16_t        transport_type; /* The type of transport */
          uint16_t        transport_len;  /* Transport address length */
          union {
              sa_family_t family;         /* Transport address family */
              struct sockaddr_in sin;     /* IPv4 transport address */
              struct sockaddr_in6 sin6;   /* IPv6 transport address */
          } transport;
      };
</pre>
<p>Where &quot;srx_family&quot; is always set to &quot;AF_RXRPC&quot; ; &quot;srx_service&quot; is set to the service ID of the desired service; <i>transport_type</i> is set to the transport type, which is always <b>SOCK_DGRAM</b> for now; <i>transport_len</i> says how big the address in <i>transport</i> is.</p>
<p>Inside the transport address part, and appropriate address for the underlying socket should be set, including things like family, port and address as appropriate. Note that it may be permissible to use IPv4 addresses on an IPv6 socket.</p> <h3>Socket Options</h3>
<p>AF_RXRPC provides a number of socket options that can be set with <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2) and read with <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2). The socket option level for IPv6 is <b>SOL_RXRPC</b>.</p>
<dl> 
<dt><b>RXRPC_SECURITY_KEY</b></dt> 
<dd>The option value is a string that specifies the name of a key to pass to <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2) to get an appropriate authentication key. Such keys are expected to be of <i>rxrpc</i> type. <p>If this isn't set, AF_RXRPC will perform an unauthenticated, unencrypted call to the server.</p> </dd> 
<dt><b>RXRPC_SECURITY_KEYRING</b></dt> 
<dd>The option value is a string that specifies the name of a keyring to pass to <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2) to specify the keys used by the server end to authenticate connections. <p>The service keys in the ring should be of type rxrpc_s and their descriptions should be of the form &quot;&lt;service-id&gt;:&lt;security-index&gt;&quot; and each should be given an 8-byte secret.</p> </dd> 
<dt><b>RXRPC_EXCLUSIVE_CONNECTION</b></dt> 
<dd>The option value should be empty. This causes each call made on this socket to get its own virtual connection and thus its own negotiated security context.</dd> 
<dt><b>RXRPC_MIN_SECURITY_LEVEL</b></dt> 
<dd>The option value should be a 4-byte unsigned integer. This can be one of the following constants: <b>RXRPC_SECURITY_PLAIN</b>, <b>RXRPC_SECURITY_AUTH</b>, or <b>RXRPC_SECURITY_ENCRYPT</b> ; the first indicating the packets should be securely checksummed only, the second that packets should be authenticated and the third that full encryption should be employed.</dd> 
<dt><b>RXRPC_UPGRADEABLE_SERVICE</b></dt> 
<dd>The option value should be a 2-slot array of 2-byte unsigned integers. To use this, the socket must be a server socket and must have been bound to more than one address with different <i>srx_service</i> specifiers. <p>Slot[0] in the array specified the service ID to upgrade from; slot[1] specifies the service ID to upgrade to. This allows a client to find out if there's a 'better' version of the service available on the same address, but a different service ID.</p> <p>If the client follows the correct protocol for probing an upgradeable service, the kernel will automatically upgrade the service ID on the connection and this will be reflected in the address returned by <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2).</p> </dd> 
<dt><b>RXRPC_SUPPORTED_CMSG</b></dt> 
<dd>The option buffer should have room for a 4-byte integer. The maximum control buffer message type supported by the kernel is written into the buffer. This allows an application to find out what control messages it may use so that it can avoid getting an error if it tries to use something unsupported.</dd>
</dl> <h3>Message flags</h3>
<p>AF_RXRPC communicates certain information by way of the message flags passed to and received from <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) and <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2).</p>
<dl> 
<dt><b>MSG_MORE</b></dt> 
<dd>This is passed to <b>sendmsg()</b> to indicate that there is more data to be transmitted as part of the request phase of a client call or the reply phase of a service operation. <b>MSG_EOR</b> <b>recvmsg()</b> sets this to indicate that the call has been terminated (the control messages must be parsed for information as to why) and that the kernel has discarded the user call ID tag. The tag may now be reused. <b>MSG_PEEK</b> This is passed to <b>recvmsg()</b> to look at the front of the message queue without removing any messages or changing the state of any outstanding calls. <b>MSG_WAITALL</b> This is passed to <b>sendmsg()</b> to instruct it not to return for a signal if it is still loading up the message queue and progress is being made at the other side in emptying it. This works around the problem of <b>sendmsg()</b> getting interrupted after partially queuing its data, but not then being able to return how much it has consumed. <b>MSG_DONTWAIT</b> This is passed to <b>recvmsg()</b> to indicate that it shouldn't wait if the message queue is empty.</dd>
</dl> <h3>Control messages</h3>
<p>AF_RXRPC communicates metadata to the caller through the ancillary data buffer (msg_control) in the messages passed to and fro using <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) and <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2). When building a control message buffer for <b>sendmsg()</b>, the RXRPC_SUPPORTED_CMSG value should be consulted to make sure that the control message type is supported.</p>
<dl> 
<dt><b>RXRPC_USER_CALL_ID</b></dt> 
<dd>The data for this is an arbitrary long integer/pointer-sized tag that represents the call to the kernel. It may, for example, hold a pointer to some userspace structure representing the call to the process. <p>[sendmsg] This is passed to <b>sendmsg()</b> when the message proposed will create a client call. It must thereafter be included in all future <b>sendmsg()</b> calls pertaining to that call.</p> <p>[recvmsg] <b>recvmsg()</b> includes the tag in all messages pertaining to a call until the final termination message is reached - which <b>recvmsg()</b> will mark by setting MSG_EOR.</p> </dd> 
<dt><b>RXRPC_ABORT</b></dt> 
<dd>The data for this is a 32-bit integer that is the abort code. <p>[sendmsg] When passed to <b>sendmsg()</b>, this causes the operation matching the tag to be aborted; this will be followed up by <b>recvmsg()</b> indicating MSG_EOR and a local error of ECONNABORTED, thereby terminating the tag.</p> <p>[recvmsg] When obtained from <b>recvmsg()</b>, this indicates that a remote abort was received from the peer and the data gives the code for that abort.</p> </dd> 
<dt><b>RXRPC_ACK</b></dt> 
<dd>[recvmsg] This conveys no data. It indicates the final acknowledgement to a service call has been received.</dd> 
<dt><b>RXRPC_NET_ERROR</b></dt> 
<dd>[recvmsg] This conveys a 32-bit integer into which the network error that terminated a call will have been placed.</dd> 
<dt><b>RXRPC_BUSY</b></dt> 
<dd>[recvmsg] This conveys no data. It indicates that the operation has been rejected because the server is busy.</dd> 
<dt><b>RXRPC_LOCAL_ERROR</b></dt> 
<dd>[recvmsg] This conveys a 32-bit integer into which the local error that terminated a call will have been placed.</dd> 
<dt><b>RXRPC_NEW_CALL</b></dt> 
<dd>[recvmsg] This conveys no data. It indicates that a new service call has arrived at a server socket and is in need of a tag. RXRPC_ACCEPT is must be used for that.</dd> 
<dt><b>RXRPC_ACCEPT</b></dt> 
<dd>The data for this is an arbitrary long integer/pointer-sized tag that represents the call to the kernel with the same semantics as for RXRPC_USER_CALL_ID. <p>[sendmsg] Supply a user call ID tag to a new service call.</p> </dd> 
<dt><b>RXRPC_EXCLUSIVE_CALL</b></dt> 
<dd>[sendmsg] Indicate that this particular call should be made on its own connection with an unshared negotiated security context. This requires no additional data.</dd> 
<dt><b>RXRPC_UPGRADE_SERVICE</b></dt> 
<dd>[sendmsg] Indicate that this call should attempt to probe the service ID on the other side to see if it gets upgraded. The answer can be found in the srx_service value of the peer address <b>recvmsg()</b> returns for this call. This requires no additional data.</dd> 
<dt><b>RXRPC_TX_LENGTH</b></dt> 
<dd>The data for this is a signed 64-bit integer. <p>[sendmsg] Specify the exact total transmit size. This allows AF_RXRPC to work out in advance how big encrypted packets are going to be (under some circumstances, there's a data length encrypted inside the packet).</p> <p>If this is set, it may allow AF_RXRPC to be more efficient at filling packets. If the wrong amount of data is given (too little or too much), then the call will be aborted.</p> </dd> 
<dt><b>RXRPC_SET_CALL_TIMEOUT</b></dt> 
<dd>The data for this is an array of 1-3 32-bit integers. <p>[sendmsg] Specify various call timeouts. The first timeout is the <i>hard</i> timeout for the call in seconds: the call will be aborted if it takes longer than this amount of time in total.</p> <p>The second timeout is the \fIidle\fP timeout for the call in milliseconds: the call will be aborted if we don't receive the next DATA packet within that amount of time during the reception phase.</p> <p>The third timeout is the \fInormal\fP timeout for the call in milliseconds: the call will be aborted if we go for that amount of time without receiving any type of packet pertaining to the call.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kafs</b>(7), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2019 Red Hat, Inc. All Rights Reserved.</p>
<p>Written by David Howells (dhowells@redhat.com)</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
