---
title: "rte_table_lpm_key(3)"
name: "rte_table_lpm_key"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_lpm_key/"
description: "rte_table_lpm_key"
---

<p>rte_table_lpm_key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_lpm.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t ip uint8_t depth</p><h2>Detailed Description</h2>
<p>LPM table rule (i.e. route), specified as IP prefix. While the key used by the lookup operation is the destination IP address (read from the input packet meta-data), the entry add and entry delete operations work with LPM rules, with each rule covering for a multitude of lookup keys (destination IP addresses) that share the same data (next hop).</p>
<p>Definition at line <b>76</b> of file <b>rte_table_lpm.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t ip</h3>
<p>IP address</p>
<p>Definition at line <b>78</b> of file <b>rte_table_lpm.h</b>.</p> <h3>uint8_t depth</h3>
<p>IP address depth. The most significant &quot;depth&quot; bits of the IP address specify the network part of the IP address, while the rest of the bits specify the host part of the address and are ignored for the purpose of route specification.</p>
<p>Definition at line <b>84</b> of file <b>rte_table_lpm.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
