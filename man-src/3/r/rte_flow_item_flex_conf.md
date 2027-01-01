---
title: "rte_flow_item_flex_conf(3)"
name: "rte_flow_item_flex_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_item_flex_conf/"
description: "rte_flow_item_flex_conf"
---

<p>rte_flow_item_flex_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_flow_item_flex_tunnel_mode tunnel struct rte_flow_item_flex_field next_header struct rte_flow_item_flex_field next_protocol struct rte_flow_item_flex_field * sample_data uint32_t nb_samples struct rte_flow_item_flex_link * input_link uint32_t nb_inputs struct rte_flow_item_flex_link * output_link uint32_t nb_outputs</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>Definition at line <b>2259</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_flow_item_flex_tunnel_mode</b> tunnel</h3>
<p>Specifies the flex item and tunnel relations and tells the PMD whether flex item can be used for inner, outer or both headers, or whether flex item presents the tunnel protocol itself.</p>
<p>Definition at line <b>2265</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_flow_item_flex_field</b> next_header</h3>
<p>The next header offset, it presents the network header size covered by the flex item and can be obtained with all supported offset calculating methods (fixed, dedicated field, bitmask, etc).</p>
<p>Definition at line <b>2271</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_flow_item_flex_field</b> next_protocol</h3>
<p>Specifies the next protocol field to match with link next protocol values and continue packet parsing with matching link.</p>
<p>Definition at line <b>2276</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_flow_item_flex_field</b>* sample_data</h3>
<p>The fields will be sampled and presented for explicit match with pattern in the rte_flow_flex_item. There can be multiple fields descriptors, the number should be specified by nb_samples.</p>
<p>Definition at line <b>2282</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t nb_samples</h3>
<p>Number of field descriptors in the sample_data array.</p>
<p>Definition at line <b>2284</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_flow_item_flex_link</b>* input_link</h3>
<p>Input link defines the flex item relation with preceding header. It specified the preceding item type and provides pattern to match. The flex item will continue parsing and will provide the data to flow match in case if there is the match with one of input links.</p>
<p>Definition at line <b>2292</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t nb_inputs</h3>
<p>Number of link descriptors in the input link array.</p>
<p>Definition at line <b>2294</b> of file <b>rte_flow.h</b>.</p> <h3>struct <b>rte_flow_item_flex_link</b>* output_link</h3>
<p>Output link defines the next protocol field value to match and the following protocol header to continue packet parsing. Also defines the tunnel-related behaviour.</p>
<p>Definition at line <b>2300</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t nb_outputs</h3>
<p>Number of link descriptors in the output link array.</p>
<p>Definition at line <b>2302</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
