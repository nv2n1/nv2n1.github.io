---
title: "rte_eth_event_macsec_desc(3)"
name: "rte_eth_event_macsec_desc"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_event_macsec_desc/"
description: "rte_eth_event_macsec_desc"
---

<p>rte_eth_event_macsec_desc</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_eth_event_macsec_type type enum rte_eth_event_macsec_subtype subtype uint64_t metadata</p><h2>Detailed Description</h2>
<p>Descriptor for <b>RTE_ETH_EVENT_MACSEC</b> event. Used by ethdev to send extra information of the MACsec offload event.</p>
<p>Definition at line <b>4115</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_eth_event_macsec_type</b> type</h3>
<p>Type of RTE_ETH_EVENT_MACSEC_* event.</p>
<p>Definition at line <b>4117</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_event_macsec_subtype</b> subtype</h3>
<p>Type of RTE_ETH_SUBEVENT_MACSEC_* subevent.</p>
<p>Definition at line <b>4119</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t metadata</h3>
<p>Event specific metadata.</p>

<p>For the following events, <i>userdata</i> registered with the <i>rte_security_session</i> would be returned as metadata.</p>

<p><b>See also</b></p>
<p>struct <b>rte_security_session_conf</b></p>
<p>Definition at line <b>4129</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
