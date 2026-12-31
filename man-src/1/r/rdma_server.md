---

title: "rdma_server(1)"
name: "rdma_server"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdma_server/"
description: "rdma_server – simple RDMA CM connection and ping-pong test."
---

<p>rdma_server – simple RDMA CM connection and ping-pong test.</p> <h2>SYNOPSIS</h2>
<pre><code>rdma_server [-p port]</code></pre><h2>DESCRIPTION</h2>
<p>Uses synchronous librdmam calls to establish an RDMA connections between two nodes. This example is intended to provide a very simple coding example of how to use RDMA.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-s server_address</dt> 
<dd>Specifies the address that the rdma_server listens on. By default the server listens on any address(0.0.0.0).</dd> 
<dt>-p port</dt> 
<dd>Changes the port number that the server listens on. By default the server listens on port 7471.</dd>
</dl> <h2>NOTES</h2>
<p>Basic usage is to start rdma_server, then connect to the server using the rdma_client program.</p>
<p>Because this test maps RDMA resources to userspace, users must ensure that they have available system resources and permissions. See the libibverbs README file for additional details.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a>(7), <a href="/docs/linux/man/1-udaddy/">udaddy</a>(1), <a href="/docs/linux/man/1-mckey/">mckey</a>(1), <a href="/docs/linux/man/1-rping/">rping</a>(1), <a href="/docs/linux/man/1-rdma_client/">rdma_client</a>(1)</p>
