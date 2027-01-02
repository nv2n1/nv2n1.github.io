---
title: "rte_ipsec_sa_pkt_func(3)"
name: "rte_ipsec_sa_pkt_func"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ipsec_sa_pkt_func/"
description: "rte_ipsec_sa_pkt_func"
---

<p>rte_ipsec_sa_pkt_func</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ipsec.h&gt;</code></pre><h2>Detailed Description</h2>
<p>IPsec session specific functions that will be used to:</p>
<ul> <li>prepare - for input mbufs and given IPsec session prepare crypto ops that can be enqueued into the cryptodev associated with given session (see <i>rte_ipsec_pkt_crypto_prepare</i> below for more details).</li> <li>prepare_stateless - similar to prepare, but further processing is done based on IPsec state provided by the 'state' parameter.</li> <li>process - finalize processing of packets after crypto-dev finished with them or process packets that are subjects to inline IPsec offload (see rte_ipsec_pkt_process for more details).</li>
</ul>
<p>Definition at line <b>44</b> of file <b>rte_ipsec.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
