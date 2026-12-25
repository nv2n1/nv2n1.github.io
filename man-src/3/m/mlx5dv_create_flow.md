---

title: "mlx5dv_create_flow(3)"
name: "mlx5dv_create_flow"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_create_flow/"
description: "mlx5dv_create_flow – creates a steering flow rule"
---

<p>mlx5dv_create_flow – creates a steering flow rule</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> ibv_flow *
mlx5dv_create_flow(<b>struct</b> mlx5dv_flow_matcher *flow_matcher,
           <b>struct</b> mlx5dv_flow_match_parameters *match_value,
           size_t num_actions,
           <b>struct</b> mlx5dv_flow_action_attr actions_attr[])
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>mlx5dv_create_flow()</b> creates a steering flow rule with the ability to specify specific driver properties.</p> <h2>ARGUMENTS</h2>
<p>Please see <i><a href="/docs/linux/man/3-mlx5dv_create_flow_matcher/">mlx5dv_create_flow_matcher</a>(3)</i> for <i>flow_matcher</i> and <i>match_value</i>.</p>
<dl> 
<dt><i>num_actions</i></dt> 
<dd>Specifies how many actions are passed in <i>actions_attr</i></dd>
</dl> <h3><i>actions_attr</i></h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_flow_action_attr {
    <b>enum</b> mlx5dv_flow_action_type type;
    <b>union</b> {
        <b>struct</b> ibv_qp *qp;
        <b>struct</b> ibv_counters *counter;
        <b>struct</b> ibv_flow_action *action;
        uint32_t tag_value;
        <b>struct</b> mlx5dv_devx_obj *obj;
        <b>struct</b> {
            <b>struct</b> mlx5dv_devx_obj *obj;
            uint32_t offset;
        } bulk_obj;
    };
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>type</i></dt> 
<dd>MLX5DV_FLOW_ACTION_DEST_IBV_QP The QP passed will receive the matched packets. MLX5DV_FLOW_ACTION_IBV_FLOW_ACTION The flow action to be applied. MLX5DV_FLOW_ACTION_TAG Flow tag to be provided in work completion. MLX5DV_FLOW_ACTION_DEST_DEVX The DEVX destination object for the matched packets. MLX5DV_FLOW_ACTION_COUNTERS_DEVX The DEVX counter object for the matched packets. MLX5DV_FLOW_ACTION_DEFAULT_MISS Steer the packet to the default miss destination. MLX5DV_FLOW_ACTION_DROP Action is dropping the matched packet. MLX5DV_FLOW_ACTION_COUNTERS_DEVX_WITH_OFFSET The DEVX bulk counter object and its counter offset for the matched packets.</dd> 
<dt><i>qp</i></dt> 
<dd>QP passed, to be used with <i>type</i> <i>MLX5DV_FLOW_ACTION_DEST_IBV_QP</i>.</dd> 
<dt><i>action</i></dt> 
<dd>Flow action, to be used with <i>type</i> <i>MLX5DV_FLOW_ACTION_IBV_FLOW_ACTION</i> see <i><a href="/docs/linux/man/3-mlx5dv_create_flow_action_modify_header/">mlx5dv_create_flow_action_modify_header</a>(3)</i> and <i><a href="/docs/linux/man/3-mlx5dv_create_flow_action_packet_reformat/">mlx5dv_create_flow_action_packet_reformat</a>(3)</i>.</dd> 
<dt><i>tag_value</i></dt> 
<dd>tag value to be passed in the work completion, to be used with <i>type</i> <i>MLX5DV_FLOW_ACTION_TAG</i> see <i><a href="/docs/linux/man/3-ibv_create_cq_ex/">ibv_create_cq_ex</a>(3)</i>.</dd> 
<dt><i>obj</i></dt> 
<dd>DEVX object, to be used with <i>type</i> <i>MLX5DV_FLOW_ACTION_DEST_DEVX</i> or by <i>MLX5DV_FLOW_ACTION_COUNTERS_DEVX</i> or by <i>MLX5DV_FLOW_ACTION_COUNTERS_DEVX_WITH_OFFSET</i>.</dd> 
<dt><i>offset</i></dt> 
<dd>offset to the target counter within a bulk DEVX object, to be used with <i>type</i> <i>MLX5DV_FLOW_ACTION_COUNTERS_DEVX_WITH_OFFSET</i></dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>mlx5dv_create_flow</b> returns a pointer to the created flow rule, on error NULL will be returned and errno will be set.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-mlx5dv_create_flow_action_modify_header/">mlx5dv_create_flow_action_modify_header</a>(3)</i>, <i><a href="/docs/linux/man/3-mlx5dv_create_flow_action_packet_reformat/">mlx5dv_create_flow_action_packet_reformat</a>(3)</i>, <i><a href="/docs/linux/man/3-mlx5dv_create_flow_matcher/">mlx5dv_create_flow_matcher</a>(3)</i>, <i><a href="/docs/linux/man/3-mlx5dv_create_qp/">mlx5dv_create_qp</a>(3)</i>, <i><a href="/docs/linux/man/3-ibv_create_qp_ex/">ibv_create_qp_ex</a>(3)</i> <i><a href="/docs/linux/man/3-ibv_create_cq_ex/">ibv_create_cq_ex</a>(3)</i> <i><a href="/docs/linux/man/3-ibv_create_counters/">ibv_create_counters</a>(3)</i></p> <h2>AUTHOR</h2>
<p>Mark Bloch <a href="mailto:marb@mellanox.com">marb@mellanox.com</a></p>
