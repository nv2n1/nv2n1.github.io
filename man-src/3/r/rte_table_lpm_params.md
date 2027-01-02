---
title: "rte_table_lpm_params(3)"
name: "rte_table_lpm_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_lpm_params/"
description: "rte_table_lpm_params"
---

<p>rte_table_lpm_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_lpm.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name uint32_t n_rules uint32_t number_tbl8s uint32_t entry_unique_size uint32_t offset</p><h2>Detailed Description</h2>
<p>LPM table parameters</p>
<p>Definition at line <b>49</b> of file <b>rte_table_lpm.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Table name</p>
<p>Definition at line <b>51</b> of file <b>rte_table_lpm.h</b>.</p> <h3>uint32_t n_rules</h3>
<p>Maximum number of LPM rules (i.e. IP routes) Number of tbl8s to allocate.</p>
<p>Definition at line <b>54</b> of file <b>rte_table_lpm.h</b>.</p> <h3>uint32_t number_tbl8s</h3>
<p>This field is currently unused.</p>
<p>Definition at line <b>57</b> of file <b>rte_table_lpm.h</b>.</p> <h3>uint32_t entry_unique_size</h3>
<p>Number of bytes at the start of the table entry that uniquely identify the entry. Cannot be bigger than table entry size.</p>
<p>Definition at line <b>64</b> of file <b>rte_table_lpm.h</b>.</p> <h3>uint32_t offset</h3>
<p>Byte offset within input packet meta-data where lookup key (i.e. the destination IP address) is located.</p>
<p>Definition at line <b>68</b> of file <b>rte_table_lpm.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
