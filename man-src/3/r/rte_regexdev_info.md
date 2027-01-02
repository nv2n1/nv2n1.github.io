---
title: "rte_regexdev_info(3)"
name: "rte_regexdev_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_regexdev_info/"
description: "rte_regexdev_info"
---

<p>rte_regexdev_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_regexdev.h&gt;</code></pre><h3>Data Fields</h3><p>const char * driver_name struct rte_device * dev uint16_t max_matches uint16_t max_queue_pairs uint16_t max_payload_size uint16_t max_segs uint32_t max_rules_per_group uint16_t max_groups uint32_t regexdev_capa uint64_t rule_flags</p><h2>Detailed Description</h2>
<p>RegEx device information</p>
<p>Definition at line <b>602</b> of file <b>rte_regexdev.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* driver_name</h3>
<p>RegEx driver name.</p>
<p>Definition at line <b>603</b> of file <b>rte_regexdev.h</b>.</p> <h3>struct rte_device* dev</h3>
<p>Device information.</p>
<p>Definition at line <b>604</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t max_matches</h3>
<p>Maximum matches per scan supported by this device.</p>
<p>Definition at line <b>605</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t max_queue_pairs</h3>
<p>Maximum queue pairs supported by this device.</p>
<p>Definition at line <b>607</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t max_payload_size</h3>
<p>Maximum payload size for a pattern match request or scan.</p>
<p><b>See also</b></p>
<p><b>RTE_REGEXDEV_CFG_CROSS_BUFFER_SCAN_F</b></p>
<p>Definition at line <b>609</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t max_segs</h3>
<p>Maximum number of mbuf segments that can be chained together.</p>
<p>Definition at line <b>613</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint32_t max_rules_per_group</h3>
<p>Maximum rules supported per group by this device.</p>
<p>Definition at line <b>615</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t max_groups</h3>
<p>Maximum groups supported by this device.</p>
<p>Definition at line <b>617</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint32_t regexdev_capa</h3>
<p>RegEx device capabilities.</p>
<p><b>See also</b></p>
<p>RTE_REGEXDEV_CAPA_*</p>
<p>Definition at line <b>619</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint64_t rule_flags</h3>
<p>Supported compiler rule flags.</p>
<p><b>See also</b></p>
<p>RTE_REGEX_PCRE_RULE_*, struct rte_regexdev_rule::rule_flags</p>
<p>Definition at line <b>621</b> of file <b>rte_regexdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
