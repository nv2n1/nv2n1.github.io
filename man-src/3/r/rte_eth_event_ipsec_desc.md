---
title: "rte_eth_event_ipsec_desc(3)"
name: "rte_eth_event_ipsec_desc"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_event_ipsec_desc/"
description: "rte_eth_event_ipsec_desc"
---

<p>rte_eth_event_ipsec_desc</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_eth_event_ipsec_subtype subtype uint64_t metadata</p><h2>Detailed Description</h2>
<p>Descriptor for <b>RTE_ETH_EVENT_IPSEC</b> event. Used by eth dev to send extra information of the IPsec offload event.</p>
<p>Definition at line <b>4175</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_eth_event_ipsec_subtype</b> subtype</h3>
<p>Type of RTE_ETH_EVENT_IPSEC_* event</p>
<p>Definition at line <b>4177</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t metadata</h3>
<p>Event specific metadata.</p>

<p>For the following events, <i>userdata</i> registered with the <i>rte_security_session</i> would be returned as metadata,</p>

<ul> <li><b>RTE_ETH_EVENT_IPSEC_ESN_OVERFLOW</b></li> <li><b>RTE_ETH_EVENT_IPSEC_SA_TIME_EXPIRY</b></li> <li><b>RTE_ETH_EVENT_IPSEC_SA_BYTE_EXPIRY</b></li> <li><b>RTE_ETH_EVENT_IPSEC_SA_PKT_EXPIRY</b></li> <li><b>RTE_ETH_EVENT_IPSEC_SA_BYTE_HARD_EXPIRY</b></li> <li><b>RTE_ETH_EVENT_IPSEC_SA_PKT_HARD_EXPIRY</b></li>
</ul>
<p><b>See also</b></p>
<p>struct <b>rte_security_session_conf</b></p>
<p>Definition at line <b>4195</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
