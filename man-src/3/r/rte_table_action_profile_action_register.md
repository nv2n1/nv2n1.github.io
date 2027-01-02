---
title: "rte_table_action_profile_action_register(3)"
name: "rte_table_action_profile_action_register"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_profile_action_register/"
description: "rte_table_action.h"
---

<p>rte_table_action.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_ether.h&gt;
#include &lt;rte_ip6.h&gt;
#include &lt;rte_meter.h&gt;
#include &lt;rte_table_hash.h&gt;
#include 'rte_pipeline.h'</code></pre><h3>Data Structures</h3><p>struct rte_table_action_common_config struct rte_table_action_fwd_params struct rte_table_action_lb_config struct rte_table_action_lb_params struct rte_table_action_dscp_table_entry struct rte_table_action_dscp_table struct rte_table_action_meter_profile struct rte_table_action_mtr_tc_params struct rte_table_action_mtr_counters_tc struct rte_table_action_mtr_config struct rte_table_action_mtr_params struct rte_table_action_mtr_counters struct rte_table_action_tm_config struct rte_table_action_tm_params struct rte_table_action_ether_hdr struct rte_table_action_vlan_hdr struct rte_table_action_mpls_hdr struct rte_table_action_pppoe_hdr struct rte_table_action_ipv4_header struct rte_table_action_ipv6_header struct rte_table_action_udp_header struct rte_table_action_vxlan_hdr struct rte_table_action_encap_ether_params struct rte_table_action_encap_vlan_params struct rte_table_action_encap_qinq_params struct rte_table_action_encap_mpls_params struct rte_table_action_encap_pppoe_params struct rte_table_action_encap_vxlan_params struct rte_table_action_encap_config struct rte_table_encap_ether_qinq_pppoe struct rte_table_action_encap_params struct rte_table_action_nat_config struct rte_table_action_nat_params struct rte_table_action_ttl_config struct rte_table_action_ttl_params struct rte_table_action_ttl_counters struct rte_table_action_stats_config struct rte_table_action_stats_params struct rte_table_action_stats_counters struct rte_table_action_time_params struct rte_table_action_vlo struct rte_table_action_sym_crypto_config struct rte_table_action_sym_crypto_params struct rte_table_action_tag_params struct rte_table_action_decap_params</p><h3>Macros</h3><pre><code>#define RTE_TABLE_ACTION_LB_KEY_SIZE_MIN 8
#define RTE_TABLE_ACTION_LB_KEY_SIZE_MAX 64
#define RTE_TABLE_ACTION_LB_TABLE_SIZE 8
#define RTE_TABLE_ACTION_TC_MAX 16
#define RTE_TABLE_ACTION_TC_QUEUE_MAX 16
#define RTE_TABLE_ACTION_MPLS_LABELS_MAX 4
#define RTE_TABLE_ACTION_SYM_CRYPTO_IV_SIZE_MAX (16)</code></pre><h3>Enumerations</h3><p>enum rte_table_action_type { RTE_TABLE_ACTION_FWD = 0, RTE_TABLE_ACTION_LB, RTE_TABLE_ACTION_MTR, RTE_TABLE_ACTION_TM, RTE_TABLE_ACTION_ENCAP, RTE_TABLE_ACTION_NAT, RTE_TABLE_ACTION_TTL, RTE_TABLE_ACTION_STATS, RTE_TABLE_ACTION_TIME, RTE_TABLE_ACTION_SYM_CRYPTO, RTE_TABLE_ACTION_TAG, RTE_TABLE_ACTION_DECAP } enum rte_table_action_meter_algorithm { RTE_TABLE_ACTION_METER_SRTCM, RTE_TABLE_ACTION_METER_TRTCM } enum rte_table_action_policer { RTE_TABLE_ACTION_POLICER_COLOR_GREEN = 0, RTE_TABLE_ACTION_POLICER_COLOR_YELLOW, RTE_TABLE_ACTION_POLICER_COLOR_RED, RTE_TABLE_ACTION_POLICER_DROP, RTE_TABLE_ACTION_POLICER_MAX } enum rte_table_action_encap_type { RTE_TABLE_ACTION_ENCAP_ETHER = 0, RTE_TABLE_ACTION_ENCAP_VLAN, RTE_TABLE_ACTION_ENCAP_QINQ, RTE_TABLE_ACTION_ENCAP_MPLS, RTE_TABLE_ACTION_ENCAP_PPPOE, RTE_TABLE_ACTION_ENCAP_VXLAN, RTE_TABLE_ACTION_ENCAP_QINQ_PPPOE }</p><h3>Functions</h3><pre><code>__rte_experimental struct rte_table_action_profile * rte_table_action_profile_create (struct rte_table_action_common_config *common)
__rte_experimental int rte_table_action_profile_free (struct rte_table_action_profile *profile)
__rte_experimental int rte_table_action_profile_action_register (struct rte_table_action_profile *profile, enum rte_table_action_type type, void *action_config)
__rte_experimental int rte_table_action_profile_freeze (struct rte_table_action_profile *profile)
__rte_experimental struct rte_table_action * rte_table_action_create (struct rte_table_action_profile *profile, uint32_t socket_id)
__rte_experimental int rte_table_action_free (struct rte_table_action *action)
__rte_experimental int rte_table_action_table_params_get (struct rte_table_action *action, struct rte_pipeline_table_params *params)
__rte_experimental int rte_table_action_apply (struct rte_table_action *action, void *data, enum rte_table_action_type type, void *action_params)
__rte_experimental int rte_table_action_dscp_table_update (struct rte_table_action *action, uint64_t dscp_mask, struct rte_table_action_dscp_table *table)
__rte_experimental int rte_table_action_meter_profile_add (struct rte_table_action *action, uint32_t meter_profile_id, struct rte_table_action_meter_profile *profile)
__rte_experimental int rte_table_action_meter_profile_delete (struct rte_table_action *action, uint32_t meter_profile_id)
__rte_experimental int rte_table_action_meter_read (struct rte_table_action *action, void *data, uint32_t tc_mask, struct rte_table_action_mtr_counters *stats, int clear)
__rte_experimental int rte_table_action_ttl_read (struct rte_table_action *action, void *data, struct rte_table_action_ttl_counters *stats, int clear)
__rte_experimental int rte_table_action_stats_read (struct rte_table_action *action, void *data, struct rte_table_action_stats_counters *stats, int clear)
__rte_experimental int rte_table_action_time_read (struct rte_table_action *action, void *data, uint64_t *timestamp)
__rte_experimental struct rte_cryptodev_sym_session * rte_table_action_crypto_sym_session_get (struct rte_table_action *action, void *data)</code></pre><h2>Detailed Description</h2>
<p>RTE Pipeline Table Actions</p>

<p>This API provides a common set of actions for pipeline tables to speed up application development.</p>

<p>Each match-action rule added to a pipeline table has associated data that stores the action context. This data is input to the table action handler called for every input packet that hits the rule as part of the table lookup during the pipeline execution. The pipeline library allows the user to define his own table actions by providing customized table action handlers (table lookup) and complete freedom of setting the rules and their data (table rule add/delete). While the user can still follow this process, this API is intended to provide a quicker development alternative for a set of predefined actions.</p>

<p>The typical steps to use this API are:</p>
<ul> <li>Define a table action profile. This is a configuration template that can potentially be shared by multiple tables from the same or different pipelines, with different tables from the same pipeline likely to use different action profiles. For every table using a given action profile, the profile defines the set of actions and the action configuration to be implemented for all the table rules. API functions: <b>rte_table_action_profile_create()</b>, <b>rte_table_action_profile_action_register()</b>, <b>rte_table_action_profile_freeze()</b>.</li> <li>Instantiate the table action profile to create table action objects. Each pipeline table has its own table action object. API functions: <b>rte_table_action_create()</b>.</li> <li>Use the table action object to generate the pipeline table action handlers (invoked by the pipeline table lookup operation). API functions: <b>rte_table_action_table_params_get()</b>.</li> <li>Use the table action object to generate the rule data (for the pipeline table rule add operation) based on given action parameters. API functions: <b>rte_table_action_apply()</b>.</li> <li>Use the table action object to read action data (e.g. stats counters) for any given rule. API functions: rte_table_action_XYZ_read().</li>
</ul>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Definition in file <b>rte_table_action.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_TABLE_ACTION_LB_KEY_SIZE_MIN 8</h3>
<p>RTE_TABLE_ACTION_LB Load balance key size min (number of bytes).</p>
<p>Definition at line <b>137</b> of file <b>rte_table_action.h</b>.</p> <h3>#define RTE_TABLE_ACTION_LB_KEY_SIZE_MAX 64</h3>
<p>Load balance key size max (number of bytes).</p>
<p>Definition at line <b>140</b> of file <b>rte_table_action.h</b>.</p> <h3>#define RTE_TABLE_ACTION_LB_TABLE_SIZE 8</h3>
<p>Load balance table size.</p>
<p>Definition at line <b>143</b> of file <b>rte_table_action.h</b>.</p> <h3>#define RTE_TABLE_ACTION_TC_MAX 16</h3>
<p>RTE_TABLE_ACTION_MTR Max number of traffic classes (TCs).</p>
<p>Definition at line <b>185</b> of file <b>rte_table_action.h</b>.</p> <h3>#define RTE_TABLE_ACTION_TC_QUEUE_MAX 16</h3>
<p>Max number of queues per traffic class.</p>
<p>Definition at line <b>188</b> of file <b>rte_table_action.h</b>.</p> <h3>#define RTE_TABLE_ACTION_MPLS_LABELS_MAX 4</h3>
<p>Max number of MPLS labels per output packet for MPLS encapsulation.</p>
<p>Definition at line <b>461</b> of file <b>rte_table_action.h</b>.</p> <h3>#define RTE_TABLE_ACTION_SYM_CRYPTO_IV_SIZE_MAX (16)</h3>
<p>RTE_TABLE_ACTION_CRYPTO</p>
<p>Definition at line <b>709</b> of file <b>rte_table_action.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_table_action_type</b></h3>
<p>Table actions.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_TABLE_ACTION_FWD </i></b></dt> 
<dd>Forward to next pipeline table, output port or drop.</dd> 
<dt><b><i>RTE_TABLE_ACTION_LB </i></b></dt> 
<dd>Load balance.</dd> 
<dt><b><i>RTE_TABLE_ACTION_MTR </i></b></dt> 
<dd>Traffic Metering and Policing.</dd> 
<dt><b><i>RTE_TABLE_ACTION_TM </i></b></dt> 
<dd>Traffic Management.</dd> 
<dt><b><i>RTE_TABLE_ACTION_ENCAP </i></b></dt> 
<dd>Packet encapsulations.</dd> 
<dt><b><i>RTE_TABLE_ACTION_NAT </i></b></dt> 
<dd>Network Address Translation (NAT).</dd> 
<dt><b><i>RTE_TABLE_ACTION_TTL </i></b></dt> 
<dd>Time to Live (TTL) update.</dd> 
<dt><b><i>RTE_TABLE_ACTION_STATS </i></b></dt> 
<dd>Statistics.</dd> 
<dt><b><i>RTE_TABLE_ACTION_TIME </i></b></dt> 
<dd>Timestamp.</dd> 
<dt><b><i>RTE_TABLE_ACTION_SYM_CRYPTO </i></b></dt> 
<dd>Crypto.</dd> 
<dt><b><i>RTE_TABLE_ACTION_TAG </i></b></dt> 
<dd>Tag.</dd> 
<dt><b><i>RTE_TABLE_ACTION_DECAP </i></b></dt> 
<dd>Packet decapsulations.</dd>
</dl>
<p>Definition at line <b>70</b> of file <b>rte_table_action.h</b>.</p> <h3>enum <b>rte_table_action_meter_algorithm</b></h3>
<p>Supported traffic metering algorithms.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_TABLE_ACTION_METER_SRTCM </i></b></dt> 
<dd>Single Rate Three Color Marker (srTCM) - IETF RFC 2697.</dd> 
<dt><b><i>RTE_TABLE_ACTION_METER_TRTCM </i></b></dt> 
<dd>Two Rate Three Color Marker (trTCM) - IETF RFC 2698.</dd>
</dl>
<p>Definition at line <b>216</b> of file <b>rte_table_action.h</b>.</p> <h3>enum <b>rte_table_action_policer</b></h3>
<p>Policer actions.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_TABLE_ACTION_POLICER_COLOR_GREEN </i></b></dt> 
<dd>Recolor the packet as green.</dd> 
<dt><b><i>RTE_TABLE_ACTION_POLICER_COLOR_YELLOW </i></b></dt> 
<dd>Recolor the packet as yellow.</dd> 
<dt><b><i>RTE_TABLE_ACTION_POLICER_COLOR_RED </i></b></dt> 
<dd>Recolor the packet as red.</dd> 
<dt><b><i>RTE_TABLE_ACTION_POLICER_DROP </i></b></dt> 
<dd>Drop the packet.</dd> 
<dt><b><i>RTE_TABLE_ACTION_POLICER_MAX </i></b></dt> 
<dd>Number of policer actions.</dd>
</dl>
<p>Definition at line <b>239</b> of file <b>rte_table_action.h</b>.</p> <h3>enum <b>rte_table_action_encap_type</b></h3>
<p>RTE_TABLE_ACTION_ENCAP Supported packet encapsulation types.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_TABLE_ACTION_ENCAP_ETHER </i></b></dt> 
<dd>IP -&gt; { Ether | IP }</dd> 
<dt><b><i>RTE_TABLE_ACTION_ENCAP_VLAN </i></b></dt> 
<dd>IP -&gt; { Ether | VLAN | IP }</dd> 
<dt><b><i>RTE_TABLE_ACTION_ENCAP_QINQ </i></b></dt> 
<dd>IP -&gt; { Ether | S-VLAN | C-VLAN | IP }</dd> 
<dt><b><i>RTE_TABLE_ACTION_ENCAP_MPLS </i></b></dt> 
<dd>IP -&gt; { Ether | MPLS | IP }</dd> 
<dt><b><i>RTE_TABLE_ACTION_ENCAP_PPPOE </i></b></dt> 
<dd>IP -&gt; { Ether | PPPoE | PPP | IP }</dd> 
<dt><b><i>RTE_TABLE_ACTION_ENCAP_VXLAN </i></b></dt> 
<dd>Ether -&gt; { Ether | IP | UDP | VXLAN | Ether } Ether -&gt; { Ether | VLAN | IP | UDP | VXLAN | Ether }</dd> 
<dt><b><i>RTE_TABLE_ACTION_ENCAP_QINQ_PPPOE </i></b></dt> 
<dd>IP -&gt; { Ether | S-VLAN | C-VLAN | PPPoE | PPP | IP }</dd>
</dl>
<p>Definition at line <b>363</b> of file <b>rte_table_action.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental struct rte_table_action_profile * rte_table_action_profile_create (struct <b>rte_table_action_common_config</b> * common)</h3>
<p>Table action profile create.</p>

<p><b>Parameters</b></p>
<p><i>common</i> Common action configuration.</p>
<p><b>Returns</b></p>
<p>Table action profile handle on success, NULL otherwise.</p> <h3>__rte_experimental int rte_table_action_profile_free (struct rte_table_action_profile * profile)</h3>
<p>Table action profile free.</p>

<p><b>Parameters</b></p>
<p><i>profile</i> Table profile action handle (needs to be valid).</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_table_action_profile_action_register (struct rte_table_action_profile * profile, enum <b>rte_table_action_type</b> type, void * action_config)</h3>
<p>Table action profile action register.</p>

<p><b>Parameters</b></p>
<p><i>profile</i> Table profile action handle (needs to be valid and not in frozen state).
<br/>
<i>type</i> Specific table action to be registered for <i>profile</i>.
<br/>
<i>action_config</i> Configuration for the <i>type</i> action. If struct rte_table_action_*type*_config is defined by the Table Action API, it needs to point to a valid instance of this structure, otherwise it needs to be set to NULL.</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_table_action_profile_freeze (struct rte_table_action_profile * profile)</h3>
<p>Table action profile freeze.</p>

<p>Once this function is called successfully, the given profile enters the frozen state with the following immediate effects: no more actions can be registered for this profile, so the profile can be instantiated to create table action objects.</p>

<p><b>Parameters</b></p>
<p><i>profile</i> Table profile action handle (needs to be valid and not in frozen state).</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p><b>rte_table_action_create()</b></p> <h3>__rte_experimental struct rte_table_action * rte_table_action_create (struct rte_table_action_profile * profile, uint32_t socket_id)</h3>
<p>Table action create.</p>

<p>Instantiates the given table action profile to create a table action object.</p>

<p><b>Parameters</b></p>
<p><i>profile</i> Table profile action handle (needs to be valid and in frozen state).
<br/>
<i>socket_id</i> CPU socket ID where the internal data structures required by the new table action object should be allocated.</p>
<p><b>Returns</b></p>
<p>Handle to table action object on success, NULL on error.</p>
<p><b>See also</b></p>
<p><b>rte_table_action_create()</b></p> <h3>__rte_experimental int rte_table_action_free (struct rte_table_action * action)</h3>
<p>Table action free.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to table action object (needs to be valid).</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_table_action_table_params_get (struct rte_table_action * action, struct <b>rte_pipeline_table_params</b> * params)</h3>
<p>Table action table params get.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to table action object (needs to be valid).
<br/>
<i>params</i> Pipeline table parameters (needs to be pre-allocated).</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_table_action_apply (struct rte_table_action * action, void * data, enum <b>rte_table_action_type</b> type, void * action_params)</h3>
<p>Table action apply.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to table action object (needs to be valid).
<br/>
<i>data</i> Data byte array (typically table rule data) to apply action <i>type</i> on.
<br/>
<i>type</i> Specific table action previously registered for the table action profile of the <i>action</i> object.
<br/>
<i>action_params</i> Parameters for the <i>type</i> action. If struct rte_table_action_*type*_params is defined by the Table Action API, it needs to point to a valid instance of this structure, otherwise it needs to be set to NULL.</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_table_action_dscp_table_update (struct rte_table_action * action, uint64_t dscp_mask, struct <b>rte_table_action_dscp_table</b> * table)</h3>
<p>Table action DSCP table update.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to table action object (needs to be valid).
<br/>
<i>dscp_mask</i> 64-bit mask defining the DSCP table entries to be updated. If bit N is set in this bit mask, then DSCP table entry N is to be updated, otherwise not.
<br/>
<i>table</i> DSCP table.</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_table_action_meter_profile_add (struct rte_table_action * action, uint32_t meter_profile_id, struct <b>rte_table_action_meter_profile</b> * profile)</h3>
<p>Table action meter profile add.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to table action object (needs to be valid).
<br/>
<i>meter_profile_id</i> Meter profile ID to be used for the <i>profile</i> once it is successfully added to the <i>action</i> object (needs to be unused by the set of meter profiles currently registered for the <i>action</i> object).
<br/>
<i>profile</i> Meter profile to be added.</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_table_action_meter_profile_delete (struct rte_table_action * action, uint32_t meter_profile_id)</h3>
<p>Table action meter profile delete.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to table action object (needs to be valid).
<br/>
<i>meter_profile_id</i> Meter profile ID of the meter profile to be deleted from the <i>action</i> object (needs to be valid for the <i>action</i> object).</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_table_action_meter_read (struct rte_table_action * action, void * data, uint32_t tc_mask, struct <b>rte_table_action_mtr_counters</b> * stats, int clear)</h3>
<p>Table action meter read.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to table action object (needs to be valid).
<br/>
<i>data</i> Data byte array (typically table rule data) with meter action previously applied on it.
<br/>
<i>tc_mask</i> Bit mask defining which traffic classes should have the meter stats counters read from <i>data</i> and stored into <i>stats</i>. If bit N is set in this bit mask, then traffic class N is part of this operation, otherwise it is not. If bit N is set in this bit mask, then traffic class N must be one of the traffic classes that are enabled for the meter action in the table action profile used by the <i>action</i> object.
<br/>
<i>stats</i> When non-NULL, it points to the area where the meter stats counters read from <i>data</i> are saved. Only the meter stats counters for the <i>tc_mask</i> traffic classes are read and stored to <i>stats</i>.
<br/>
<i>clear</i> When non-zero, the meter stats counters are cleared (i.e. set to zero), otherwise the counters are not modified. When the read operation is enabled (<i>stats</i> is non-NULL), the clear operation is performed after the read operation is completed.</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_table_action_ttl_read (struct rte_table_action * action, void * data, struct <b>rte_table_action_ttl_counters</b> * stats, int clear)</h3>
<p>Table action TTL read.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to table action object (needs to be valid).
<br/>
<i>data</i> Data byte array (typically table rule data) with TTL action previously applied on it.
<br/>
<i>stats</i> When non-NULL, it points to the area where the TTL stats counters read from <i>data</i> are saved.
<br/>
<i>clear</i> When non-zero, the TTL stats counters are cleared (i.e. set to zero), otherwise the counters are not modified. When the read operation is enabled (<i>stats</i> is non-NULL), the clear operation is performed after the read operation is completed.</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_table_action_stats_read (struct rte_table_action * action, void * data, struct <b>rte_table_action_stats_counters</b> * stats, int clear)</h3>
<p>Table action stats read.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to table action object (needs to be valid).
<br/>
<i>data</i> Data byte array (typically table rule data) with stats action previously applied on it.
<br/>
<i>stats</i> When non-NULL, it points to the area where the stats counters read from <i>data</i> are saved.
<br/>
<i>clear</i> When non-zero, the stats counters are cleared (i.e. set to zero), otherwise the counters are not modified. When the read operation is enabled (<i>stats</i> is non-NULL), the clear operation is performed after the read operation is completed.</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_table_action_time_read (struct rte_table_action * action, void * data, uint64_t * timestamp)</h3>
<p>Table action timestamp read.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to table action object (needs to be valid).
<br/>
<i>data</i> Data byte array (typically table rule data) with timestamp action previously applied on it.
<br/>
<i>timestamp</i> Pre-allocated memory where the timestamp read from <i>data</i> is saved (has to be non-NULL).</p>
<p><b>Returns</b></p>
<p>Zero on success, non-zero error code otherwise.</p> <h3>__rte_experimental struct rte_cryptodev_sym_session * rte_table_action_crypto_sym_session_get (struct rte_table_action * action, void * data)</h3>
<p>Table action cryptodev symmetric session get.</p>

<p><b>Parameters</b></p>
<p><i>action</i> Handle to table action object (needs to be valid).
<br/>
<i>data</i> Data byte array (typically table rule data) with sym crypto action.</p>
<p><b>Returns</b></p>
<p>The pointer to the session on success, NULL otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
