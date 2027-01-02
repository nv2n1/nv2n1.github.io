---
title: "rte_regexdev_match(3)"
name: "rte_regexdev_match"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_regexdev_match/"
description: "rte_regexdev_match"
---

<p>rte_regexdev_match</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_regexdev.h&gt;</code></pre><h2>Detailed Description</h2>
<p>The generic <i></i><b>rte_regexdev_match</b><i></i><b> structure to hold the RegEx match attributes.</b></p>
<p><b>See also</b></p>
<p>struct <b>rte_regex_ops::matches</b></p>
<p>Definition at line <b>1245</b> of file <b>rte_regexdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t rule_id</h3>
<p>Rule identifier to which the pattern matched.</p>
<p><b>See also</b></p>
<p>struct <b>rte_regexdev_rule::rule_id</b></p>
<p>Definition at line <b>1249</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint32_t group_id</h3>
<p>Group identifier of the rule which the pattern matched.</p>
<p><b>See also</b></p>
<p>struct <b>rte_regexdev_rule::group_id</b></p>
<p>Definition at line <b>1253</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t start_offset</h3>
<p>Starting Byte Position for matched rule.</p>
<p>Definition at line <b>1257</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t len</h3>
<p>Length of match in bytes</p>
<p>Definition at line <b>1260</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t end_offset</h3>
<p>The end offset of the match. In case MATCH_AS_END configuration is enabled.</p>
<p><b>See also</b></p>
<p>RTE_REGEXDEV_CFG_MATCH_AS_END</p>
<p>Definition at line <b>1262</b> of file <b>rte_regexdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
