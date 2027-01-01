---
title: "rte_eth_ip_reassembly_dynfield_t(3)"
name: "rte_eth_ip_reassembly_dynfield_t"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_ip_reassembly_dynfield_t/"
description: "rte_eth_ip_reassembly_dynfield_t"
---

<p>rte_eth_ip_reassembly_dynfield_t</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_mbuf * next_frag uint16_t time_spent uint16_t nb_frags</p><h2>Detailed Description</h2>
<p>In case of IP reassembly offload failure, packet will be updated with dynamic flag - RTE_MBUF_DYNFLAG_IP_REASSEMBLY_INCOMPLETE_NAME and packets will be returned without alteration. The application can retrieve the attached fragments using mbuf dynamic field RTE_MBUF_DYNFIELD_IP_REASSEMBLY_NAME.</p>
<p>Definition at line <b>5972</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_mbuf</b>* next_frag</h3>
<p>Next fragment packet. Application should fetch dynamic field of each fragment until a NULL is received and nb_frags is 0.</p>
<p>Definition at line <b>5977</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t time_spent</h3>
<p>Time spent(in ms) by HW in waiting for further fragments.</p>
<p>Definition at line <b>5979</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t nb_frags</h3>
<p>Number of more fragments attached in mbuf dynamic fields.</p>
<p>Definition at line <b>5981</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
