---
title: "nfq_udp_compute_checksum_ipv6(3)"
name: "nfq_udp_compute_checksum_ipv6"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nfq_udp_compute_checksum_ipv6/"
description: "udp_internals – Internal UDP functions"
---

<p>udp_internals – Internal UDP functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>void nfq_udp_compute_checksum_ipv4 (struct udphdr *udph, struct iphdr *iph)
void nfq_udp_compute_checksum_ipv6 (struct udphdr *udph, struct ip6_hdr *ip6h)</code></pre><h2>Detailed Description</h2>
<p>Most user-space programs will never need these.</p> <h2>Function Documentation</h2> <h3>void nfq_udp_compute_checksum_ipv4 (struct udphdr * udph, struct iphdr * iph)</h3>
<p>nfq_udp_compute_checksum_ipv4 - sets up the UDP checksum in a UDP/IPv4 packet</p>
<p><b>Parameters</b></p>
<p><i>udph</i> pointer to the UDP header
<br/>
<i>iph</i> pointer to the IPv4 header</p>
<p><b>Note</b></p>
<p><b>nfq_udp_mangle_ipv4()</b> invokes this function. As long as developers always use <b>nfq_udp_mangle_ipv4</b> when changing the content of a UDP message, there is no need to call <b>nfq_udp_compute_checksum_ipv4</b>.</p>
<p>Definition at line <b>108</b> of file <b>udp.c</b>.</p> <h3>void nfq_udp_compute_checksum_ipv6 (struct udphdr * udph, struct ip6_hdr * ip6h)</h3>
<p>nfq_udp_compute_checksum_ipv6 - sets up the UDP checksum in a UDP/IPv6 packet</p>
<p><b>Parameters</b></p>
<p><i>udph</i> pointer to the UDP header
<br/>
<i>ip6h</i> pointer to the IPv6 header</p>
<p><b>Note</b></p>
<p><b>nfq_udp_mangle_ipv6()</b> invokes this function. As long as developers always use <b>nfq_udp_mangle_ipv6</b> when changing the content of a UDP message, there is no need to call <b>nfq_udp_compute_checksum_ipv6</b>.</p>
<p>Definition at line <b>126</b> of file <b>udp.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
