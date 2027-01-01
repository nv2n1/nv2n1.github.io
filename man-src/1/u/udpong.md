---
title: "udpong(1)"
name: "udpong"
section: "1"
letter: "u"
url: "/docs/linux/man/1-udpong/"
description: "udpong – unreliable datagram streaming over RDMA ping-pong test."
---

<p>udpong – unreliable datagram streaming over RDMA ping-pong test.</p> <h2>SYNOPSIS</h2>
<pre><code>udpong [-s server_address] [-b bind_address]
			[-B buffer_size] [-C transfer_count]
			[-S transfer_size] [-p server_port] [-T test_option]</code></pre><h2>DESCRIPTION</h2>
<p>Uses unreliable datagram streaming over RDMA protocol (rsocket) to connect and exchange data between a client and server application.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-s server_address</dt> 
<dd>The network name or IP address of the server system listening for connections. The used name or address must route over an RDMA device. This option must be specified by the client.</dd> 
<dt>-b bind_address</dt> 
<dd>The local network address to bind to.</dd> 
<dt>-B buffer_size</dt> 
<dd>Indicates the size of the send and receive network buffers.</dd> 
<dt>-C transfer_count</dt> 
<dd>The number of messages to transfer from the client to the server and back again on each iteration. (default 1000)</dd> 
<dt>-S transfer_size</dt> 
<dd>The size of each send transfer, in bytes. (default 1000)</dd> 
<dt>-p server_port</dt> 
<dd>The server's port number.</dd> 
<dt>-T test_option</dt> 
<dd>Specifies test parameters. Available options are:</dd>
</dl>
<p>s | socket - uses standard socket calls to transfer data</p>
<p>a | async - uses asynchronous operation (e.g. select / poll)</p>
<p>b | blocking - uses blocking calls</p>
<p>n | nonblocking - uses non-blocking calls</p>
<p>e | echo - server echoes all messages</p> <h2>NOTES</h2>
<p>Basic usage is to start udpong on a server system, then run udpong -s server_name on a client system. udpong will run a series of latency and bandwidth performance tests. Specifying a different transfer_count or transfer_size will run a user customized test using default values where none have been specified.</p>
<p>Because this test maps RDMA resources to userspace, users must ensure that they have available system resources and permissions. See the libibverbs README file for additional details.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a>(7)</p>
