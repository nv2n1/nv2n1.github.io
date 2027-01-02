---
title: "rte_table_acl_rule_add_params(3)"
name: "rte_table_acl_rule_add_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_acl_rule_add_params/"
description: "rte_table_acl_rule_add_params"
---

<p>rte_table_acl_rule_add_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_acl.h&gt;</code></pre><h3>Data Fields</h3><p>int32_t priority struct rte_acl_field field_value [RTE_ACL_MAX_FIELDS]</p><h2>Detailed Description</h2>
<p>ACL rule specification for entry add operation</p>
<p>Definition at line <b>44</b> of file <b>rte_table_acl.h</b>.</p> <h2>Field Documentation</h2> <h3>int32_t priority</h3>
<p>ACL rule priority, with 0 as the highest priority</p>
<p>Definition at line <b>46</b> of file <b>rte_table_acl.h</b>.</p> <h3>struct <b>rte_acl_field</b> field_value[RTE_ACL_MAX_FIELDS]</h3>
<p>Values for the fields of the ACL rule to be added to the table</p>
<p>Definition at line <b>49</b> of file <b>rte_table_acl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
