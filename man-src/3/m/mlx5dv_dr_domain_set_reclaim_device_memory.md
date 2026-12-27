---
title: "mlx5dv_dr_domain_set_reclaim_device_memory(3)"
name: "mlx5dv_dr_domain_set_reclaim_device_memory"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_dr_domain_set_reclaim_device_memory/"
description: "mlx5dv_dr_domain_create, mlx5dv_dr_domain_sync, mlx5dv_dr_domain_destroy, mlx5dv_dr_domain_set_reclaim_device_memory, mlx5dv_dr_domain_allow_duplicate_rules – Manage flow domains"
---

<p>mlx5dv_dr_domain_create, mlx5dv_dr_domain_sync, mlx5dv_dr_domain_destroy, mlx5dv_dr_domain_set_reclaim_device_memory, mlx5dv_dr_domain_allow_duplicate_rules – Manage flow domains</p>
<p>mlx5dv_dr_table_create, mlx5dv_dr_table_destroy - Manage flow tables</p>
<p>mlx5dv_dr_matcher_create, mlx5dv_dr_matcher_destroy, mlx5dv_dr_matcher_set_layout - Manage flow matchers</p>
<p>mlx5dv_dr_rule_create, mlx5dv_dr_rule_destroy - Manage flow rules</p>
<p>mlx5dv_dr_action_create_drop - Create drop action</p>
<p>mlx5dv_dr_action_create_default_miss - Create default miss action</p>
<p>mlx5dv_dr_action_create_tag - Create tag actions</p>
<p>mlx5dv_dr_action_create_dest_ibv_qp - Create packet destination QP action</p>
<p>mlx5dv_dr_action_create_dest_table - Create packet destination dr table action</p>
<p>mlx5dv_dr_action_create_dest_root_table - Create packet destination root table action</p>
<p>mlx5dv_dr_action_create_dest_vport - Create packet destination vport action</p>
<p>mlx5dv_dr_action_create_dest_ib_port - Create packet destination IB port action</p>
<p>mlx5dv_dr_action_create_dest_devx_tir - Create packet destination TIR action</p>
<p>mlx5dv_dr_action_create_dest_array - Create destination array action</p>
<p>mlx5dv_dr_action_create_packet_reformat - Create packet reformat actions</p>
<p>mlx5dv_dr_action_create_modify_header - Create modify header actions</p>
<p>mlx5dv_dr_action_create_flow_counter - Create devx flow counter actions</p>
<p>mlx5dv_dr_action_create_aso, mlx5dv_dr_action_modify_aso - Create and modify ASO actions</p>
<p>mlx5dv_dr_action_create_flow_meter, mlx5dv_dr_action_modify_flow_meter - Create and modify meter action</p>
<p>mlx5dv_dr_action_create_flow_sampler - Create flow sampler action</p>
<p>mlx5dv_dr_action_create_pop_vlan - Create pop vlan action</p>
<p>mlx5dv_dr_action_create_push_vlan- Create push vlan action</p>
<p>mlx5dv_dr_action_destroy - Destroy actions</p>
<p>mlx5dv_dr_aso_other_domain_link, mlx5dv_dr_aso_other_domain_unlink - link/unlink ASO devx object to work with different domains</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_dr_domain *mlx5dv_dr_domain_create(
        <b>struct</b> ibv_context *ctx,
        <b>enum</b> mlx5dv_dr_domain_type type);
int mlx5dv_dr_domain_sync(
        <b>struct</b> mlx5dv_dr_domain *domain,
        uint32_t flags);
int mlx5dv_dr_domain_destroy(<b>struct</b> mlx5dv_dr_domain *domain);
void mlx5dv_dr_domain_set_reclaim_device_memory(
        <b>struct</b> mlx5dv_dr_domain *dmn,
        bool enable);
void mlx5dv_dr_domain_allow_duplicate_rules(<b>struct</b> mlx5dv_dr_domain *dmn, bool allow);
<b>struct</b> mlx5dv_dr_table *mlx5dv_dr_table_create(
        <b>struct</b> mlx5dv_dr_domain *domain,
        uint32_t level);
int mlx5dv_dr_table_destroy(<b>struct</b> mlx5dv_dr_table *table);
<b>struct</b> mlx5dv_dr_matcher *mlx5dv_dr_matcher_create(
        <b>struct</b> mlx5dv_dr_table *table,
        uint16_t priority,
        uint8_t match_criteria_enable,
        <b>struct</b> mlx5dv_flow_match_parameters *mask);
int mlx5dv_dr_matcher_destroy(<b>struct</b> mlx5dv_dr_matcher *matcher);
int mlx5dv_dr_matcher_set_layout(<b>struct</b> mlx5dv_dr_matcher *matcher, <b>struct</b> mlx5dv_dr_matcher_layout *matcher_layout);
<b>struct</b> mlx5dv_dr_rule *mlx5dv_dr_rule_create(
        <b>struct</b> mlx5dv_dr_matcher *matcher,
        <b>struct</b> mlx5dv_flow_match_parameters *value,
        size_t num_actions,
        <b>struct</b> mlx5dv_dr_action *actions[]);
void mlx5dv_dr_rule_destroy(<b>struct</b> mlx5dv_dr_rule *rule);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_drop(void);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_default_miss(void);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_tag(
        uint32_t tag_value);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_dest_ibv_qp(
        <b>struct</b> ibv_qp *ibqp);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_dest_table(
        <b>struct</b> mlx5dv_dr_table *table);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_dest_root_table(
        <b>struct</b> mlx5dv_dr_table *table, uint16_t priority);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_dest_vport(
        <b>struct</b> mlx5dv_dr_domain *domain,
        uint32_t vport);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_dest_ib_port(
        <b>struct</b> mlx5dv_dr_domain *domain,
        uint32_t ib_port);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_dest_devx_tir(
        <b>struct</b> mlx5dv_devx_obj *devx_obj);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_packet_reformat(
        <b>struct</b> mlx5dv_dr_domain *domain,
        uint32_t flags,
        <b>enum</b> mlx5dv_flow_action_packet_reformat_type reformat_type,
        size_t data_sz, void *data);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_modify_header(
        <b>struct</b> mlx5dv_dr_domain *domain,
        uint32_t flags,
        size_t actions_sz,
        __be64 actions[]);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_flow_counter(
        <b>struct</b> mlx5dv_devx_obj *devx_obj,
        uint32_t offset);
<b>struct</b> mlx5dv_dr_action *
mlx5dv_dr_action_create_aso(<b>struct</b> mlx5dv_dr_domain *domain,
                <b>struct</b> mlx5dv_devx_obj *devx_obj,
                uint32_t offset,
                uint32_t flags,
                uint8_t return_reg_c);
int mlx5dv_dr_action_modify_aso(<b>struct</b> mlx5dv_dr_action *action,
                uint32_t offset,
                uint32_t flags,
                uint8_t return_reg_c);
<b>struct</b> mlx5dv_dr_action *
mlx5dv_dr_action_create_flow_meter(<b>struct</b> mlx5dv_dr_flow_meter_attr *attr);
int mlx5dv_dr_action_modify_flow_meter(<b>struct</b> mlx5dv_dr_action *action,
                       <b>struct</b> mlx5dv_dr_flow_meter_attr *attr,
                       __be64 modify_field_select);
<b>struct</b> mlx5dv_dr_action *
mlx5dv_dr_action_create_flow_sampler(<b>struct</b> mlx5dv_dr_flow_sampler_attr *attr);
<b>struct</b> mlx5dv_dr_action *
mlx5dv_dr_action_create_dest_array(<b>struct</b> mlx5dv_dr_domain *domain,
                   size_t num_dest,
                   <b>struct</b> mlx5dv_dr_action_dest_attr *dests[]);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_pop_vlan(void);
<b>struct</b> mlx5dv_dr_action *mlx5dv_dr_action_create_push_vlan(
        <b>struct</b> mlx5dv_dr_domain *dmn,
        __be32 vlan_hdr)
int mlx5dv_dr_action_destroy(<b>struct</b> mlx5dv_dr_action *action);
int mlx5dv_dr_aso_other_domain_link(<b>struct</b> mlx5dv_devx_obj *devx_obj,
                    <b>struct</b> mlx5dv_dr_domain *peer_dmn,
                    <b>struct</b> mlx5dv_dr_domain *dmn,
                    uint32_t flags,
                    uint8_t return_reg_c);
int mlx5dv_dr_aso_other_domain_unlink(<b>struct</b> mlx5dv_devx_obj *devx_obj,
                      <b>struct</b> mlx5dv_dr_domain *dmn);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Direct Rule API (mlx5dv_dr_*) allows complete access by verbs application to the device`s packet steering functionality.</p>
<p>Steering flow rules are the combination of attributes with a match pattern and a list of actions. Rules can have several distinct actions (such as counting, encapsulating, decapsulating before redirecting packets to a particular queue or port, etc.). In order to manage the rule execution order for the packet processing matching by HW, multiple flow tables in an ordered chain and multiple flow matchers sorted by priorities are defined.</p> <h3>Domain</h3>
<p><i>mlx5dv_dr_domain_create()</i> creates a DR domain object to be used with <i>mlx5dv_dr_table_create()</i> and <i>mlx5dv_dr_action_create_*()</i>.</p>
<p>A domain should be destroyed by calling <i>mlx5dv_dr_domain_destroy()</i> once all depended resources are released.</p>
<p>The device support the following domains types:</p>
<p><b>MLX5DV_DR_DOMAIN_TYPE_NIC_RX</b> Manage ethernet packets received on the NIC. Packets in this domain can be dropped, dispatched to QP`s, modified or redirected to additional tables inside the domain. Default behavior: Drop packet.</p>
<p><b>MLX5DV_DR_DOMAIN_TYPE_NIC_TX</b> Manage ethernet packets transmit on the NIC. Packets in this domain can be dropped, modified or redirected to additional tables inside the domain. Default behavior: Forward packet to NIC vport (to eSwitch or wire).</p>
<p><b>MLX5DV_DR_DOMAIN_TYPE_FDB</b> Manage ethernet packets in the eSwitch Forwarding Data Base for packets received from wire or from any other vport. Packets in this domain can be dropped, dispatched to vport, modified or redirected to additional tables inside the domain. Default behavior: Forward packet to eSwitch manager vport.</p>
<p><i>mlx5dv_dr_domain_sync()</i> is used in order to flush the rule submission queue. By default, rules in a domain are updated in HW asynchronously. <b>flags</b> should be a set of type <i>enum</i> <i>mlx5dv_dr_domain_sync_flags</i>:</p>
<p><b>MLX5DV_DR_DOMAIN_SYNC_FLAGS_SW</b>: block until completion of all software queued tasks.</p>
<p><b>MLX5DV_DR_DOMAIN_SYNC_FLAGS_HW</b>: clear the steering HW cache to enforce next packet hits the latest rules, in addition to the SW SYNC handling.</p>
<p><b>MLX5DV_DR_DOMAIN_SYNC_FLAGS_MEM</b>: sync device memory to free cached memory.</p>
<p><i>mlx5dv_dr_domain_set_reclaim_device_memory()</i> is used to enable the reclaiming of device memory back to the system when not in use, by default this feature is disabled.</p>
<p><i>mlx5dv_dr_domain_allow_duplicate_rules()</i> is used to allow or prevent insertion of rules matching on same fields(duplicates) on non root tables, by default this feature is allowed.</p> <h3>Table</h3>
<p><i>mlx5dv_dr_table_create()</i> creates a DR table in the <b>domain</b>, at the appropriate <b>level</b>, and can be used with <i>mlx5dv_dr_matcher_create()</i>, <i>mlx5dv_dr_action_create_dest_table()</i> and <i>mlx5dv_dr_action_create_dest_root_table</i>. All packets start traversing the steering domain tree at table <b>level</b> zero (0). Using rule and action, packets can by redirected to other tables in the domain.</p>
<p>A table should be destroyed by calling <i>mlx5dv_dr_table_destroy()</i> once all depended resources are released.</p> <h3>Matcher</h3>
<p><i>mlx5dv_dr_matcher_create()</i> create a matcher object in <b>table</b>, at sorted <b>priority</b> (lower value is check first). A matcher can hold multiple rules, all with identical <b>mask</b> of type <i>struct mlx5dv_flow_match_parameters</i> which represents the exact attributes to be compared by HW steering. The <b>match_criteria_enable</b> and <b>mask</b> are defined in a device spec format. Only the fields that where masked in the <i>matcher</i> should be filled by the rule in <i>mlx5dv_dr_rule_create()</i>.</p>
<p>A matcher should be destroyed by calling <i>mlx5dv_dr_matcher_destroy()</i> once all depended resources are released.</p>
<p><i>mlx5dv_dr_matcher_set_layout()</i> is used to set specific layout parameters of a matcher, on some conditions setting some attributes might not be supported, in such cases ENOTSUP will be returned. <b>flags</b> should be a set of type <i>enum</i> <i>mlx5dv_dr_matcher_layout_flags</i>:</p>
<p><b>MLX5DV_DR_MATCHER_LAYOUT_RESIZABLE</b>: The matcher can resize its scale and resources according to the rules that are inserted or removed.</p>
<p><b>MLX5DV_DR_MATCHER_LAYOUT_NUM_RULE</b>: Indicates a hint from the application about the number of the rules the matcher is expected to handle. This allows preallocation of matcher resources for faster rule updates when using with non-resizable layout mode.</p> <h3>Actions</h3>
<p>A set of action create API are defined by <i>mlx5dv_dr_action_create_*()</i>. All action are created as <i>struct mlx5dv_dr_action</i>. An action should be destroyed by calling <i>mlx5dv_dr_action_destroy()</i> once all depended rules are destroyed.</p>
<p>When an action handle is reused for multiple rules, the same action will be executed. e.g.: action `count' will count multiple flows rules on the same HW flow counter context. action `drop' will drop packets of different rule from any matcher.</p>
<p>Action: Drop <i>mlx5dv_dr_action_create_drop</i> create a terminating action which drops packets. Can not be mixed with Destination actions.</p>
<p>Action: Default miss <i>mlx5dv_dr_action_create_default_miss</i> create a terminating action which will execute the default behavior based on the domain type.</p>
<p>Action: Tag <i>mlx5dv_dr_action_create_tag</i> creates a non-terminating action which tags packets with <b>tag_value</b>. The <b>tag_value</b> is available in the CQE of the packet received. Valid only on domain type NIC_RX.</p>
<p>Action: Destination <i>mlx5dv_dr_action_create_dest_ibv_qp</i> creates a terminating action delivering the packet to a QP, defined by <b>ibqp</b>. Valid only on domain type NIC_RX. <i>mlx5dv_dr_action_create_dest_table</i> creates a forwarding action to another flow table, defined by <b>table</b>. The destination <b>table</b> must be from the same domain with a level higher than zero. <i>mlx5dv_dr_action_create_dest_root_table</i> creates a forwarding action to another priority inside a root flow table, defined by <b>table</b> and <b>priority</b>. <i>mlx5dv_dr_action_create_dest_vport</i> creates a forwarding action to a <b>vport</b> on the same <b>domain</b>. Valid only on domain type FDB. <i>mlx5dv_dr_action_create_dest_ib_port</i> creates a forwarding action to a <b>ib_port</b> on the same <b>domain</b>. The valid range of ports is a based on the capability phys_port_cnt_ex provided by ibq_query_device_ex and it is possible to query the ports details using mlx5dv_query_port. Action is supported only on domain type FDB. <i>mlx5dv_dr_action_create_dest_devx_tir</i> creates a terminating action delivering the packet to a TIR, defined by <b>devx_obj</b>. Valid only on domain type NIC_RX.</p>
<p>Action: Array <i>mlx5dv_dr_action_create_dest_array</i> creates an action which replicates a packet to multiple destinations. <b>num_dest</b> defines the number of replication destinations. Each <b>dests</b> destination array entry can be of different <b>type</b>. Use type MLX5DV_DR_ACTION_DEST for direct forwarding to an action destination. Use type MLX5DV_DR_ACTION_DEST_REFORMAT when reformat action should be performed on the packet before it is forwarding to the destination action.</p>
<p>Action: Packet Reformat <i>mlx5dv_dr_action_create_packet_reformat</i> create a packet reformat context and action in the <b>domain</b>. The <b>reformat_type</b>, <b>data_sz</b> and <b>data</b> are defined in <i>man mlx5dv_create_flow_action_packet_reformat</i>.</p>
<p>Action: Modify Header <i>mlx5dv_dr_action_create_modify_header</i> create a modify header context and action in the <b>domain</b>. The <b>actions_sz</b> and <b>actions</b> are defined in <i>man</i> <i>mlx5dv_create_flow_action_modify_header</i>.</p>
<p>Action: Flow Count <i>mlx5dv_dr_action_create_flow_counter</i> creates a flow counter action from a DEVX flow counter object, based on <b>devx_obj</b> and specific counter index from <b>offset</b> in the counter bulk.</p>
<p>Action: ASO <i>mlx5dv_dr_action_create_aso</i> receives a <b>domain</b> pointer and creates an ASO action from the DEVX ASO object, based on <b>devx_obj</b>. Use <b>offset</b> to select the specific ASO object in the <b>devx_obj</b> bulk. DR rules using this action can optionally update the ASO object value according to <b>flags</b> to choose the specific wanted behavior of this object. After a packet hits the rule with the ASO object the value of the ASO object will be copied into the chosen <b>return_reg_c</b> which can be used for match in following DR rules.</p>
<p><i>mlx5dv_dr_action_modify_aso</i> modifies ASO action <b>action</b> with new values for <b>offset</b>, <b>return_reg_c</b> and <b>flags</b>. Only new DR rules using this <b>action</b> will use the modified values. Existing DR rules do not change the HW action values stored.</p>
<p><b>flags</b> can be set to one of the types of <i>mlx5dv_dr_action_aso_first_hit_flags</i> or <i>mlx5dv_dr_action_aso_flow_meter_flags</i> or <i>mlx5dv_dr_action_aso_ct_flags</i>: <b>MLX5DV_DR_ACTION_ASO_FIRST_HIT_FLAGS_SET</b>: is used to set the ASO first hit object context, else the context is only copied to the return_reg_c. <b>MLX5DV_DR_ACTION_FLAGS_ASO_FLOW_METER_RED</b>: is used to indicate to update the initial color in ASO flow meter object value to red. <b>MLX5DV_DR_ACTION_FLAGS_ASO_FLOW_METER_YELLOW</b>: is used to indicate to update the initial color in ASO flow meter object value to yellow. <b>MLX5DV_DR_ACTION_FLAGS_ASO_FLOW_METER_GREEN</b>: is used to indicate to update the initial color in ASO flow meter object value to green. <b>MLX5DV_DR_ACTION_FLAGS_ASO_FLOW_METER_UNDEFINED</b>: is used to indicate to update the initial color in ASO flow meter object value to undefined. <b>MLX5DV_DR_ACTION_FLAGS_ASO_CT_DIRECTION_INITIATOR</b>: is used to indicate the TCP connection direction the SYN packet was sent on. <b>MLX5DV_DR_ACTION_FLAGS_ASO_CT_DIRECTION_RESPONDER</b>: is used to indicate the TCP connection direction the SYN-ACK packet was sent on.</p>
<p>Action: Meter <i>mlx5dv_dr_action_create_flow_meter</i> creates a meter action based on the flow meter parameters. The paramertes are according to the device specification. <i>mlx5dv_dr_action_modify_flow_meter</i> modifies existing flow meter <b>action</b> based on <b>modify_field_select</b>. <b>modify_field_select</b> is according to the device specification.</p>
<p>Action: Sampler <i>mlx5dv_dr_action_create_flow_sampler</i> creates a sampler action, allowing us to duplicate and sample a portion of traffic. Packets steered to the sampler action will be sampled with an approximate probability of 1/sample_ratio provided in <b>attr</b>, and sample_actions provided in <b>attr</b> will be executed over them. All original packets will be steered to default_next_table in <b>attr</b>. A modify header format SET_ACTION data can be provided in action of <b>attr</b>, which can be executed on packets before going to default flow table. On some devices, this is required to set register value.</p>
<p>Action Flags: action <b>flags</b> can be set to one of the types of <i>enum mlx5dv_dr_action_flags</i>:</p>
<p>Action: Pop Vlan <i>mlx5dv_dr_action_create_pop_vlan</i> creates a pop vlan action which removes VLAN tags from packets layer 2.</p>
<p>Action: Push Vlan <i>mlx5dv_dr_action_create_push_vlan</i> creates a push vlan action which adds VLAN tags to packets layer 2.</p>
<p><b>MLX5DV_DR_ACTION_FLAGS_ROOT_LEVEL</b>: is used to indicate the action is targeted for flow table in level=0 (ROOT) of the specific domain.</p> <h3>Rule</h3>
<p><i>mlx5dv_dr_rule_create()</i> creates a HW steering rule entry in <b>matcher</b>. The <b>value</b> of type <i>struct</i> <i>mlx5dv_flow_match_parameters</i> holds the exact attribute values of the steering rule to be matched, in a device spec format. Only the fields that where masked in the <i>matcher</i> should be filled. HW will perform the set of <b>num_actions</b> from the <b>action</b> array of type <i>struct mlx5dv_dr_action</i>, once a packet matches the exact <b>value</b> of the rule (referred to as a `hit').</p>
<p><i>mlx5dv_dr_rule_destroy()</i> destroys the rule.</p> <h3>Other</h3>
<p><i>mlx5dv_dr_aso_other_domain_link()</i> links the ASO devx object, <b>devx_obj</b> to a domain <b>dmn</b>, this will allow creating a rule with ASO action using the given object on the linked domain <b>dmn</b>. <b>peer_dmn</b> is the domain that the ASO devx object was created on. <b>dmn</b> is the domain that ASO devx object will be linked to. <b>flags</b> choose the specific wanted behavior of this object according to the flags, same as for ASO action creation flags. <b>regc_index</b> After a packet hits the rule with the ASO object the value of the ASO object will be copied into the regc register indicated by this param, and then we can use the value for matching in the following DR rules.</p>
<p><i>mlx5dv_dr_aso_other_domain_unlink()</i> will unlink the <b>devx_obj</b> from the linked <b>dmn</b>. <b>dmn</b> is the domain that ASO devx object is linked to.</p> <h2>RETURN VALUE</h2>
<p>The create API calls will return a pointer to the relevant object: table, matcher, action, rule. on failure, NULL will be returned and errno will be set.</p>
<p>The destroy API calls will returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>LIMITATIONS</h2>
<p>Application can verify is a feature is supported by <i>trail and</i> <i>error</i>. No capabilities are exposed, as the combination of all the options exposed are way to large to define.</p>
<p>Tables are size less by definition. They are expected to grow and shrink to accommodate for all rules, according to driver capabilities. Once reaching a limit, an error is returned.</p>
<p>Matchers in same priority, in the same table, will have undefined ordered.</p>
<p>A rule with identical value pattern to another rule on a given matcher are rejected.</p>
<p>IP version in matcher mask and rule should be equal and set to 4, 6 or 0. # SEE ALSO</p>
<p><b><a href="/docs/linux/man/3-mlx5dv_open_device/">mlx5dv_open_device</a>(3)</b>, <b><a href="/docs/linux/man/3-mlx5dv_create_flow_action_packet_reformat/">mlx5dv_create_flow_action_packet_reformat</a>(3)</b>, <b><a href="/docs/linux/man/3-mlx5dv_create_flow_action_modify_header/">mlx5dv_create_flow_action_modify_header</a>(3)</b>.</p> <h2>AUTHOR</h2>
<p>Alex Rosenbaum <a href="mailto:alexr@mellanox.com">alexr@mellanox.com</a> Alex Vesker <a href="mailto:valex@mellanox.com">valex@mellanox.com</a></p>
