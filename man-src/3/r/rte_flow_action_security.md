---
title: "rte_flow_action_security(3)"
name: "rte_flow_action_security"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_security/"
description: "rte_flow_action_security"
---

<p>rte_flow_action_security</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>void * security_session</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ACTION_TYPE_SECURITY</p>

<p>Perform the security action on flows matched by the pattern items according to the configuration of the security session.</p>

<p>This action modifies the payload of matched flows. For INLINE_CRYPTO, the security protocol headers and IV are fully provided by the application as specified in the flow pattern. The payload of matching packets is encrypted on egress, and decrypted and authenticated on ingress. For INLINE_PROTOCOL, the security protocol is fully offloaded to HW, providing full encapsulation and decapsulation of packets in security protocols. The flow pattern specifies both the outer security header fields and the inner packet fields. The security session specified in the action must match the pattern parameters.</p>

<p>The security session specified in the action must be created on the same port as the flow action that is being specified.</p>

<p>The ingress/egress flow attribute should match that specified in the security session if the security session supports the definition of the direction.</p>

<p>Multiple flows can be configured to use the same security session.</p>

<p>The NULL value is allowed for security session. If security session is NULL, then SPI field in ESP flow item and IP addresses in flow items 'IPv4' and 'IPv6' will be allowed to be a range. The rule thus created can enable security processing on multiple flows.</p>
<p>Definition at line <b>3600</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>void* security_session</h3>
<p>Pointer to security session structure.</p>
<p>Definition at line <b>3601</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
