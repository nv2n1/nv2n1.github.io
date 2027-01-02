---
title: "rte_table_acl_params(3)"
name: "rte_table_acl_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_acl_params/"
description: "rte_table_acl_params"
---

<p>rte_table_acl_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_acl.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name uint32_t n_rules uint32_t n_rule_fields struct rte_acl_field_def field_format [RTE_ACL_MAX_FIELDS]</p><h2>Detailed Description</h2>
<p>ACL table parameters</p>
<p>Definition at line <b>29</b> of file <b>rte_table_acl.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Name</p>
<p>Definition at line <b>31</b> of file <b>rte_table_acl.h</b>.</p> <h3>uint32_t n_rules</h3>
<p>Maximum number of ACL rules in the table</p>
<p>Definition at line <b>34</b> of file <b>rte_table_acl.h</b>.</p> <h3>uint32_t n_rule_fields</h3>
<p>Number of fields in the ACL rule specification</p>
<p>Definition at line <b>37</b> of file <b>rte_table_acl.h</b>.</p> <h3>struct <b>rte_acl_field_def</b> field_format[RTE_ACL_MAX_FIELDS]</h3>
<p>Format specification of the fields of the ACL rule</p>
<p>Definition at line <b>40</b> of file <b>rte_table_acl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
