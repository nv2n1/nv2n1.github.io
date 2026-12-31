---
title: "ibacm(7)"
name: "ibacm"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ibacm/"
description: "ibacm – InfiniBand communication management assistant"
---

<p>ibacm – InfiniBand communication management assistant</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/acm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Used to resolve remote endpoint information before establishing communications over InfiniBand.</p> <h2>NOTES</h2>
<p>Th IB ACM provides scalable address and route resolution services over InfiniBand. It resolves system network names and IP addresses to InfiniBand path record data using efficient mechanisms, including caching of data.</p>
<p>The IB ACM provides information needed to establish a connection, but does not implement the communication management protocol. It provides services similar to rdma_getaddrinfo, rdma_resolve_addr, and rdma_resolve_route using IB multicast. The IB ACM does not require IPoIB or use standard naming services, such as DNS, and limits network communication, especially with the IB SA. The ib_acme utility assists in verifying what options of the ibacm service may be usable for the current fabric topology.</p>
<p>Client interactions with the ibacm service are done over sockets through a standard TCP connection. The librdmacm abstracts this interaction.</p> <h2>RETURN CODES</h2>
<dl> 
<dt>== 0</dt> 
<dd>success</dd> 
<dt>!= 0</dt> 
<dd>error</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ib_acme/">ib_acme</a>(1), ibacm(8)</p>
