---
title: "rte_table_acl_ops(3)"
name: "rte_table_acl_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_acl_ops/"
description: "rte_table_acl.h"
---

<p>rte_table_acl.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include 'rte_acl.h'
#include 'rte_table.h'</code></pre><h3>Data Structures</h3><p>struct rte_table_acl_params struct rte_table_acl_rule_add_params struct rte_table_acl_rule_delete_params</p><h3>Variables</h3><p>struct rte_table_ops rte_table_acl_ops</p><h2>Detailed Description</h2>
<p>RTE Table ACL</p>

<p>This table uses the Access Control List (ACL) algorithm to uniquely associate data to lookup keys.</p>

<p>Use-cases: Firewall rule database, etc.</p>
<p>Definition in file <b>rte_table_acl.h</b>.</p> <h2>Variable Documentation</h2> <h3>struct <b>rte_table_ops</b> rte_table_acl_ops [extern]</h3>
<p>ACL table operations</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
