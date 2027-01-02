---
title: "grcli-ping(1)"
name: "grcli-ping"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli-ping/"
description: "grcli-ping – Send ICMP{v6} echo requests and wait for replies."
---

<p>grcli-ping – Send ICMP{v6} echo requests and wait for replies.</p> <h2>SYNOPSIS</h2>
<p>ping DEST [[count COUNT] [delay DELAY] [iface IFACE] [ident IDENT] [vrf VRF]]</p><p>Send ICMP{v6} echo requests and wait for replies.</p><h2>OPTIONS</h2>
<p><i>DEST</i></p>
<p>IP{v6} destination address.</p>
<p><i>COUNT</i></p>
<p>Number of packets to send.</p>
<p><i>DELAY</i></p>
<p>Delay in ms between icmp6 echo.</p>
<p><i>IFACE</i></p>
<p>Output interface name.</p>
<p><i>IDENT</i></p>
<p>Icmp ident field (default: random).</p>
<p><i>VRF</i></p>
<p>L3 routing domain name.</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1) <b>grcli-address</b>(1) <b>grcli-interface</b>(1) <b>grcli-route</b>(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>
