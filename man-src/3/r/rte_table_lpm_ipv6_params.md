---
title: "rte_table_lpm_ipv6_params(3)"
name: "rte_table_lpm_ipv6_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_lpm_ipv6_params/"
description: "rte_table_lpm_ipv6_params"
---

<p>rte_table_lpm_ipv6_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_lpm_ipv6.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name uint32_t n_rules uint32_t entry_unique_size uint32_t offset</p><h2>Detailed Description</h2>
<p>LPM table parameters</p>
<p>Definition at line <b>54</b> of file <b>rte_table_lpm_ipv6.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Table name</p>
<p>Definition at line <b>56</b> of file <b>rte_table_lpm_ipv6.h</b>.</p> <h3>uint32_t n_rules</h3>
<p>Maximum number of LPM rules (i.e. IP routes)</p>
<p>Definition at line <b>59</b> of file <b>rte_table_lpm_ipv6.h</b>.</p> <h3>uint32_t entry_unique_size</h3>
<p>Number of bytes at the start of the table entry that uniquely identify the entry. Cannot be bigger than table entry size.</p>
<p>Definition at line <b>65</b> of file <b>rte_table_lpm_ipv6.h</b>.</p> <h3>uint32_t offset</h3>
<p>Byte offset within input packet meta-data where lookup key (i.e. the destination IP address) is located.</p>
<p>Definition at line <b>69</b> of file <b>rte_table_lpm_ipv6.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
