---
title: "rte_flow_action_ipv6_ext_push(3)"
name: "rte_flow_action_ipv6_ext_push"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_ipv6_ext_push/"
description: "rte_flow_action_ipv6_ext_push"
---

<p>rte_flow_action_ipv6_ext_push</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t * data size_t size uint8_t type</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice.</p>
<p>RTE_FLOW_ACTION_TYPE_IPV6_EXT_PUSH</p>

<p>Valid flow definition for RTE_FLOW_ACTION_TYPE_IPV6_EXT_PUSH include:</p>

<dl> 
<dt>•</dt> 
<dd>IPV6_EXT TYPE / IPV6_EXT_HEADER_IN_TYPE / END</dd>
</dl>
<p>The data must be added as the last IPv6 extension.</p>
<p>Definition at line <b>3828</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t* data</h3>
<p>IPv6 extension header data.</p>
<p>Definition at line <b>3829</b> of file <b>rte_flow.h</b>.</p> <h3>size_t size</h3>
<p>Size (in bytes) of data.</p>
<p>Definition at line <b>3830</b> of file <b>rte_flow.h</b>.</p> <h3>uint8_t type</h3>
<p>Type of IPv6 extension.</p>
<p>Definition at line <b>3831</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
