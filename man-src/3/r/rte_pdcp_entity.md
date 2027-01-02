---
title: "rte_pdcp_entity(3)"
name: "rte_pdcp_entity"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pdcp_entity/"
description: "rte_pdcp_entity"
---

<p>rte_pdcp_entity</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pdcp.h&gt;</code></pre><h3>Data Fields</h3><p>rte_pdcp_pre_p_t pre_process rte_pdcp_post_p_t post_process uint32_t max_pkt_cache</p><h2>Detailed Description</h2>
<p>PDCP entity.</p>

<p>4.2.2 PDCP entities</p>

<p>The PDCP entities are located in the PDCP sublayer. Several PDCP entities may be defined for a UE. Each PDCP entity is carrying the data of one radio bearer. A PDCP entity is associated either to the control plane or the user plane depending on which radio bearer it is carrying data for.</p>
<p>Definition at line <b>48</b> of file <b>rte_pdcp.h</b>.</p> <h2>Field Documentation</h2> <h3>rte_pdcp_pre_p_t pre_process</h3>
<p>Entity specific pre-process handle.</p>
<p>Definition at line <b>50</b> of file <b>rte_pdcp.h</b>.</p> <h3>rte_pdcp_post_p_t post_process</h3>
<p>Entity specific post-process handle.</p>
<p>Definition at line <b>52</b> of file <b>rte_pdcp.h</b>.</p> <h3>uint32_t max_pkt_cache</h3>
<p>PDCP entities may hold packets for purposes of in-order delivery (in case of receiving PDCP entity) and re-transmission (in case of transmitting PDCP entity).</p>

<p>The field 'max_pkt_cache' would be used to indicate the maximum number of packets that may be cached in an entity at any point of time. When application provides buffers to receive packets from PDCP entity, the size of the buffer should be such that it can hold additionally 'max_pkt_cache' number of packets.</p>
<p>Definition at line <b>64</b> of file <b>rte_pdcp.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
