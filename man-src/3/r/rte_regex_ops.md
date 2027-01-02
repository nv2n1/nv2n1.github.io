---
title: "rte_regex_ops(3)"
name: "rte_regex_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_regex_ops/"
description: "rte_regex_ops"
---

<p>rte_regex_ops</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_regexdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t req_flags uint16_t rsp_flags uint16_t nb_actual_matches uint16_t nb_matches struct rte_mbuf * mbuf uint16_t group_id0 uint16_t group_id1 uint16_t group_id2 uint16_t group_id3 struct rte_regexdev_match matches []</p><h2>Detailed Description</h2>
<p>The generic <i></i><b>rte_regex_ops</b><i></i><b> structure to hold the RegEx attributes for enqueue and dequeue operation.</b></p>
<p>Definition at line <b>1344</b> of file <b>rte_regexdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t req_flags</h3>
<p>Request flags for the RegEx ops.</p>
<p><b>See also</b></p>
<p>RTE_REGEX_OPS_REQ_*</p>
<p>Definition at line <b>1346</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t rsp_flags</h3>
<p>Response flags for the RegEx ops.</p>
<p><b>See also</b></p>
<p>RTE_REGEX_OPS_RSP_*</p>
<p>Definition at line <b>1350</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t nb_actual_matches</h3>
<p>The total number of actual matches detected by the Regex device.</p>
<p>Definition at line <b>1354</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t nb_matches</h3>
<p>The total number of matches returned by the RegEx device for this scan. The size of <i></i><b>rte_regex_ops::matches</b><i></i><b> zero length array will be this value.</b></p>

<p><b>See also</b></p>
<p>struct <b>rte_regex_ops::matches</b>, struct <b>rte_regexdev_match</b></p>
<p>Definition at line <b>1356</b> of file <b>rte_regexdev.h</b>.</p> <h3>struct <b>rte_mbuf</b>* mbuf</h3>
<p>source mbuf, to search in.</p>
<p>Definition at line <b>1365</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t group_id0</h3>
<p>First group_id to match the rule against. At minimum one group should be valid. Behaviour is undefined non of the groups are valid.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEX_OPS_REQ_GROUP_ID0_VALID_F</b></p>
<p>Definition at line <b>1368</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t group_id1</h3>
<p>Second group_id to match the rule against.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEX_OPS_REQ_GROUP_ID1_VALID_F</b></p>
<p>Definition at line <b>1374</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t group_id2</h3>
<p>Third group_id to match the rule against.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEX_OPS_REQ_GROUP_ID2_VALID_F</b></p>
<p>Definition at line <b>1379</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint16_t group_id3</h3>
<p>Forth group_id to match the rule against.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEX_OPS_REQ_GROUP_ID3_VALID_F</b></p>
<p>Definition at line <b>1384</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint64_t user_id</h3>
<p>Application specific opaque value. An application may use this field to hold application specific value to share between dequeue and enqueue operation. Implementation should not modify this field.</p>
<p>Definition at line <b>1392</b> of file <b>rte_regexdev.h</b>.</p> <h3>void* user_ptr</h3>
<p>Pointer representation of <i>user_id</i></p>
<p>Definition at line <b>1398</b> of file <b>rte_regexdev.h</b>.</p> <h3>uint64_t cross_buf_id</h3>
<p>ID used by the RegEx device in order to support cross packet detection. This ID is returned from the RegEx device on the dequeue function. The application must send it back when calling enqueue with the following packet.</p>
<p>Definition at line <b>1404</b> of file <b>rte_regexdev.h</b>.</p> <h3>void* cross_buf_ptr</h3>
<p>Pointer representation of <i>corss_buf_id</i></p>
<p>Definition at line <b>1411</b> of file <b>rte_regexdev.h</b>.</p> <h3>struct <b>rte_regexdev_match</b> matches[]</h3>
<p>Zero length array to hold the match tuples. The struct <b>rte_regex_ops::nb_matches</b> value holds the number of elements in this array.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regex_ops::nb_matches</b></p>
<p>Definition at line <b>1416</b> of file <b>rte_regexdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
