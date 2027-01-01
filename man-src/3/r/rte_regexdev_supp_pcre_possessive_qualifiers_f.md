---
title: "RTE_REGEXDEV_SUPP_PCRE_POSSESSIVE_QUALIFIERS_F(3)"
name: "rte_regexdev_supp_pcre_possessive_qualifiers_f"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_regexdev_supp_pcre_possessive_qualifiers_f/"
description: "rte_regexdev.h"
---

<p>rte_regexdev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compat.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_dev.h&gt;
#include &lt;rte_mbuf.h&gt;
#include 'rte_regexdev_core.h'</code></pre><h3>Data Structures</h3><p>struct rte_regexdev_info struct rte_regexdev_config struct rte_regexdev_qp_conf struct rte_regexdev_rule struct rte_regexdev_xstats_map struct rte_regexdev_match struct rte_regex_ops</p><h3>Macros</h3><pre><code>#define RTE_REGEXDEV_CAPA_RUNTIME_COMPILATION_F (1ULL &lt;&lt; 0)
#define RTE_REGEXDEV_CAPA_SUPP_PCRE_START_ANCHOR_F (1ULL &lt;&lt; 1)
#define RTE_REGEXDEV_CAPA_SUPP_PCRE_ATOMIC_GROUPING_F (1ULL &lt;&lt; 2)
#define RTE_REGEXDEV_SUPP_PCRE_BACKTRACKING_CTRL_F (1ULL &lt;&lt; 3)
#define RTE_REGEXDEV_SUPP_PCRE_CALLOUTS_F (1ULL &lt;&lt; 4)
#define RTE_REGEXDEV_SUPP_PCRE_BACKREFERENCE_F (1ULL &lt;&lt; 5)
#define RTE_REGEXDEV_SUPP_PCRE_GREEDY_F (1ULL &lt;&lt; 6)
#define RTE_REGEXDEV_SUPP_PCRE_MATCH_ALL_F (1ULL &lt;&lt; 7)
#define RTE_REGEXDEV_SUPP_PCRE_LOOKAROUND_ASRT_F (1ULL &lt;&lt; 8)
#define RTE_REGEXDEV_SUPP_PCRE_MATCH_POINT_RST_F (1ULL &lt;&lt; 9)
#define RTE_REGEXDEV_SUPP_NEWLINE_CONVENTIONS_F (1ULL &lt;&lt; 10)
#define RTE_REGEXDEV_SUPP_PCRE_NEWLINE_SEQ_F (1ULL &lt;&lt; 11)
#define RTE_REGEXDEV_SUPP_PCRE_POSSESSIVE_QUALIFIERS_F (1ULL &lt;&lt; 12)
#define RTE_REGEXDEV_SUPP_PCRE_SUBROUTINE_REFERENCES_F (1ULL &lt;&lt; 13)
#define RTE_REGEXDEV_SUPP_PCRE_UTF_8_F (1ULL &lt;&lt; 14)
#define RTE_REGEXDEV_SUPP_PCRE_UTF_16_F (1ULL &lt;&lt; 15)
#define RTE_REGEXDEV_SUPP_PCRE_UTF_32_F (1ULL &lt;&lt; 16)
#define RTE_REGEXDEV_SUPP_PCRE_WORD_BOUNDARY_F (1ULL &lt;&lt; 17)
#define RTE_REGEXDEV_SUPP_PCRE_FORWARD_REFERENCES_F (1ULL &lt;&lt; 18)
#define RTE_REGEXDEV_SUPP_MATCH_AS_END_F (1ULL &lt;&lt; 19)
#define RTE_REGEXDEV_SUPP_CROSS_BUFFER_F (1ULL &lt;&lt; 20)
#define RTE_REGEXDEV_SUPP_MATCH_ALL_F (1ULL &lt;&lt; 21)
#define RTE_REGEXDEV_CAPA_QUEUE_PAIR_OOS_F (1ULL &lt;&lt; 22)
#define RTE_REGEX_PCRE_RULE_ALLOW_EMPTY_F (1ULL &lt;&lt; 0)
#define RTE_REGEX_PCRE_RULE_ANCHORED_F (1ULL &lt;&lt; 1)
#define RTE_REGEX_PCRE_RULE_CASELESS_F (1ULL &lt;&lt; 2)
#define RTE_REGEX_PCRE_RULE_DOTALL_F (1ULL &lt;&lt; 3)
#define RTE_REGEX_PCRE_RULE_DUPNAMES_F (1ULL &lt;&lt; 4)
#define RTE_REGEX_PCRE_RULE_EXTENDED_F (1ULL &lt;&lt; 5)
#define RTE_REGEX_PCRE_RULE_MATCH_UNSET_BACKREF_F (1ULL &lt;&lt; 6)
#define RTE_REGEX_PCRE_RULE_MULTILINE_F (1ULL &lt;&lt; 7)
#define RTE_REGEX_PCRE_RULE_NO_AUTO_CAPTURE_F (1ULL &lt;&lt; 8)
#define RTE_REGEX_PCRE_RULE_UCP_F (1ULL &lt;&lt; 9)
#define RTE_REGEX_PCRE_RULE_UNGREEDY_F (1ULL &lt;&lt; 10)
#define RTE_REGEX_PCRE_RULE_UTF_F (1ULL &lt;&lt; 11)
#define RTE_REGEX_PCRE_RULE_NEVER_BACKSLASH_C_F (1ULL &lt;&lt; 12)
#define RTE_REGEXDEV_CFG_CROSS_BUFFER_SCAN_F (1ULL &lt;&lt; 0)
#define RTE_REGEXDEV_CFG_MATCH_AS_END_F (1ULL &lt;&lt; 1)
#define RTE_REGEXDEV_CFG_MATCH_ALL_F (1ULL &lt;&lt; 2)
#define RTE_REGEX_QUEUE_PAIR_CFG_OOS_F (1ULL &lt;&lt; 0)
#define RTE_REGEXDEV_XSTATS_NAME_SIZE 64
#define RTE_REGEX_OPS_REQ_GROUP_ID0_VALID_F (1 &lt;&lt; 0)
#define RTE_REGEX_OPS_REQ_GROUP_ID1_VALID_F (1 &lt;&lt; 1)
#define RTE_REGEX_OPS_REQ_GROUP_ID2_VALID_F (1 &lt;&lt; 2)
#define RTE_REGEX_OPS_REQ_GROUP_ID3_VALID_F (1 &lt;&lt; 3)
#define RTE_REGEX_OPS_REQ_STOP_ON_MATCH_F (1 &lt;&lt; 4)
#define RTE_REGEX_OPS_REQ_MATCH_HIGH_PRIORITY_F (1 &lt;&lt; 5)
#define RTE_REGEX_OPS_RSP_PMI_SOJ_F (1 &lt;&lt; 0)
#define RTE_REGEX_OPS_RSP_PMI_EOJ_F (1 &lt;&lt; 1)
#define RTE_REGEX_OPS_RSP_MAX_SCAN_TIMEOUT_F (1 &lt;&lt; 2)
#define RTE_REGEX_OPS_RSP_MAX_MATCH_F (1 &lt;&lt; 3)
#define RTE_REGEX_OPS_RSP_MAX_PREFIX_F (1 &lt;&lt; 4)
#define RTE_REGEX_OPS_RSP_RESOURCE_LIMIT_REACHED_F (1 &lt;&lt; 4)</code></pre><h3>Typedefs</h3><pre><code>typedef void(* regexdev_stop_flush_t) (uint8_t dev_id, uint16_t qp_id, struct rte_regex_ops *op)</code></pre><h3>Enumerations</h3><p>enum rte_regexdev_attr_id { RTE_REGEXDEV_ATTR_SOCKET_ID, RTE_REGEXDEV_ATTR_MAX_MATCHES, RTE_REGEXDEV_ATTR_MAX_SCAN_TIMEOUT, RTE_REGEXDEV_ATTR_MAX_PREFIX } enum rte_regexdev_rule_op { RTE_REGEX_RULE_OP_ADD, RTE_REGEX_RULE_OP_REMOVE }</p><h3>Functions</h3><pre><code>__rte_experimental int rte_regexdev_is_valid_dev (uint16_t dev_id)
__rte_experimental uint8_t rte_regexdev_count (void)
__rte_experimental int rte_regexdev_get_dev_id (const char *name)
__rte_experimental int rte_regexdev_info_get (uint8_t dev_id, struct rte_regexdev_info *dev_info)
__rte_experimental int rte_regexdev_configure (uint8_t dev_id, const struct rte_regexdev_config *cfg)
__rte_experimental int rte_regexdev_queue_pair_setup (uint8_t dev_id, uint16_t queue_pair_id, const struct rte_regexdev_qp_conf *qp_conf)
__rte_experimental int rte_regexdev_start (uint8_t dev_id)
__rte_experimental int rte_regexdev_stop (uint8_t dev_id)
__rte_experimental int rte_regexdev_close (uint8_t dev_id)
__rte_experimental int rte_regexdev_attr_get (uint8_t dev_id, enum rte_regexdev_attr_id attr_id, void *attr_value)
__rte_experimental int rte_regexdev_attr_set (uint8_t dev_id, enum rte_regexdev_attr_id attr_id, const void *attr_value)
__rte_experimental int rte_regexdev_rule_db_update (uint8_t dev_id, const struct rte_regexdev_rule *rules, uint32_t nb_rules)
__rte_experimental int rte_regexdev_rule_db_compile_activate (uint8_t dev_id)
__rte_experimental int rte_regexdev_rule_db_import (uint8_t dev_id, const char *rule_db, uint32_t rule_db_len)
__rte_experimental int rte_regexdev_rule_db_export (uint8_t dev_id, char *rule_db)
__rte_experimental int rte_regexdev_xstats_names_get (uint8_t dev_id, struct rte_regexdev_xstats_map *xstats_map)
__rte_experimental int rte_regexdev_xstats_get (uint8_t dev_id, const uint16_t *ids, uint64_t *values, uint16_t nb_values)
__rte_experimental int rte_regexdev_xstats_by_name_get (uint8_t dev_id, const char *name, uint16_t *id, uint64_t *value)
__rte_experimental int rte_regexdev_xstats_reset (uint8_t dev_id, const uint16_t *ids, uint16_t nb_ids)
__rte_experimental int rte_regexdev_selftest (uint8_t dev_id)
__rte_experimental int rte_regexdev_dump (uint8_t dev_id, FILE *f)
static __rte_experimental uint16_t rte_regexdev_enqueue_burst (uint8_t dev_id, uint16_t qp_id, struct rte_regex_ops **ops, uint16_t nb_ops)
static __rte_experimental uint16_t rte_regexdev_dequeue_burst (uint8_t dev_id, uint16_t qp_id, struct rte_regex_ops **ops, uint16_t nb_ops)</code></pre><h2>Detailed Description</h2>
<p>RTE RegEx Device API</p>

<p>Defines RTE RegEx Device APIs for RegEx operations and its provisioning.</p>

<p>The RegEx Device API is composed of two parts:</p>

<ul> <li>The application-oriented RegEx API that includes functions to setup a RegEx device (configure it, setup its queue pairs and start it), update the rule database and so on.</li> <li>The driver-oriented RegEx API that exports a function allowing a RegEx poll Mode Driver (PMD) to simultaneously register itself as a RegEx device driver.</li>
</ul>
<p>RegEx device components and definitions:</p>

<pre>+-----------------+
|                 |
|                 o---------+    rte_regexdev_[en|de]queue_burst()
|   PCRE based    o------+  |               |
|  RegEx pattern  |      |  |  +--------+   |
| matching engine o------+--+--o        |   |    +------+
|                 |      |  |  | queue  |&lt;==o===&gt;|Core 0|
|                 o----+ |  |  | pair 0 |        |      |
|                 |    | |  |  +--------+        +------+
+-----------------+    | |  |
       ^               | |  |  +--------+
       |               | |  |  |        |        +------+
       |               | +--+--o queue  |&lt;======&gt;|Core 1|
   Rule|Database       |    |  | pair 1 |        |      |
+------+----------+    |    |  +--------+        +------+
|     Group 0     |    |    |
| +-------------+ |    |    |  +--------+        +------+
| | Rules 0..n  | |    |    |  |        |        |Core 2|
| +-------------+ |    |    +--o queue  |&lt;======&gt;|      |
|     Group 1     |    |       | pair 2 |        +------+
| +-------------+ |    |       +--------+
| | Rules 0..n  | |    |
| +-------------+ |    |       +--------+
|     Group 2     |    |       |        |        +------+
| +-------------+ |    |       | queue  |&lt;======&gt;|Core n|
| | Rules 0..n  | |    +-------o pair n |        |      |
| +-------------+ |            +--------+        +------+
|     Group n     |
| +-------------+ |&lt;-------rte_regexdev_rule_db_update()
| |             | |&lt;-------rte_regexdev_rule_db_compile_activate()
| | Rules 0..n  | |&lt;-------rte_regexdev_rule_db_import()
| +-------------+ |-------&gt;rte_regexdev_rule_db_export()
+-----------------+
</pre>
<p>RegEx: A regular expression is a concise and flexible means for matching strings of text, such as particular characters, words, or patterns of characters. A common abbreviation for this is “RegEx”.</p>

<p>RegEx device: A hardware or software-based implementation of RegEx device API for PCRE based pattern matching syntax and semantics.</p>

<p>PCRE RegEx syntax and semantics specification: http://regexkit.sourceforge.net/Documentation/pcre/pcrepattern.html</p>

<p>RegEx queue pair: Each RegEx device should have one or more queue pair to transmit a burst of pattern matching request and receive a burst of receive the pattern matching response. The pattern matching request/response embedded in <i></i><b>rte_regex_ops</b><i></i><b> structure.</b></p>

<p>Rule: A pattern matching rule expressed in PCRE RegEx syntax along with Match ID and Group ID to identify the rule upon the match.</p>

<p>Rule database: The RegEx device accepts regular expressions and converts them into a compiled rule database that can then be used to scan data. Compilation allows the device to analyze the given pattern(s) and pre-determine how to scan for these patterns in an optimized fashion that would be far too expensive to compute at run-time. A rule database contains a set of rules that compiled in device specific binary form.</p>

<p>Match ID or Rule ID: A unique identifier provided at the time of rule creation for the application to identify the rule upon match.</p>

<p>Group ID: Group of rules can be grouped under one group ID to enable rule isolation and effective pattern matching. A unique group identifier provided at the time of rule creation for the application to identify the rule upon match.</p>

<p>Scan: A pattern matching request through <i>enqueue</i> API.</p>

<p>It may possible that a given RegEx device may not support all the features of PCRE. The application may probe unsupported features through struct rte_regexdev_info::pcre_unsup_flags</p>

<p>By default, all the functions of the RegEx Device API exported by a PMD are lock-free functions which assume to not be invoked in parallel on different logical cores to work on the same target object. For instance, the dequeue function of a PMD cannot be invoked in parallel on two logical cores to operates on same RegEx queue pair. Of course, this function can be invoked in parallel by different logical core on different queue pair. It is the responsibility of the upper level application to enforce this rule.</p>

<p>In all functions of the RegEx API, the RegEx device is designated by an integer &gt;= 0 named the device identifier <i>dev_id</i></p>

<p>At the RegEx driver level, RegEx devices are represented by a generic data structure of type <i>rte_regexdev</i>.</p>

<p>RegEx devices are dynamically registered during the PCI/SoC device probing phase performed at EAL initialization time. When a RegEx device is being probed, a <i>rte_regexdev</i> structure and a new device identifier are allocated for that device. Then, the regexdev_init() function supplied by the RegEx driver matching the probed device is invoked to properly initialize the device.</p>

<p>The role of the device init function consists of resetting the hardware or software RegEx driver implementations.</p>

<p>If the device init operation is successful, the correspondence between the device identifier assigned to the new device and its associated <i>rte_regexdev</i> structure is effectively registered. Otherwise, both the <i>rte_regexdev</i> structure and the device identifier are freed.</p>

<p>The functions exported by the application RegEx API to setup a device designated by its device identifier must be invoked in the following order:</p>
<ul> <li><b>rte_regexdev_configure()</b></li> <li><b>rte_regexdev_queue_pair_setup()</b></li> <li><b>rte_regexdev_start()</b></li>
</ul>
<p>Then, the application can invoke, in any order, the functions exported by the RegEx API to enqueue pattern matching job, dequeue pattern matching response, get the stats, update the rule database, get/set device attributes and so on</p>

<p>If the application wants to change the configuration (i.e. call <b>rte_regexdev_configure()</b> or <b>rte_regexdev_queue_pair_setup()</b>), it must call <b>rte_regexdev_stop()</b> first to stop the device and then do the reconfiguration before calling <b>rte_regexdev_start()</b> again. The enqueue and dequeue functions should not be invoked when the device is stopped.</p>

<p>Finally, an application can close a RegEx device by invoking the <b>rte_regexdev_close()</b> function.</p>

<p>Each function of the application RegEx API invokes a specific function of the PMD that controls the target device designated by its device identifier.</p>

<p>For this purpose, all device-specific functions of a RegEx driver are supplied through a set of pointers contained in a generic structure of type <i>regexdev_ops</i>. The address of the <i>regexdev_ops</i> structure is stored in the <i>rte_regexdev</i> structure by the device init function of the RegEx driver, which is invoked during the PCI/SoC device probing phase, as explained earlier.</p>

<p>In other words, each function of the RegEx API simply retrieves the <i>rte_regexdev</i> structure associated with the device identifier and performs an indirect invocation of the corresponding driver function supplied in the <i>regexdev_ops</i> structure of the <i>rte_regexdev</i> structure.</p>

<p>For performance reasons, the address of the fast-path functions of the RegEx driver is not contained in the <i>regexdev_ops</i> structure. Instead, they are directly stored at the beginning of the <i>rte_regexdev</i> structure to avoid an extra indirect memory access during their invocation.</p>

<p>RTE RegEx device drivers do not use interrupts for enqueue or dequeue operation. Instead, RegEx drivers export Poll-Mode enqueue and dequeue functions to applications.</p>

<p>The <i>enqueue</i> operation submits a burst of RegEx pattern matching request to the RegEx device and the <i>dequeue</i> operation gets a burst of pattern matching response for the ones submitted through <i>enqueue</i> operation.</p>

<p>Typical application utilisation of the RegEx device API will follow the following programming flow.</p>

<ul> <li><b>rte_regexdev_configure()</b></li> <li><b>rte_regexdev_queue_pair_setup()</b></li> <li><b>rte_regexdev_rule_db_update()</b> Needs to invoke if precompiled rule database not provided in <b>rte_regexdev_config::rule_db</b> for <b>rte_regexdev_configure()</b> and/or application needs to update rule database.</li> <li><b>rte_regexdev_rule_db_compile_activate()</b> Needs to invoke if rte_regexdev_rule_db_update function was used.</li> <li>Create or reuse exiting mempool for <i></i><b>rte_regex_ops</b><i></i><b> objects.</b></li> <li><b>rte_regexdev_start()</b></li> <li><b>rte_regexdev_enqueue_burst()</b></li> <li><b>rte_regexdev_dequeue_burst()</b></li>
</ul>
<p>Definition in file <b>rte_regexdev.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_REGEXDEV_CAPA_RUNTIME_COMPILATION_F (1ULL &lt;&lt; 0)</h3>
<p>RegEx device does support compiling the rules at runtime unlike loading only the pre-built rule database using struct <b>rte_regexdev_config::rule_db</b> in <b>rte_regexdev_configure()</b></p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_config::rule_db</b>, <b>rte_regexdev_configure()</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p> <p>Definition at line <b>273</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_CAPA_SUPP_PCRE_START_ANCHOR_F (1ULL &lt;&lt; 1)</h3>
<p>RegEx device support PCRE Anchor to start of match flag. Example RegEx is /\Gfoo\d/. Here \G asserts position at the end of the previous match or the start of the string for the first match. This position will change each time the RegEx is applied to the subject string. If the RegEx is applied to foo1foo2Zfoo3 the first two matches will be successful for foo1foo2 and fail for Zfoo3.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>282</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_CAPA_SUPP_PCRE_ATOMIC_GROUPING_F (1ULL &lt;&lt; 2)</h3>
<p>RegEx device support PCRE Atomic grouping. Atomic groups are represented by (?&gt;). An atomic group is a group that, when the RegEx engine exits from it, automatically throws away all backtracking positions remembered by any tokens inside the group. Example RegEx is a(?&gt;bc|b)c if the given patterns are abc and abcc then a(bc|b)c matches both where as a(?&gt;bc|b)c matches only abcc because atomic groups don't allow backtracking back to b.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>293</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_BACKTRACKING_CTRL_F (1ULL &lt;&lt; 3)</h3>
<p>RegEx device support PCRE backtracking control verbs. Some examples of backtracking verbs are (*COMMIT), (*ACCEPT), (*FAIL), (*SKIP), (*PRUNE).</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>305</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_CALLOUTS_F (1ULL &lt;&lt; 4)</h3>
<p>RegEx device support PCRE callouts. PCRE supports calling external function in between matches by using (?C). Example RegEx ABC(?C)D if a given patter is ABCD then the RegEx engine will parse ABC perform a userdefined callout and return a successful match at D.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>313</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_BACKREFERENCE_F (1ULL &lt;&lt; 5)</h3>
<p>RegEx device support PCRE backreference. Example RegEx is (\2ABC|(GHI))+ \2 matches the same text as most recently matched by the 2nd capturing group i.e. GHI.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>323</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_GREEDY_F (1ULL &lt;&lt; 6)</h3>
<p>RegEx device support PCRE Greedy mode. For example if the RegEx is AB\d*? then *? represents zero or unlimited matches. In greedy mode the pattern AB12345 will be matched completely where as the ungreedy mode AB will be returned as the match.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>331</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_MATCH_ALL_F (1ULL &lt;&lt; 7)</h3>
<p>RegEx device support match all mode. For example if the RegEx is AB\d*? then *? represents zero or unlimited matches. In match all mode the pattern AB12345 will return 6 matches. AB, AB1, AB12, AB123, AB1234, AB12345.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>340</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_LOOKAROUND_ASRT_F (1ULL &lt;&lt; 8)</h3>
<p>RegEx device support PCRE Lookaround assertions (Zero-width assertions). Example RegEx is [a-z]+\d+(?=!{3,}) if the given pattern is dwad1234! the RegEx engine doesn't report any matches because the assert (?=!{3,}) fails. The pattern dwad123!!! would return a successful match.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>349</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_MATCH_POINT_RST_F (1ULL &lt;&lt; 9)</h3>
<p>RegEx device doesn't support PCRE match point reset directive. Example RegEx is [a-z]+\K\d+ if the pattern is dwad123 then even though the entire pattern matches only 123 is reported as a match.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>359</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_NEWLINE_CONVENTIONS_F (1ULL &lt;&lt; 10)</h3>
<p>RegEx support PCRE newline convention. Newline conventions are represented as follows: (*CR) carriage return (*LF) linefeed (*CRLF) carriage return, followed by linefeed (*ANYCRLF) any of the three above (*ANY) all Unicode newline sequences</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>368</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_NEWLINE_SEQ_F (1ULL &lt;&lt; 11)</h3>
<p>RegEx device support PCRE newline sequence. The escape sequence \R will match any newline sequence. It is equivalent to: (?&gt;\r\n|\n|\x0b|\f|\r|\x85).</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>380</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_POSSESSIVE_QUALIFIERS_F (1ULL &lt;&lt; 12)</h3>
<p>RegEx device support PCRE possessive qualifiers. Example RegEx possessive qualifiers *+, ++, ?+, {m,n}+. Possessive quantifier repeats the token as many times as possible and it does not give up matches as the engine backtracks. With a possessive quantifier, the deal is all or nothing.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>388</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_SUBROUTINE_REFERENCES_F (1ULL &lt;&lt; 13)</h3>
<p>RegEx device support PCRE Subroutine references. PCRE Subroutine references allow for sub patterns to be assessed as part of the RegEx. Example RegEx is (foo|fuzz)\g&lt;1&gt;+bar matches the pattern foofoofuzzfoofuzzbar.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>398</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_UTF_8_F (1ULL &lt;&lt; 14)</h3>
<p>RegEx device support UTF-8 character encoding.</p>

<p><b>See also</b></p>
<p>struct rte_regexdev_info::pcre_unsup_flags</p>
<p>Definition at line <b>407</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_UTF_16_F (1ULL &lt;&lt; 15)</h3>
<p>RegEx device support UTF-16 character encoding.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>413</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_UTF_32_F (1ULL &lt;&lt; 16)</h3>
<p>RegEx device support UTF-32 character encoding.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>419</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_WORD_BOUNDARY_F (1ULL &lt;&lt; 17)</h3>
<p>RegEx device support word boundaries. The meta character \b represents word boundary anchor.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>425</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_PCRE_FORWARD_REFERENCES_F (1ULL &lt;&lt; 18)</h3>
<p>RegEx device support Forward references. Forward references allow you to use a back reference to a group that appears later in the RegEx. Example RegEx is (\3ABC|(DEF|(GHI)))+ matches the following string GHIGHIABCDEF.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>432</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_MATCH_AS_END_F (1ULL &lt;&lt; 19)</h3>
<p>RegEx device support match as end. Match as end means that the match result holds the end offset of the detected match. No len value is set. If the device doesn't support this feature it means the match result holds the starting position of match and the length of the match.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p>
<p>Definition at line <b>441</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_CROSS_BUFFER_F (1ULL &lt;&lt; 20)</h3>
<p>RegEx device support cross buffer match. Cross buffer matching means that the match can be detected even if the string was started in previous buffer. In case the device is configured as RTE_REGEXDEV_CFG_MATCH_AS_END the end offset will be relative for the first packet. For example RegEx is ABC the first buffer is xxxx second buffer yyyA and the last buffer BCzz. In case the match as end is configured the end offset will be 10.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEXDEV_CFG_MATCH_AS_END_F</b></p>
<p><b>RTE_REGEXDEV_CFG_CROSS_BUFFER_SCAN_F</b></p>

<p><b>RTE_REGEX_OPS_RSP_PMI_SOJ_F</b></p>

<p><b>RTE_REGEX_OPS_RSP_PMI_EOJ_F</b></p> <p>Definition at line <b>451</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_SUPP_MATCH_ALL_F (1ULL &lt;&lt; 21)</h3>
<p>RegEx device support match all. Match all means that the RegEx engine will return all possible matches. For example, assume the RegEx is A+b, given the input AAAb the returned matches will be: Ab, AAb and AAAb.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEXDEV_CFG_MATCH_ALL_F</b></p>
<p>Definition at line <b>467</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_CAPA_QUEUE_PAIR_OOS_F (1ULL &lt;&lt; 22)</h3>
<p>RegEx device supports out of order scan. Out of order scan means the response of a specific job can be returned as soon as it is ready even if previous jobs on the same queue didn't complete.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEX_QUEUE_PAIR_CFG_OOS_F</b></p>
<p>struct <b>rte_regexdev_info::regexdev_capa</b></p> <p>Definition at line <b>476</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_PCRE_RULE_ALLOW_EMPTY_F (1ULL &lt;&lt; 0)</h3>
<p>When this flag is set, the pattern that can match against an empty string, such as .* are allowed.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::rule_flags</b></p>
<p>struct rte_regexdev_rule::rule_flags</p> <p>Definition at line <b>486</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_PCRE_RULE_ANCHORED_F (1ULL &lt;&lt; 1)</h3>
<p>When this flag is set, the pattern is forced to be &quot;anchored&quot;, that is, it is constrained to match only at the first matching point in the string that is being searched. Similar to ^ and represented by \A.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::rule_flags</b></p>
<p>struct rte_regexdev_rule::rule_flags</p> <p>Definition at line <b>494</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_PCRE_RULE_CASELESS_F (1ULL &lt;&lt; 2)</h3>
<p>When this flag is set, letters in the pattern match both upper and lower case letters in the subject.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::rule_flags</b></p>
<p>struct rte_regexdev_rule::rule_flags</p> <p>Definition at line <b>503</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_PCRE_RULE_DOTALL_F (1ULL &lt;&lt; 3)</h3>
<p>When this flag is set, a dot metacharacter in the pattern matches any character, including one that indicates a newline.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::rule_flags</b></p>
<p>struct rte_regexdev_rule::rule_flags</p> <p>Definition at line <b>511</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_PCRE_RULE_DUPNAMES_F (1ULL &lt;&lt; 4)</h3>
<p>When this flag is set, names used to identify capture groups need not be unique.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::rule_flags</b></p>
<p>struct rte_regexdev_rule::rule_flags</p> <p>Definition at line <b>519</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_PCRE_RULE_EXTENDED_F (1ULL &lt;&lt; 5)</h3>
<p>When this flag is set, most white space characters in the pattern are totally ignored except when escaped or inside a character class.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::rule_flags</b></p>
<p>struct rte_regexdev_rule::rule_flags</p> <p>Definition at line <b>527</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_PCRE_RULE_MATCH_UNSET_BACKREF_F (1ULL &lt;&lt; 6)</h3>
<p>When this flag is set, a backreference to an unset capture group matches an empty string.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::rule_flags</b></p>
<p>struct rte_regexdev_rule::rule_flags</p> <p>Definition at line <b>535</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_PCRE_RULE_MULTILINE_F (1ULL &lt;&lt; 7)</h3>
<p>When this flag is set, the ^ and $ constructs match immediately following or immediately before internal newlines in the subject string, respectively, as well as at the very start and end.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::rule_flags</b></p>
<p>struct rte_regexdev_rule::rule_flags</p> <p>Definition at line <b>543</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_PCRE_RULE_NO_AUTO_CAPTURE_F (1ULL &lt;&lt; 8)</h3>
<p>When this Flag is set, it disables the use of numbered capturing parentheses in the pattern. References to capture groups (backreferences or recursion/subroutine calls) may only refer to named groups, though the reference can be by name or by number.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::rule_flags</b></p>
<p>struct rte_regexdev_rule::rule_flags</p> <p>Definition at line <b>552</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_PCRE_RULE_UCP_F (1ULL &lt;&lt; 9)</h3>
<p>By default, only ASCII characters are recognized, When this flag is set, Unicode properties are used instead to classify characters.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::rule_flags</b></p>
<p>struct rte_regexdev_rule::rule_flags</p> <p>Definition at line <b>562</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_PCRE_RULE_UNGREEDY_F (1ULL &lt;&lt; 10)</h3>
<p>When this flag is set, the &quot;greediness&quot; of the quantifiers is inverted so that they are not greedy by default, but become greedy if followed by ?.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::rule_flags</b></p>
<p>struct rte_regexdev_rule::rule_flags</p> <p>Definition at line <b>570</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_PCRE_RULE_UTF_F (1ULL &lt;&lt; 11)</h3>
<p>When this flag is set, RegEx engine has to regard both the pattern and the subject strings that are subsequently processed as strings of UTF characters instead of single-code-unit strings.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::rule_flags</b></p>
<p>struct rte_regexdev_rule::rule_flags</p> <p>Definition at line <b>579</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_PCRE_RULE_NEVER_BACKSLASH_C_F (1ULL &lt;&lt; 12)</h3>
<p>This flag locks out the use of \C in the pattern that is being compiled. This escape matches one data unit, even in UTF mode which can cause unpredictable behavior in UTF-8 or UTF-16 modes, because it may leave the current matching point in the mi:set hlsearchddle of a multi-code-unit character.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::rule_flags</b></p>
<p>struct rte_regexdev_rule::rule_flags</p> <p>Definition at line <b>588</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_CFG_CROSS_BUFFER_SCAN_F (1ULL &lt;&lt; 0)</h3>
<p>Cross buffer scan refers to the ability to be able to detect matches that occur across buffer boundaries, where the buffers are related to each other in some way. Enable this flag when to scan payload size greater than struct <b>rte_regexdev_info::max_payload_size</b> and/or matches can present across scan buffer boundaries.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_info::max_payload_size</b></p>
<p>struct <b>rte_regexdev_config::dev_cfg_flags</b>, <b>rte_regexdev_configure()</b></p>

<p><b>RTE_REGEX_OPS_RSP_PMI_SOJ_F</b></p>

<p><b>RTE_REGEX_OPS_RSP_PMI_EOJ_F</b></p> <p>Definition at line <b>649</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_CFG_MATCH_AS_END_F (1ULL &lt;&lt; 1)</h3>
<p>Match as end is the ability to return the result as ending offset. When this flag is set, the result for each match will hold the ending offset of the match in end_offset. If this flag is not set, then the match result will hold the starting offset in start_offset, and the length of the match in len.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEXDEV_SUPP_MATCH_AS_END_F</b></p>
<p>Definition at line <b>662</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_CFG_MATCH_ALL_F (1ULL &lt;&lt; 2)</h3>
<p>Match all is the ability to return all possible results.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEXDEV_SUPP_MATCH_ALL_F</b></p>
<p>Definition at line <b>672</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_QUEUE_PAIR_CFG_OOS_F (1ULL &lt;&lt; 0)</h3>
<p>Out of order scan, If not set, a scan must retire after previously issued in-order scans to this queue pair. If set, this scan can be retired as soon as device returns completion. Application should not set out of order scan flag if it needs to maintain the ingress order of scan request.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regexdev_qp_conf::qp_conf_flags</b></p>
<p><b>rte_regexdev_queue_pair_setup()</b></p> <p>Definition at line <b>748</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEXDEV_XSTATS_NAME_SIZE 64</h3>
<p>Maximum name length for extended statistics counters</p>
<p>Definition at line <b>1086</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_OPS_REQ_GROUP_ID0_VALID_F (1 &lt;&lt; 0)</h3>
<p>Set when struct rte_regexdev_rule::group_id0 is valid.</p>
<p>Definition at line <b>1273</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_OPS_REQ_GROUP_ID1_VALID_F (1 &lt;&lt; 1)</h3>
<p>Set when struct rte_regexdev_rule::group_id1 is valid.</p>
<p>Definition at line <b>1276</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_OPS_REQ_GROUP_ID2_VALID_F (1 &lt;&lt; 2)</h3>
<p>Set when struct rte_regexdev_rule::group_id2 is valid.</p>
<p>Definition at line <b>1279</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_OPS_REQ_GROUP_ID3_VALID_F (1 &lt;&lt; 3)</h3>
<p>Set when struct rte_regexdev_rule::group_id3 is valid.</p>
<p>Definition at line <b>1282</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_OPS_REQ_STOP_ON_MATCH_F (1 &lt;&lt; 4)</h3>
<p>The RegEx engine will stop scanning and return the first match.</p>
<p>Definition at line <b>1285</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_OPS_REQ_MATCH_HIGH_PRIORITY_F (1 &lt;&lt; 5)</h3>
<p>In High Priority mode a maximum of one match will be returned per scan to reduce the post-processing required by the application. The match with the lowest Rule id, lowest start pointer and lowest match length will be returned.</p>

<p><b>See also</b></p>
<p>struct <b>rte_regex_ops::nb_actual_matches</b></p>
<p>struct <b>rte_regex_ops::nb_matches</b></p> <p>Definition at line <b>1288</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_OPS_RSP_PMI_SOJ_F (1 &lt;&lt; 0)</h3>
<p>Indicates that the RegEx device has encountered a partial match at the start of scan in the given buffer.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEXDEV_CFG_CROSS_BUFFER_SCAN_F</b></p>
<p>Definition at line <b>1300</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_OPS_RSP_PMI_EOJ_F (1 &lt;&lt; 1)</h3>
<p>Indicates that the RegEx device has encountered a partial match at the end of scan in the given buffer.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEXDEV_CFG_CROSS_BUFFER_SCAN_F</b></p>
<p>Definition at line <b>1307</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_OPS_RSP_MAX_SCAN_TIMEOUT_F (1 &lt;&lt; 2)</h3>
<p>Indicates that the RegEx device has exceeded the max timeout while scanning the given buffer.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEXDEV_ATTR_MAX_SCAN_TIMEOUT</b></p>
<p>Definition at line <b>1314</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_OPS_RSP_MAX_MATCH_F (1 &lt;&lt; 3)</h3>
<p>Indicates that the RegEx device has exceeded the max matches while scanning the given buffer.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEXDEV_ATTR_MAX_MATCHES</b></p>
<p>Definition at line <b>1321</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_OPS_RSP_MAX_PREFIX_F (1 &lt;&lt; 4)</h3>
<p>Indicates that the RegEx device has reached the max allowed prefix length while scanning the given buffer.</p>

<p><b>See also</b></p>
<p><b>RTE_REGEXDEV_ATTR_MAX_PREFIX</b></p>
<p>Definition at line <b>1328</b> of file <b>rte_regexdev.h</b>.</p> <h3>#define RTE_REGEX_OPS_RSP_RESOURCE_LIMIT_REACHED_F (1 &lt;&lt; 4)</h3>
<p>Indicates that the RegEx device has reached the max allowed resource allowed while scanning the given buffer.</p>
<p>Definition at line <b>1335</b> of file <b>rte_regexdev.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* regexdev_stop_flush_t) (uint8_t dev_id, uint16_t qp_id, struct <b>rte_regex_ops</b> *op)</h3>
<p>Callback function called during <b>rte_regexdev_stop()</b>, invoked once per flushed RegEx op.</p>
<p>Definition at line <b>759</b> of file <b>rte_regexdev.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_regexdev_attr_id</b></h3>
<p>Enumerates RegEx device attribute identifier</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_REGEXDEV_ATTR_SOCKET_ID </i></b></dt> 
<dd>The NUMA socket id to which the device is connected or a default of zero if the socket could not be determined. datatype: <i>int</i> operation: <i>get</i></dd> 
<dt><b><i>RTE_REGEXDEV_ATTR_MAX_MATCHES </i></b></dt> 
<dd>Maximum number of matches per scan. datatype: <i>uint8_t</i> operation: <i>get</i> and <i>set</i></dd>
</dl>
<p><b>See also</b></p>
<p><b>RTE_REGEX_OPS_RSP_MAX_MATCH_F</b></p>
<dl> 
<dt><b><i>RTE_REGEXDEV_ATTR_MAX_SCAN_TIMEOUT </i></b></dt> 
<dd>Upper bound scan time in ns. datatype: <i>uint16_t</i> operation: <i>get</i> and <i>set</i></dd>
</dl>
<p><b>See also</b></p>
<p><b>RTE_REGEX_OPS_RSP_MAX_SCAN_TIMEOUT_F</b></p>
<dl> 
<dt><b><i>RTE_REGEXDEV_ATTR_MAX_PREFIX </i></b></dt> 
<dd>Maximum number of prefix detected per scan. This would be useful for denial of service detection. datatype: <i>uint16_t</i> operation: <i>get</i> and <i>set</i></dd>
</dl>
<p><b>See also</b></p>
<p><b>RTE_REGEX_OPS_RSP_MAX_PREFIX_F</b></p>
<p>Definition at line <b>868</b> of file <b>rte_regexdev.h</b>.</p> <h3>enum <b>rte_regexdev_rule_op</b></h3>
<p>Enumerates RegEx rule operation.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_REGEX_RULE_OP_ADD </i></b></dt> 
<dd>Add RegEx rule to rule database.</dd> 
<dt><b><i>RTE_REGEX_RULE_OP_REMOVE </i></b></dt> 
<dd>Remove RegEx rule from rule database.</dd>
</dl>
<p>Definition at line <b>946</b> of file <b>rte_regexdev.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_regexdev_is_valid_dev (uint16_t dev_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Check if dev_id is ready.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The dev identifier of the RegEx device.</p>
<p><b>Returns</b></p> <ul> <li>0 if device state is not in ready state.</li> <li>1 if device state is ready state.</li>
</ul> <h3>__rte_experimental uint8_t rte_regexdev_count (void )</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Get the total number of RegEx devices that have been successfully initialised.</p>

<p><b>Returns</b></p>
<p>The total number of usable RegEx devices.</p> <h3>__rte_experimental int rte_regexdev_get_dev_id (const char * name)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Get the device identifier for the named RegEx device.</p>

<p><b>Parameters</b></p>
<p><i>name</i> RegEx device name to select the RegEx device identifier.</p>
<p><b>Returns</b></p>
<p>Returns RegEx device identifier on success.</p><dl> 
<dt>•</dt> 
<dd>&lt;0: Failure to find named RegEx device.</dd>
</dl> <h3>__rte_experimental int rte_regexdev_info_get (uint8_t dev_id, struct <b>rte_regexdev_info</b> * dev_info)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Retrieve the contextual information of a RegEx device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>dev_info</i> A pointer to a structure of type <i></i><b>rte_regexdev_info</b><i></i><b> to be filled with the contextual information of the device.</b></p>
<p><b>Returns</b></p> <ul> <li>0: Success, driver updates the contextual information of the RegEx device</li> <li>&lt;0: Error code returned by the driver info get function.</li>
</ul> <h3>__rte_experimental int rte_regexdev_configure (uint8_t dev_id, const struct <b>rte_regexdev_config</b> * cfg)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Configure a RegEx device.</p>

<p>This function must be invoked first before any other function in the API. This function can also be re-invoked when a device is in the stopped state.</p>

<p>The caller may use <b>rte_regexdev_info_get()</b> to get the capability of each resources available for this regex device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device to configure.
<br/>
<i>cfg</i> The RegEx device configuration structure.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>0: Success, device configured. Otherwise negative errno is returned.</dd>
</dl> <h3>__rte_experimental int rte_regexdev_queue_pair_setup (uint8_t dev_id, uint16_t queue_pair_id, const struct <b>rte_regexdev_qp_conf</b> * qp_conf)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Allocate and set up a RegEx queue pair for a RegEx device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>queue_pair_id</i> The index of the RegEx queue pair to setup. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <b>rte_regexdev_configure()</b>.
<br/>
<i>qp_conf</i> The pointer to the configuration data to be used for the RegEx queue pair. NULL value is allowed, in which case default configuration used.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative errno is returned.</p> <h3>__rte_experimental int rte_regexdev_start (uint8_t dev_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Start a RegEx device.</p>

<p>The device start step is the last one and consists of setting the RegEx queues to start accepting the pattern matching scan requests.</p>

<p>On success, all basic functions exported by the API (RegEx enqueue, RegEx dequeue and so on) can be invoked.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> RegEx device identifier.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative errno is returned.</p> <h3>__rte_experimental int rte_regexdev_stop (uint8_t dev_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Stop a RegEx device.</p>

<p>Stop a RegEx device. The device can be restarted with a call to <b>rte_regexdev_start()</b>.</p>

<p>This function causes all queued response regex ops to be drained in the response queue. While draining ops out of the device, struct <b>rte_regexdev_qp_conf::cb</b> will be invoked for each ops.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> RegEx device identifier.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative errno is returned.</p> <h3>__rte_experimental int rte_regexdev_close (uint8_t dev_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Close a RegEx device. The device cannot be restarted!</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> RegEx device identifier</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative errno is returned.</p> <h3>__rte_experimental int rte_regexdev_attr_get (uint8_t dev_id, enum <b>rte_regexdev_attr_id</b> attr_id, void * attr_value)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Get an attribute from a RegEx device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> RegEx device identifier.
<br/>
<i>attr_id</i> The attribute ID to retrieve.
<br/>
<i>attr_value</i> A pointer that will be filled in with the attribute value if successful.</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully retrieved attribute value.</li> <li>-EINVAL: Invalid device or <i>attr_id</i> provided, or <i>attr_value</i> is NULL.</li> <li>-ENOTSUP: if the device doesn't support specific <i>attr_id</i>.</li>
</ul> <h3>__rte_experimental int rte_regexdev_attr_set (uint8_t dev_id, enum <b>rte_regexdev_attr_id</b> attr_id, const void * attr_value)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Set an attribute to a RegEx device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> RegEx device identifier.
<br/>
<i>attr_id</i> The attribute ID to retrieve.
<br/>
<i>attr_value</i> Pointer that will be filled in with the attribute value by the application.</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully applied the attribute value.</li> <li>-EINVAL: Invalid device or <i>attr_id</i> provided, or <i>attr_value</i> is NULL.</li> <li>-ENOTSUP: if the device doesn't support specific <i>attr_id</i>.</li>
</ul> <h3>__rte_experimental int rte_regexdev_rule_db_update (uint8_t dev_id, const struct <b>rte_regexdev_rule</b> * rules, uint32_t nb_rules)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Update the local rule set. This functions only modify the rule set in memory. In order for the changes to take effect, the function rte_regexdev_rule_db_compile_active must be called.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> RegEx device identifier.
<br/>
<i>rules</i> Points to an array of <i>nb_rules</i> objects of type <i></i><b>rte_regexdev_rule</b><i></i><b> structure which contain the regex rules attributes to be updated in rule database.</b>
<br/>
<i>nb_rules</i> The number of PCRE rules to update the rule database.</p>
<p><b>Returns</b></p>
<p>The number of regex rules actually updated on the regex device's rule database. The return value can be less than the value of the <i>nb_rules</i> parameter when the regex devices fails to update the rule database or if invalid parameters are specified in a <i></i><b>rte_regexdev_rule</b><i></i><b>. If the return value is less than </b><i>nb_rules</i><b>, the remaining PCRE rules at the end of </b><i>rules</i><b> are not consumed and the caller has to take care of them and rte_errno is set accordingly. Possible errno values include:</b></p><ul> <li>-EINVAL: Invalid device ID or rules is NULL</li> <li>-ENOTSUP: The last processed rule is not supported on this device.</li> <li>-ENOSPC: No space available in rule database.</li>
</ul> <p><b>See also</b></p>
<p><b>rte_regexdev_rule_db_import()</b>, <b>rte_regexdev_rule_db_export()</b>, <b>rte_regexdev_rule_db_compile_activate()</b></p> <h3>__rte_experimental int rte_regexdev_rule_db_compile_activate (uint8_t dev_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Compile local rule set and burn the complied result to the RegEx device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> RegEx device identifier.</p>
<p><b>Returns</b></p>
<p>0 on success, otherwise negative errno.</p>
<p><b>See also</b></p>
<p><b>rte_regexdev_rule_db_import()</b>, <b>rte_regexdev_rule_db_export()</b>, <b>rte_regexdev_rule_db_update()</b></p> <h3>__rte_experimental int rte_regexdev_rule_db_import (uint8_t dev_id, const char * rule_db, uint32_t rule_db_len)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Import a prebuilt rule database from a buffer to a RegEx device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> RegEx device identifier.
<br/>
<i>rule_db</i> Points to prebuilt rule database.
<br/>
<i>rule_db_len</i> Length of the rule database.</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully updated the prebuilt rule database.</li> <li>-EINVAL: Invalid device ID or rule_db is NULL</li> <li>-ENOTSUP: Rule database import is not supported on this device.</li> <li>-ENOSPC: No space available in rule database.</li>
</ul> <p><b>See also</b></p>
<p><b>rte_regexdev_rule_db_update()</b>, <b>rte_regexdev_rule_db_export()</b></p> <h3>__rte_experimental int rte_regexdev_rule_db_export (uint8_t dev_id, char * rule_db)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Export the prebuilt rule database from a RegEx device to the buffer.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> RegEx device identifier.
<br/>
<i>rule_db</i> Block of memory to insert the rule database. Must be at least size in capacity. If set to NULL, function returns required capacity.</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully exported the prebuilt rule database.</li> <li>size: If rule_db set to NULL then required capacity for <i>rule_db</i></li> <li>-EINVAL: Invalid device ID</li> <li>-ENOTSUP: Rule database export is not supported on this device.</li>
</ul> <p><b>See also</b></p>
<p><b>rte_regexdev_rule_db_update()</b>, <b>rte_regexdev_rule_db_import()</b></p> <h3>__rte_experimental int rte_regexdev_xstats_names_get (uint8_t dev_id, struct <b>rte_regexdev_xstats_map</b> * xstats_map)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Retrieve names of extended statistics of a regex device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the regex device.
<br/>
<i>xstats_map</i> Block of memory to insert id and names into. Must be at least size in capacity. If set to NULL, function returns required capacity.</p>
<p><b>Returns</b></p> <ul> <li>Positive value on success: -The return value is the number of entries filled in the stats map. -If xstats_map set to NULL then required capacity for xstats_map.</li> <li>Negative value on error: -ENODEV for invalid <i>dev_id</i> -ENOTSUP if the device doesn't support this function.</li>
</ul> <h3>__rte_experimental int rte_regexdev_xstats_get (uint8_t dev_id, const uint16_t * ids, uint64_t * values, uint16_t nb_values)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Retrieve extended statistics of an regex device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>ids</i> The id numbers of the stats to get. The ids can be got from the stat position in the stat list from <b>rte_regexdev_xstats_names_get()</b>, or by using <b>rte_regexdev_xstats_by_name_get()</b>.
<br/>
<i>values</i> The values for each stats request by ID.
<br/>
<i>nb_values</i> The number of stats requested.</p>
<p><b>Returns</b></p> <ul> <li>Positive value: number of stat entries filled into the values array</li> <li>Negative value on error: -ENODEV for invalid <i>dev_id</i> -ENOTSUP if the device doesn't support this function.</li>
</ul> <h3>__rte_experimental int rte_regexdev_xstats_by_name_get (uint8_t dev_id, const char * name, uint16_t * id, uint64_t * value)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Retrieve the value of a single stat by requesting it by name.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>name</i> The stat name to retrieve.
<br/>
<i>id</i> If non-NULL, the numerical id of the stat will be returned, so that further requests for the stat can be got using rte_regexdev_xstats_get, which will be faster as it doesn't need to scan a list of names for the stat.
<br/>
<i>value</i> Must be non-NULL, retrieved xstat value will be stored in this address.</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully retrieved xstat value.</li> <li>-EINVAL: invalid parameters</li> <li>-ENOTSUP: if not supported.</li>
</ul> <h3>__rte_experimental int rte_regexdev_xstats_reset (uint8_t dev_id, const uint16_t * ids, uint16_t nb_ids)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Reset the values of the xstats of the selected component in the device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>ids</i> Selects specific statistics to be reset. When NULL, all statistics will be reset. If non-NULL, must point to array of at least <i>nb_ids</i> size.
<br/>
<i>nb_ids</i> The number of ids available from the <i>ids</i> array. Ignored when ids is NULL.</p>
<p><b>Returns</b></p> <ul> <li>0: Successfully reset the statistics to zero.</li> <li>-EINVAL: invalid parameters.</li> <li>-ENOTSUP: if not supported.</li>
</ul> <h3>__rte_experimental int rte_regexdev_selftest (uint8_t dev_id)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Trigger the RegEx device self test.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p> <ul> <li>0: Selftest successful.</li> <li>-ENOTSUP if the device doesn't support selftest.</li> <li>other values &lt; 0 on failure.</li>
</ul> <h3>__rte_experimental int rte_regexdev_dump (uint8_t dev_id, FILE * f)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Dump internal information about <i>dev_id</i> to the FILE* provided in <i>f</i>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>f</i> A pointer to a file for output.</p>
<p><b>Returns</b></p>
<p>0 on success, negative errno on failure.</p> <h3>__rte_experimental uint16_t rte_regexdev_enqueue_burst (uint8_t dev_id, uint16_t qp_id, struct <b>rte_regex_ops</b> ** ops, uint16_t nb_ops) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Enqueue a burst of scan request on a RegEx device.</p>

<p>The <b>rte_regexdev_enqueue_burst()</b> function is invoked to place regex operations on the queue <i>qp_id</i> of the device designated by its <i>dev_id</i>.</p>

<p>The <i>nb_ops</i> parameter is the number of operations to process which are supplied in the <i>ops</i> array of <i>rte_regexdev_op</i> structures.</p>

<p>The <b>rte_regexdev_enqueue_burst()</b> function returns the number of operations it actually enqueued for processing. A return value equal to <i>nb_ops</i> means that all packets have been enqueued.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>qp_id</i> The index of the queue pair which packets are to be enqueued for processing. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <b>rte_regexdev_configure()</b>.
<br/>
<i>ops</i> The address of an array of <i>nb_ops</i> pointers to <i>rte_regexdev_op</i> structures which contain the regex operations to be processed.
<br/>
<i>nb_ops</i> The number of operations to process.</p>
<p><b>Returns</b></p>
<p>The number of operations actually enqueued on the regex device. The return value can be less than the value of the <i>nb_ops</i> parameter when the regex devices queue is full or if invalid parameters are specified in a <i>rte_regexdev_op</i>. If the return value is less than <i>nb_ops</i>, the remaining ops at the end of <i>ops</i> are not consumed and the caller has to take care of them.</p>
<p>Definition at line <b>1470</b> of file <b>rte_regexdev.h</b>.</p> <h3>__rte_experimental uint16_t rte_regexdev_dequeue_burst (uint8_t dev_id, uint16_t qp_id, struct <b>rte_regex_ops</b> ** ops, uint16_t nb_ops) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Dequeue a burst of scan response from a queue on the RegEx device. The dequeued operation are stored in <i>rte_regexdev_op</i> structures whose pointers are supplied in the <i>ops</i> array.</p>

<p>The <b>rte_regexdev_dequeue_burst()</b> function returns the number of ops actually dequeued, which is the number of <i>rte_regexdev_op</i> data structures effectively supplied into the <i>ops</i> array.</p>

<p>A return value equal to <i>nb_ops</i> indicates that the queue contained at least <i>nb_ops</i> operations, and this is likely to signify that other processed operations remain in the devices output queue. Applications implementing a &quot;retrieve as many processed operations as possible&quot; policy can check this specific case and keep invoking the <b>rte_regexdev_dequeue_burst()</b> function until a value less than <i>nb_ops</i> is returned.</p>

<p>The <b>rte_regexdev_dequeue_burst()</b> function does not provide any error notification to avoid the corresponding overhead.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The RegEx device identifier
<br/>
<i>qp_id</i> The index of the queue pair from which to retrieve processed packets. The value must be in the range [0, nb_queue_pairs - 1] previously supplied to <b>rte_regexdev_configure()</b>.
<br/>
<i>ops</i> The address of an array of pointers to <i>rte_regexdev_op</i> structures that must be large enough to store <i>nb_ops</i> pointers in it.
<br/>
<i>nb_ops</i> The maximum number of operations to dequeue.</p>
<p><b>Returns</b></p>
<p>The number of operations actually dequeued, which is the number of pointers to <i>rte_regexdev_op</i> structures effectively supplied to the <i>ops</i> array. If the return value is less than <i>nb_ops</i>, the remaining ops at the end of <i>ops</i> are not consumed and the caller has to take care of them.</p>
<p>Definition at line <b>1530</b> of file <b>rte_regexdev.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
