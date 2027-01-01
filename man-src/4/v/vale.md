---
title: "vale(4)"
name: "vale"
section: "4"
letter: "v"
url: "/docs/linux/man/4-vale/"
description: "vale – a very fast Virtual Local Ethernet using the netmap API"
---

<p><code>vale</code> – a very fast Virtual Local Ethernet using the netmap API</p> <h2>SYNOPSIS</h2>
<pre><code>device netmap</code></pre><h2>DESCRIPTION</h2>
<p><code>vale</code> is a feature of the netmap(4) module that implements multiple Virtual switches that can be used to interconnect netmap clients, including traffic sources and sinks, packet forwarders, userspace firewalls, and so on.</p>
<p><code>vale</code> is implemented completely in software, and is extremely fast. On a modern machine it can move almost 20 Million packets per second (Mpps) per core with small frames, and about 70 Gbit/s with 1500 byte frames.</p> <h2>OPERATION</h2>
<p><code>vale</code> dynamically creates switches and ports as clients connect to it using the netmap(4) API.</p>
<p><code>vale</code> ports are named valeSSS:PPP where vale is the prefix indicating a VALE switch rather than a standard interface, SSS indicates a specific switch (the colon is a separator), and PPP indicates a port within the switch. Both SSS and PPP have the form [0-9a-zA-Z_]+ , the string cannot exceed IFNAMSIZ characters, and PPP cannot be the name of any existing OS network interface.</p>
<p>See netmap(4) for details on the API.</p> <h3>LIMITS</h3>
<p><code>vale</code> currently supports up to 8 switches, with 254 ports per switch.</p> <h2>SYSCTL VARIABLES</h2>
<p>See netmap(4) for a list of sysctl variables that affect <code>vale</code> bridges.</p> <h2>EXAMPLES</h2>
<p>Create one switch, with a traffic generator connected to one port, and a netmap-enabled tcpdump instance on another port:</p> <pre>tcpdump -ni valea:1 &amp;
pkt-gen  -i valea:0 -f tx &amp;</pre> <p>Create two switches, each connected to two qemu machines on different ports.</p> <pre>qemu -net nic -net netmap,ifname=vale1:a ... &amp;
qemu -net nic -net netmap,ifname=vale1:b ... &amp;
qemu -net nic -net netmap,ifname=vale2:c ... &amp;
qemu -net nic -net netmap,ifname=vale2:d ... &amp;</pre> <h2>SEE ALSO</h2>
<p>netmap(4)</p>
<p>Luigi Rizzo, Giuseppe Lettieri: VALE, a switched ethernet for virtual machines, June 2012, http://info.iet.unipi.it/~luigi/vale/</p> <h2>AUTHORS</h2>
<p>The <code>vale</code> switch was designed and implemented in 2012 by Luigi Rizzo and Giuseppe Lettieri at the Universita` di Pisa.</p>
<p><code>vale</code> was funded by the European Commission within FP7 Projects CHANGE (257422) and OPENLAB (287581).</p>
