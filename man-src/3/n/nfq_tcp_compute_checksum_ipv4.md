---
title: "nfq_tcp_compute_checksum_ipv4(3)"
name: "nfq_tcp_compute_checksum_ipv4"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nfq_tcp_compute_checksum_ipv4/"
description: "tcp_internals – Internal TCP functions"
---

<p>tcp_internals – Internal TCP functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>void nfq_tcp_compute_checksum_ipv4 (struct tcphdr *tcph, struct iphdr *iph)
void nfq_tcp_compute_checksum_ipv6 (struct tcphdr *tcph, struct ip6_hdr *ip6h)</code></pre><h2>Detailed Description</h2>
<p>Most user-space programs will never need these.</p> <h2>Function Documentation</h2> <h3>void nfq_tcp_compute_checksum_ipv4 (struct tcphdr * tcph, struct iphdr * iph)</h3>
<p>nfq_tcp_compute_checksum_ipv4 - computes IPv4/TCP packet checksum</p>
<p><b>Parameters</b></p>
<p><i>tcph</i> pointer to the TCP header
<br/>
<i>iph</i> pointer to the IPv4 header</p>
<p><b>Note</b></p>
<p><b>nfq_tcp_mangle_ipv4()</b> invokes this function. As long as developers always use <b>nfq_tcp_mangle_ipv4</b> when changing the content of a TCP message, there is no need to call <b>nfq_tcp_compute_checksum_ipv4</b>.</p>
<p>Definition at line <b>108</b> of file <b>tcp.c</b>.</p> <h3>void nfq_tcp_compute_checksum_ipv6 (struct tcphdr * tcph, struct ip6_hdr * ip6h)</h3>
<p>nfq_tcp_compute_checksum_ipv6 - computes IPv6/TCP packet checksum</p>
<p><b>Parameters</b></p>
<p><i>tcph</i> pointer to the TCP header
<br/>
<i>ip6h</i> pointer to the IPv6 header</p>
<p><b>Note</b></p>
<p><b>nfq_tcp_mangle_ipv6()</b> invokes this function. As long as developers always use <b>nfq_tcp_mangle_ipv6</b> when changing the content of a TCP message, there is no need to call <b>nfq_tcp_compute_checksum_ipv6</b>.</p>
<p>Definition at line <b>126</b> of file <b>tcp.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
