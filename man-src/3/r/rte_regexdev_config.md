---
title: "rte_regexdev_config(3)"
name: "rte_regexdev_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_regexdev_config/"
description: "rte_regexdev_config"
---

<p>rte_regexdev_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_regexdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t nb_max_matches uint16_t nb_queue_pairs uint32_t nb_rules_per_group uint16_t nb_groups const char * rule_db uint32_t rule_db_len uint32_t dev_cfg_flags</p><h2>Detailed Description</h2>
<p>RegEx device configuration structure</p>
<p>Definition at line <b>679</b> of file <b>rte_regexdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t nb_max_matches</h3>
<p>Maximum matches per scan configured on this device. This value cannot exceed the <i>max_matches</i> which previously provided in <b>rte_regexdev_info_get()</b>. The value 0 is allowed, in which case, value 1 used.</p>
<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::max_matches</b></p>
<p>Definition at line <b>680</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t nb_queue_pairs</h3>
<p>Number of RegEx queue pairs to configure on this device. This value cannot exceed the <i>max_queue_pairs</i> which previously provided in <b>rte_regexdev_info_get()</b>.</p>
<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::max_queue_pairs</b></p>
<p>Definition at line <b>687</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint32_t nb_rules_per_group</h3>
<p>Number of rules per group to configure on this device. This value cannot exceed the <i>max_rules_per_group</i> which previously provided in <b>rte_regexdev_info_get()</b>. The value 0 is allowed, in which case, struct <b>rte_regexdev_info::max_rules_per_group</b> used.</p>
<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::max_rules_per_group</b></p>
<p>Definition at line <b>693</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t nb_groups</h3>
<p>Number of groups to configure on this device. This value cannot exceed the <i>max_groups</i> which previously provided in <b>rte_regexdev_info_get()</b>.</p>
<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::max_groups</b></p>
<p>Definition at line <b>701</b> of file <b>rte_regexdev.h</b>.</p> <h3>const char* rule_db</h3>
<p>Import initial set of prebuilt rule database on this device. The value NULL is allowed, in which case, the device will not be configured prebuilt rule database. Application may use <b>rte_regexdev_rule_db_update()</b> or <b>rte_regexdev_rule_db_import()</b> API to update or import rule database after the <b>rte_regexdev_configure()</b>.</p>
<p><b>See also</b></p>
<p><b>rte_regexdev_rule_db_update()</b>, <b>rte_regexdev_rule_db_import()</b></p>
<p>Definition at line <b>707</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint32_t rule_db_len</h3>
<p>Length of <i>rule_db</i> buffer.</p>
<p>Definition at line <b>716</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint32_t dev_cfg_flags</h3>
<p>RegEx device configuration flags, See RTE_REGEXDEV_CFG_*</p>
<p>Definition at line <b>718</b> of file <b>rte_regexdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
