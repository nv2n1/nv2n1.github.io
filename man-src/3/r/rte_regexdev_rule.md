---
title: "rte_regexdev_rule(3)"
name: "rte_regexdev_rule"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_regexdev_rule/"
description: "rte_regexdev_rule"
---

<p>rte_regexdev_rule</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_regexdev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_regexdev_rule_op op uint16_t group_id uint32_t rule_id const char * pcre_rule uint16_t pcre_rule_len</p><h2>Detailed Description</h2>
<p>Structure to hold a RegEx rule attributes.</p>
<p>Definition at line <b>954</b> of file <b>rte_regexdev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_regexdev_rule_op</b> op</h3>
<p>OP type of the rule either a OP_ADD or OP_DELETE.</p>
<p>Definition at line <b>955</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t group_id</h3>
<p>Group identifier to which the rule belongs to.</p>
<p>Definition at line <b>957</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint32_t rule_id</h3>
<p>Rule identifier which is returned on successful match.</p>
<p>Definition at line <b>959</b> of file <b>rte_regexdev.h</b>.</p> <h3>const char* pcre_rule</h3>
<p>Buffer to hold the PCRE rule.</p>
<p>Definition at line <b>961</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t pcre_rule_len</h3>
<p>Length of the PCRE rule.</p>
<p>Definition at line <b>963</b> of file <b>rte_regexdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
