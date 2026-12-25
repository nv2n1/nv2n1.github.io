---

title: "mlx5dv_create_flow_action_modify_header(3)"
name: "mlx5dv_create_flow_action_modify_header"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_create_flow_action_modify_header/"
description: "mlx5dv_create_flow_action_modify_header – Flow action modify header for mlx5 provider"
---

<p>mlx5dv_create_flow_action_modify_header – Flow action modify header for mlx5 provider</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> ibv_flow_action *
mlx5dv_create_flow_action_modify_header(<b>struct</b> ibv_context *ctx,
                    size_t actions_sz,
                    uint64_t actions[],
                    <b>enum</b> mlx5dv_flow_table_type ft_type)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a modify header flow steering action, it allows mutating a packet header.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ctx</i></dt> 
<dd>RDMA device context to create the action on.</dd> 
<dt><i>actions_sz</i></dt> 
<dd>The size of <i>actions</i> buffer in bytes.</dd> 
<dt><i>actions</i></dt> 
<dd>A buffer which contains modify actions provided in device spec format (i.e. be64).</dd> 
<dt><i>ft_type</i></dt> 
<dd>Defines the flow table type to which the modify header action will be attached.</dd>
</dl>
<p>MLX5DV_FLOW_TABLE_TYPE_NIC_RX: RX FLOW TABLE MLX5DV_FLOW_TABLE_TYPE_NIC_TX: TX FLOW TABLE</p> <h2>RETURN VALUE</h2>
<p>Upon success <i>mlx5dv_create_flow_action_modify_header</i> will return a new <i>struct ibv_flow_action</i> object, on error NULL will be returned and errno will be set.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-ibv_create_flow/">ibv_create_flow</a>(3)</i>, <i><a href="/docs/linux/man/3-ibv_create_flow_action/">ibv_create_flow_action</a>(3)</i></p>
