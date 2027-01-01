---
title: "rte_flow_pattern_template_attr(3)"
name: "rte_flow_pattern_template_attr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_pattern_template_attr/"
description: "rte_flow_pattern_template_attr"
---

<p>rte_flow_pattern_template_attr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t relaxed_matching:1 uint32_t ingress:1 uint32_t egress:1 uint32_t transfer:1</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Flow pattern template attributes.</p>
<p>Definition at line <b>5691</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t relaxed_matching</h3>
<p>Relaxed matching policy.</p>
<ul> <li>If 1, matching is performed only on items with the mask member set and matching on protocol layers specified without any masks is skipped.</li> <li>If 0, matching on protocol layers specified without any masks is done as well. This is the standard behaviour of Flow API now.</li>
</ul>
<p>Definition at line <b>5699</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t ingress</h3>
<p>Flow direction for the pattern template. At least one direction must be specified. Pattern valid for rules applied to ingress traffic.</p>
<p>Definition at line <b>5705</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t egress</h3>
<p>Pattern valid for rules applied to egress traffic.</p>
<p>Definition at line <b>5707</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t transfer</h3>
<p>Pattern valid for rules applied to transfer traffic.</p>
<p>Definition at line <b>5709</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
