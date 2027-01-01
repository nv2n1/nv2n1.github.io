---
title: "rte_acl_config(3)"
name: "rte_acl_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_acl_config/"
description: "rte_acl_config"
---

<p>rte_acl_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_acl.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t num_categories uint32_t num_fields struct rte_acl_field_def defs [RTE_ACL_MAX_FIELDS] size_t max_size</p><h2>Detailed Description</h2>
<p>ACL build configuration. Defines the fields of an ACL trie and number of categories to build with.</p>
<p>Definition at line <b>64</b> of file <b>rte_acl.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t num_categories</h3>
<p>Number of categories to build with.</p>
<p>Definition at line <b>65</b> of file <b>rte_acl.h</b>.</p> <h3>uint32_t num_fields</h3>
<p>Number of field definitions.</p>
<p>Definition at line <b>66</b> of file <b>rte_acl.h</b>.</p> <h3>struct <b>rte_acl_field_def</b> defs[RTE_ACL_MAX_FIELDS]</h3>
<p>array of field definitions.</p>
<p>Definition at line <b>67</b> of file <b>rte_acl.h</b>.</p> <h3>size_t max_size</h3>
<p>max memory limit for internal run-time structures.</p>
<p>Definition at line <b>69</b> of file <b>rte_acl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
