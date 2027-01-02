---
title: "af_smc(7)"
name: "af_smc"
section: "7"
letter: "a"
url: "/docs/linux/man/7-af_smc/"
description: "AF_SMC – Sockets for SMC communication"
---

<p>AF_SMC – Sockets for SMC communication</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#define AF_SMC 43
#define SMCPROTO_SMC 0
#define SMCPROTO_SMC6 1
tcp_sockfd = socket(AF_SMC, SOCK_STREAM, SMCPROTO_SMC);
tcp_sockfd = socket(AF_SMC, SOCK_STREAM, SMCPROTO_SMC6);</code></pre><h2>DESCRIPTION</h2>
<p><i>Shared Memory Communication via RDMA</i> (SMC) is a socket over the RDMA communication protocol that allows existing TCP socket applications to transparently benefit from RDMA when exchanging data over an <i>RDMA over Converged Ethernet</i> (RoCE) network. Those networks are not routable. SMC provides host-to-host direct memory access without traditional TCP/IP processing overhead. SMC offers preservation of existing IP topology and IP security, and introduces minimal administrative and operational changes. The exploitation of SMC is transparent to TCP socket applications.</p>
<p>The new address family <b>AF_SMC</b> supports the SMC protocol on Linux. It keeps the address format of <b>AF_INET</b> and <b>AF_INET6</b> sockets and supports streaming socket types only.</p> <h3>Usage modes</h3>
<p>Two usage modes are possible:</p>
<dl> 
<dt>AF_SMC native usage</dt> 
<dd>uses the socket domain <b>AF_SMC</b> instead of <b>AF_INET</b> and <b>AF_INET6</b>. Specify <b>SMCPROTO_SMC</b> for <b>AF_INET</b> compatible socket semantics, and <b>SMC_PROTO_SMC6</b> for <b>AF_INET6</b> respectively.</dd> 
<dt>Usage of AF_INET socket applications with SMC preload library</dt> 
<dd>converts <b>AF_INET</b> and <b>AF_INET6</b> sockets to <b>AF_SMC</b> sockets. The SMC preload library is part of the SMC tools package.</dd>
</dl>
<p>SMC socket capabilities are negotiated at connection setup. If one peer is not SMC capable, further socket processing falls back to TCP usage automatically.</p> <h3>Implementation details: Links and Link Groups</h3>
<p>To run RDMA traffic to a peer, a so-called <i>link</i> is established between a local RoCE card and a remote RoCE card. To enhance availability, you can configure alternate links with automatic fail over. Primary and backup links to a certain peer are combined in a so-called <i>link</i> <i>group</i>.</p> <h3>RoCE adapter mapping: Creation of a pnet table</h3>
<p>The SMC protocol requires grouping of multiple physical networks - standard Ethernet and RoCE networks. Such groups are called <i>Physical Networks</i> (PNets). For SMC, RoCE adapter mapping is configured within a table called <b>pnet table</b>. Any available Ethernet interface can be combined with available <i>RDMA-capable network interface cards</i> (RNICs), if they belong to the same Converged Ethernet fabric. To configure RoCE Adapter mapping, you must create a pnet table. Modify the table with the smc-tools command <i>smc_pnet</i>.</p>
<p>For details see <b>smc_pnet</b>(8).</p> <h3>Displaying SMC socket state information</h3>
<p>SMC socket state information can be obtained with the smc-tools command <i>smcss</i>. For details see <b>smcss</b>(8).</p> <h3>Starting a TCP application to work with SMC</h3>
<p>To use an existing TCP application to work with SMC, use the SMC preload library. The SMC Tools package provides the command <i>smc_run</i> to convert <b>AF_INET</b> and <b>AF_INET6</b> socket calls to <b>AF_SMC</b> socket calls by means of the preload technique. For more information about the preload mechanism, see also <b><a href="/docs/linux/man/8-ld-so/">ld.so</a></b>(8).</p>
<p>Example:</p>
<dl> 
 
<dd><b>smc_run ftp</b></dd>
</dl>
<p>This command-line example starts an FTP client over SMC.</p> <h3>MTU and Infiniband data transfer</h3>
<p>Infiniband traffic may use MTU values 256, 512, 1024, 2048, or 4096. SMC determines the configured MTU size of the RoCE Ethernet port, announces this MTU size to the peer during connection start, and chooses the minimum MTU size of both peers.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7), <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7), <b>smc_chk</b>(8) <b>smc_run</b>(8), <b>smcss</b>(8), <b>smc_pnet</b>(8)</p> <h2>HISTORY</h2>
<dl> 
<dt><b>AF_SMC, version 1.0.0</b></dt> 

<dd>Initial version.</dd></dl>
