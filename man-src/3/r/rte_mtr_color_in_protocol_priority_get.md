---
title: "rte_mtr_color_in_protocol_priority_get(3)"
name: "rte_mtr_color_in_protocol_priority_get"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mtr_color_in_protocol_priority_get/"
description: "rte_mtr.h"
---

<p>rte_mtr.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_meter.h&gt;
#include &lt;rte_flow.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_mtr_stats struct rte_mtr_meter_profile struct rte_mtr_meter_policy_params struct rte_mtr_params struct rte_mtr_capabilities struct rte_mtr_error</p><h3>Macros</h3><pre><code>#define rte_mtr_policy_pass_color(policy)
#define rte_mtr_policy_drop_red(policy)</code></pre><h3>Enumerations</h3><p>enum rte_mtr_stats_type { RTE_MTR_STATS_N_PKTS_GREEN = 1 &lt;&lt; 0, RTE_MTR_STATS_N_PKTS_YELLOW = 1 &lt;&lt; 1, RTE_MTR_STATS_N_PKTS_RED = 1 &lt;&lt; 2, RTE_MTR_STATS_N_PKTS_DROPPED = 1 &lt;&lt; 3, RTE_MTR_STATS_N_BYTES_GREEN = 1 &lt;&lt; 4, RTE_MTR_STATS_N_BYTES_YELLOW = 1 &lt;&lt; 5, RTE_MTR_STATS_N_BYTES_RED = 1 &lt;&lt; 6, RTE_MTR_STATS_N_BYTES_DROPPED = 1 &lt;&lt; 7 } enum rte_mtr_algorithm { RTE_MTR_NONE = 0, RTE_MTR_SRTCM_RFC2697, RTE_MTR_TRTCM_RFC2698, RTE_MTR_TRTCM_RFC4115 } enum rte_mtr_color_in_protocol { RTE_MTR_COLOR_IN_PROTO_OUTER_VLAN = RTE_BIT64(0), RTE_MTR_COLOR_IN_PROTO_INNER_VLAN = RTE_BIT64(1), RTE_MTR_COLOR_IN_PROTO_OUTER_IP = RTE_BIT64(2), RTE_MTR_COLOR_IN_PROTO_INNER_IP = <a href="/docs/linux/man/3-rte_bit64/">RTE_BIT64</a>(3) } enum rte_mtr_error_type { RTE_MTR_ERROR_TYPE_NONE, RTE_MTR_ERROR_TYPE_UNSPECIFIED, RTE_MTR_ERROR_TYPE_METER_PROFILE_ID, RTE_MTR_ERROR_TYPE_METER_PROFILE, RTE_MTR_ERROR_TYPE_METER_PROFILE_PACKET_MODE, RTE_MTR_ERROR_TYPE_MTR_ID, RTE_MTR_ERROR_TYPE_MTR_PARAMS, RTE_MTR_ERROR_TYPE_POLICER_ACTION_GREEN, RTE_MTR_ERROR_TYPE_POLICER_ACTION_YELLOW, RTE_MTR_ERROR_TYPE_POLICER_ACTION_RED, RTE_MTR_ERROR_TYPE_STATS_MASK, RTE_MTR_ERROR_TYPE_STATS, RTE_MTR_ERROR_TYPE_SHARED, RTE_MTR_ERROR_TYPE_METER_POLICY_ID, RTE_MTR_ERROR_TYPE_METER_POLICY }</p><h3>Functions</h3><pre><code>__rte_experimental int rte_mtr_capabilities_get (uint16_t port_id, struct rte_mtr_capabilities *cap, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_meter_profile_add (uint16_t port_id, uint32_t meter_profile_id, struct rte_mtr_meter_profile *profile, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_meter_profile_delete (uint16_t port_id, uint32_t meter_profile_id, struct rte_mtr_error *error)
__rte_experimental struct rte_flow_meter_profile * rte_mtr_meter_profile_get (uint16_t port_id, uint32_t meter_profile_id, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_meter_policy_validate (uint16_t port_id, struct rte_mtr_meter_policy_params *policy, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_meter_policy_add (uint16_t port_id, uint32_t policy_id, struct rte_mtr_meter_policy_params *policy, struct rte_mtr_error *error)
__rte_experimental struct rte_flow_meter_policy * rte_mtr_meter_policy_get (uint16_t port_id, uint32_t policy_id, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_meter_policy_delete (uint16_t port_id, uint32_t policy_id, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_create (uint16_t port_id, uint32_t mtr_id, struct rte_mtr_params *params, int shared, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_destroy (uint16_t port_id, uint32_t mtr_id, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_meter_disable (uint16_t port_id, uint32_t mtr_id, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_meter_enable (uint16_t port_id, uint32_t mtr_id, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_meter_profile_update (uint16_t port_id, uint32_t mtr_id, uint32_t meter_profile_id, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_meter_policy_update (uint16_t port_id, uint32_t mtr_id, uint32_t meter_policy_id, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_meter_dscp_table_update (uint16_t port_id, uint32_t mtr_id, enum rte_mtr_color_in_protocol proto, enum rte_color *dscp_table, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_meter_vlan_table_update (uint16_t port_id, uint32_t mtr_id, enum rte_mtr_color_in_protocol proto, enum rte_color *vlan_table, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_color_in_protocol_set (uint16_t port_id, uint32_t mtr_id, enum rte_mtr_color_in_protocol proto, uint32_t priority, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_color_in_protocol_get (uint16_t port_id, uint32_t mtr_id, uint64_t *proto_mask, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_color_in_protocol_priority_get (uint16_t port_id, uint32_t mtr_id, enum rte_mtr_color_in_protocol proto, uint32_t *priority, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_stats_update (uint16_t port_id, uint32_t mtr_id, uint64_t stats_mask, struct rte_mtr_error *error)
__rte_experimental int rte_mtr_stats_read (uint16_t port_id, uint32_t mtr_id, struct rte_mtr_stats *stats, uint64_t *stats_mask, int clear, struct rte_mtr_error *error)</code></pre><h2>Detailed Description</h2>
<p>RTE Generic Traffic Metering and Policing API</p>

<p>This interface provides the ability to configure the traffic metering and policing (MTR) in a generic way.</p>

<p>The processing done for each input packet hitting a MTR object is: A) Traffic metering: The packet is assigned a color (the meter output color), based on the previous history of the flow reflected in the current state of the MTR object, according to the specific traffic metering algorithm. The traffic metering algorithm can typically work in color aware mode, in which case the input packet already has an initial color (the input color), or in color blind mode, which is equivalent to considering all input packets initially colored as green. B) Policing: There is a separate policer action configured for each meter output color, which can: a) Drop the packet. b) Keep the same packet color: the policer output color matches the meter output color (essentially a no-op action). c) Recolor the packet: the policer output color is different than the meter output color. The policer output color is the output color of the packet, which is set in the packet meta-data (i.e. struct rte_mbuf::sched::color). C) Statistics: The set of counters maintained for each MTR object is configurable and subject to the implementation support. This set includes the number of packets and bytes dropped or passed for each output color.</p>

<p>Once successfully created, an MTR object is linked to one or several flows through the meter action of the flow API. A) Whether an MTR object is private to a flow or potentially shared by several flows has to be specified at creation time. B) Several meter actions can be potentially registered for the same flow.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice</p>
<p>Definition in file <b>rte_mtr.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define rte_mtr_policy_pass_color( policy)</h3>
<p>Define meter policy action list: GREEN - GREEN, YELLOW - YELLOW, RED - RED</p>
<p>Definition at line <b>724</b> of file <b>rte_mtr.h</b>.</p> <h3>#define rte_mtr_policy_drop_red( policy)</h3>
<p><b>Value:</b></p>
<pre>struct rte_mtr_meter_policy_params policy = \
{ \
    .actions[RTE_COLOR_GREEN] = NULL, \
    .actions[RTE_COLOR_YELLOW] = NULL, \
    .actions[RTE_COLOR_RED] = (struct rte_flow_action[]) { \
        { \
            .type = RTE_FLOW_ACTION_TYPE_DROP, \
        }, \
        { \
            .type = RTE_FLOW_ACTION_TYPE_END, \
        }, \
    }, \
}</pre>

<p>Define meter policy action list: GREEN - Do nothing, YELLOW - Do nothing, RED - DROP</p>
<p>Definition at line <b>766</b> of file <b>rte_mtr.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_mtr_stats_type</b></h3>
<p>Statistics counter type</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_MTR_STATS_N_PKTS_GREEN </i></b></dt> 
<dd>Number of packets passed as green by the policer.</dd> 
<dt><b><i>RTE_MTR_STATS_N_PKTS_YELLOW </i></b></dt> 
<dd>Number of packets passed as yellow by the policer.</dd> 
<dt><b><i>RTE_MTR_STATS_N_PKTS_RED </i></b></dt> 
<dd>Number of packets passed as red by the policer.</dd> 
<dt><b><i>RTE_MTR_STATS_N_PKTS_DROPPED </i></b></dt> 
<dd>Number of packets dropped by the policer.</dd> 
<dt><b><i>RTE_MTR_STATS_N_BYTES_GREEN </i></b></dt> 
<dd>Number of bytes passed as green by the policer.</dd> 
<dt><b><i>RTE_MTR_STATS_N_BYTES_YELLOW </i></b></dt> 
<dd>Number of bytes passed as yellow by the policer.</dd> 
<dt><b><i>RTE_MTR_STATS_N_BYTES_RED </i></b></dt> 
<dd>Number of bytes passed as red by the policer.</dd> 
<dt><b><i>RTE_MTR_STATS_N_BYTES_DROPPED </i></b></dt> 
<dd>Number of bytes dropped by the policer.</dd>
</dl>
<p>Definition at line <b>61</b> of file <b>rte_mtr.h</b>.</p> <h3>enum <b>rte_mtr_algorithm</b></h3>
<p>Traffic metering algorithms</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_MTR_NONE </i></b></dt> 
<dd>No traffic metering performed, the output color is the same as the input color for every input packet. The meter of the MTR object is working in pass-through mode, having same effect as meter disable.</dd>
</dl>
<p><b>See also</b></p>
<p><b>rte_mtr_meter_disable()</b></p>
<dl> 
<dt><b><i>RTE_MTR_SRTCM_RFC2697 </i></b></dt> 
<dd>Single Rate Three Color Marker (srTCM) - IETF RFC 2697.</dd> 
<dt><b><i>RTE_MTR_TRTCM_RFC2698 </i></b></dt> 
<dd>Two Rate Three Color Marker (trTCM) - IETF RFC 2698.</dd> 
<dt><b><i>RTE_MTR_TRTCM_RFC4115 </i></b></dt> 
<dd>Two Rate Three Color Marker (trTCM) - IETF RFC 4115.</dd>
</dl>
<p>Definition at line <b>107</b> of file <b>rte_mtr.h</b>.</p> <h3>enum <b>rte_mtr_color_in_protocol</b></h3>
<p>Input color protocol method</p>

<p>More than one of the method can be enabled for a given meter. Even if enabled, a method might not be applicable to each input packet, in case the associated protocol header is not present in the packet. The highest priority method that is both enabled for the meter and also applicable for the current input packet wins; if none is both enabled and applicable, the default input color is used.</p>
<p><b>See also</b></p>
<p>function <b>rte_mtr_color_in_protocol_set()</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_MTR_COLOR_IN_PROTO_OUTER_VLAN </i></b></dt> 
<dd>Enable the detection of the packet input color based on the outermost VLAN header fields DEI (1 bit) and PCP (3 bits). These fields are used as index into the VLAN table.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_mtr_params::vlan_table</b></p>
<dl> 
<dt><b><i>RTE_MTR_COLOR_IN_PROTO_INNER_VLAN </i></b></dt> 
<dd>Enable the detection of the packet input color based on the innermost VLAN header fields DEI (1 bit) and PCP (3 bits). These fields are used as index into the VLAN table.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_mtr_params::vlan_table</b></p>
<dl> 
<dt><b><i>RTE_MTR_COLOR_IN_PROTO_OUTER_IP </i></b></dt> 
<dd>Enable the detection of the packet input color based on the outermost IP DSCP field. These fields are used as index into the DSCP table.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_mtr_params::dscp_table</b></p>
<dl> 
<dt><b><i>RTE_MTR_COLOR_IN_PROTO_INNER_IP </i></b></dt> 
<dd>Enable the detection of the packet input color based on the innermost IP DSCP field. These fields are used as index into the DSCP table.  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_mtr_params::dscp_table</b></p>
<p>Definition at line <b>226</b> of file <b>rte_mtr.h</b>.</p> <h3>enum <b>rte_mtr_error_type</b></h3>
<p>Verbose error types.</p>

<p>Most of them provide the type of the object referenced by struct <b>rte_mtr_error::cause</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_MTR_ERROR_TYPE_NONE </i></b></dt> 
<dd>No error.</dd> 
<dt><b><i>RTE_MTR_ERROR_TYPE_UNSPECIFIED </i></b></dt> 
<dd>Cause unspecified.</dd>
</dl>
<p>Definition at line <b>525</b> of file <b>rte_mtr.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_mtr_capabilities_get (uint16_t port_id, struct <b>rte_mtr_capabilities</b> * cap, struct <b>rte_mtr_error</b> * error)</h3>
<p>MTR capabilities get</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>cap</i> MTR capabilities. Needs to be pre-allocated and valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_meter_profile_add (uint16_t port_id, uint32_t meter_profile_id, struct <b>rte_mtr_meter_profile</b> * profile, struct <b>rte_mtr_error</b> * error)</h3>
<p>Meter profile add</p>

<p>Create a new meter profile with ID set to <i>meter_profile_id</i>. The new profile is used to create one or several MTR objects.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>meter_profile_id</i> ID for the new meter profile. Needs to be unused by any of the existing meter profiles added for the current port.
<br/>
<i>profile</i> Meter profile parameters. Needs to be pre-allocated and valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_meter_profile_delete (uint16_t port_id, uint32_t meter_profile_id, struct <b>rte_mtr_error</b> * error)</h3>
<p>Meter profile delete</p>

<p>Delete an existing meter profile. This operation fails when there is currently at least one user (i.e. MTR object) of this profile.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>meter_profile_id</i> Meter profile ID. Needs to be the valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental struct rte_flow_meter_profile * rte_mtr_meter_profile_get (uint16_t port_id, uint32_t meter_profile_id, struct <b>rte_mtr_error</b> * error)</h3>
<p>Meter profile object get</p>

<p>Get meter profile object for a given meter profile ID.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>meter_profile_id</i> Meter profile ID. Needs to be the valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>A valid handle in case of success, NULL otherwise.</p> <h3>__rte_experimental int rte_mtr_meter_policy_validate (uint16_t port_id, struct <b>rte_mtr_meter_policy_params</b> * policy, struct <b>rte_mtr_error</b> * error)</h3>
<p>Check whether a meter policy can be created on a given port.</p>

<p>The meter policy is validated for correctness and whether it could be accepted by the device given sufficient resources. The policy is checked against the current capability information meter_policy_n_max configuration. The policy may also optionally be validated against existing device policy resources. This function has no effect on the target device.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>policy</i> Associated action list per color. list NULL is legal and means no special action. (list terminated by the END action).
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_meter_policy_add (uint16_t port_id, uint32_t policy_id, struct <b>rte_mtr_meter_policy_params</b> * policy, struct <b>rte_mtr_error</b> * error)</h3>
<p>Meter policy add</p>

<p>Create a new meter policy. The new policy is used to create single or multiple MTR objects. The same policy can be used to create multiple MTR objects.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>policy_id</i> Policy identifier for the new meter policy.
<br/>
<i>policy</i> Associated actions per color. list NULL is legal and means no special action. Non-NULL list must be terminated. (list terminated by the END action).
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental struct rte_flow_meter_policy * rte_mtr_meter_policy_get (uint16_t port_id, uint32_t policy_id, struct <b>rte_mtr_error</b> * error)</h3>
<p>Meter policy object get</p>

<p>Get meter policy object for a given meter policy ID.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>policy_id</i> Meter policy ID. Needs to be the valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>A valid handle in case of success, NULL otherwise.</p> <h3>__rte_experimental int rte_mtr_meter_policy_delete (uint16_t port_id, uint32_t policy_id, struct <b>rte_mtr_error</b> * error)</h3>
<p>Meter policy delete</p>

<p>Delete an existing meter policy. This operation fails when there is currently at least one user (i.e. MTR object) of this policy.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>policy_id</i> Policy identifier.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_create (uint16_t port_id, uint32_t mtr_id, struct <b>rte_mtr_params</b> * params, int shared, struct <b>rte_mtr_error</b> * error)</h3>
<p>MTR object create</p>

<p>Create a new MTR object for the current port. This object is run as part of associated flow action for traffic metering and policing.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtr_id</i> MTR object ID. Needs to be unused by any of the existing MTR objects. created for the current port.
<br/>
<i>params</i> MTR object params. Needs to be pre-allocated and valid.
<br/>
<i>shared</i> Non-zero when this MTR object can be shared by multiple flows, zero when this MTR object can be used by a single flow.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>enum rte_flow_action_type::RTE_FLOW_ACTION_TYPE_METER</p> <h3>__rte_experimental int rte_mtr_destroy (uint16_t port_id, uint32_t mtr_id, struct <b>rte_mtr_error</b> * error)</h3>
<p>MTR object destroy</p>

<p>Delete an existing MTR object. This operation fails when there is currently at least one user (i.e. flow) of this MTR object.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtr_id</i> MTR object ID. Needs to be valid. created for the current port.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_meter_disable (uint16_t port_id, uint32_t mtr_id, struct <b>rte_mtr_error</b> * error)</h3>
<p>MTR object meter disable</p>

<p>Disable the meter of an existing MTR object. In disabled state, the meter of the current MTR object works in pass-through mode, meaning that for each input packet the meter output color is always the same as the input color. In particular, when the meter of the current MTR object is configured in color blind mode, the input color is always green, so the meter output color is also always green. Note that the policer and the statistics of the current MTR object are working as usual while the meter is disabled. No action is taken and this function returns successfully when the meter of the current MTR object is already disabled.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtr_id</i> MTR object ID.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_meter_enable (uint16_t port_id, uint32_t mtr_id, struct <b>rte_mtr_error</b> * error)</h3>
<p>MTR object meter enable</p>

<p>Enable the meter of an existing MTR object. If the MTR object has its meter already enabled, then no action is taken and this function returns successfully.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtr_id</i> MTR object ID.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_meter_profile_update (uint16_t port_id, uint32_t mtr_id, uint32_t meter_profile_id, struct <b>rte_mtr_error</b> * error)</h3>
<p>MTR object meter profile update</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtr_id</i> MTR object ID. Needs to be valid.
<br/>
<i>meter_profile_id</i> Meter profile ID for the current MTR object. Needs to be valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_meter_policy_update (uint16_t port_id, uint32_t mtr_id, uint32_t meter_policy_id, struct <b>rte_mtr_error</b> * error)</h3>
<p>MTR object meter policy update</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtr_id</i> MTR object ID. Needs to be valid.
<br/>
<i>meter_policy_id</i> Meter policy ID for the current MTR object. Needs to be valid.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_meter_dscp_table_update (uint16_t port_id, uint32_t mtr_id, enum <b>rte_mtr_color_in_protocol</b> proto, enum <b>rte_color</b> * dscp_table, struct <b>rte_mtr_error</b> * error)</h3>
<p>MTR object DSCP table update</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtr_id</i> MTR object ID. Needs to be valid.
<br/>
<i>proto</i> Input color protocol.
<br/>
<i>dscp_table</i> When non-NULL: it points to a pre-allocated and pre-populated table with exactly 64 elements providing the input color for each value of the IPv4/IPv6 Differentiated Services Code Point (DSCP) input packet field. When NULL: it is equivalent to setting this parameter to an &quot;all-green&quot; populated table (i.e. table with all the 64 elements set to green color).
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_meter_vlan_table_update (uint16_t port_id, uint32_t mtr_id, enum <b>rte_mtr_color_in_protocol</b> proto, enum <b>rte_color</b> * vlan_table, struct <b>rte_mtr_error</b> * error)</h3>
<p>MTR object VLAN table update</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtr_id</i> MTR object ID. Needs to be valid.
<br/>
<i>proto</i> Input color protocol.
<br/>
<i>vlan_table</i> When non-NULL: it points to a pre-allocated and pre-populated table with exactly 16 elements providing the input color for each value of the each value of the DEI(1bit), PCP(3 bits) input packet field. When NULL: it is equivalent to setting this parameter to an &quot;all-green&quot; populated table (i.e. table with all the 16 elements set to green color).
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_color_in_protocol_set (uint16_t port_id, uint32_t mtr_id, enum <b>rte_mtr_color_in_protocol</b> proto, uint32_t priority, struct <b>rte_mtr_error</b> * error)</h3>
<p>Set the input color protocol for a given MTR object</p>

<p>More than one of the method can be enabled for a given meter. Even if enabled, a method might not be applicable to each input packet, in case the associated protocol header is not present in the packet. The highest priority method that is both enabled for the meter and also applicable for the current input packet wins; if none is both enabled and applicable, the default input color is used.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtr_id</i> MTR object ID. Needs to be valid.
<br/>
<i>proto</i> Input color protocol.
<br/>
<i>priority</i> Input color protocol priority. Value zero indicates the highest priority.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_color_in_protocol_get (uint16_t port_id, uint32_t mtr_id, uint64_t * proto_mask, struct <b>rte_mtr_error</b> * error)</h3>
<p>Get the input color protocol for a given MTR object</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtr_id</i> MTR object ID. Needs to be valid.
<br/>
<i>proto_mask</i> Selected input color protocols as bit mask.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_color_in_protocol_priority_get (uint16_t port_id, uint32_t mtr_id, enum <b>rte_mtr_color_in_protocol</b> proto, uint32_t * priority, struct <b>rte_mtr_error</b> * error)</h3>
<p>Get the priority associated with input color protocol for a given MTR object</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtr_id</i> MTR object ID. Needs to be valid.
<br/>
<i>proto</i> Input color protocol.
<br/>
<i>priority</i> Input color protocol priority associated with proto.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p> <h3>__rte_experimental int rte_mtr_stats_update (uint16_t port_id, uint32_t mtr_id, uint64_t stats_mask, struct <b>rte_mtr_error</b> * error)</h3>
<p>MTR object enabled statistics counters update</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtr_id</i> MTR object ID. Needs to be valid.
<br/>
<i>stats_mask</i> Mask of statistics counter types to be enabled for the current MTR object. Any statistics counter type not included in this set is to be disabled for the current MTR object.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>enum <b>rte_mtr_stats_type</b></p> <h3>__rte_experimental int rte_mtr_stats_read (uint16_t port_id, uint32_t mtr_id, struct <b>rte_mtr_stats</b> * stats, uint64_t * stats_mask, int clear, struct <b>rte_mtr_error</b> * error)</h3>
<p>MTR object statistics counters read</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>mtr_id</i> MTR object ID. Needs to be valid.
<br/>
<i>stats</i> When non-NULL, it contains the current value for the statistics counters enabled for the current MTR object.
<br/>
<i>stats_mask</i> When non-NULL, it contains the mask of statistics counter types that are currently enabled for this MTR object, indicating which of the counters retrieved with the <i>stats</i> structure are valid.
<br/>
<i>clear</i> When this parameter has a non-zero value, the statistics counters are cleared (i.e. set to zero) immediately after they have been read, otherwise the statistics counters are left untouched.
<br/>
<i>error</i> Error details. Filled in only on error, when not NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, non-zero error code otherwise.</p>
<p><b>See also</b></p>
<p>enum <b>rte_mtr_stats_type</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
