---
title: "rte_node_ip4_reassembly_cfg(3)"
name: "rte_node_ip4_reassembly_cfg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_node_ip4_reassembly_cfg/"
description: "rte_node_ip4_reassembly_cfg"
---

<p>rte_node_ip4_reassembly_cfg</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_node_ip4_api.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_ip_frag_tbl * tbl struct rte_ip_frag_death_row * dr rte_node_t node_id</p><h2>Detailed Description</h2>
<p>Reassembly configure structure.</p>
<p><b>See also</b></p>
<p><b>rte_node_ip4_reassembly_configure</b></p>
<p>Definition at line <b>66</b> of file <b>rte_node_ip4_api.h</b>.</p> <h2>Field Documentation</h2> <h3>struct rte_ip_frag_tbl* tbl</h3>
<p>Reassembly fragmentation table.</p>
<p>Definition at line <b>67</b> of file <b>rte_node_ip4_api.h</b>.</p> <h3>struct <b>rte_ip_frag_death_row</b>* dr</h3>
<p>Reassembly deathrow table.</p>
<p>Definition at line <b>69</b> of file <b>rte_node_ip4_api.h</b>.</p> <h3><b>rte_node_t</b> node_id</h3>
<p>Node identifier to configure.</p>
<p>Definition at line <b>71</b> of file <b>rte_node_ip4_api.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
