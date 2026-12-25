---

title: "mlx5dv_create_flow_action_packet_reformat(3)"
name: "mlx5dv_create_flow_action_packet_reformat"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_create_flow_action_packet_reformat/"
description: "mlx5dv_create_flow_action_packet_reformat – Flow action reformat packet for mlx5 provider"
---

<p>mlx5dv_create_flow_action_packet_reformat – Flow action reformat packet for mlx5 provider</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> ibv_flow_action *
mlx5dv_create_flow_action_packet_reformat(<b>struct</b> ibv_context *ctx,
                      size_t data_sz,
                      void *data,
                      <b>enum</b> mlx5dv_flow_action_packet_reformat_type reformat_type,
                      <b>enum</b> mlx5dv_flow_table_type ft_type)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create a packet reformat flow steering action. It allows adding/removing packet headers.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ctx</i></dt> 

<dd> <pre>  RDMA device context to create the action on.
    </pre> </dd></dl>
<dl> 
<dt><i>data_sz</i></dt> 

<dd> <pre>  The size of *data* buffer.
    </pre> </dd></dl>
<dl> 
<dt><i>data</i></dt> 

<dd> <pre>  A buffer which contains headers in case the actions requires them.
    </pre> </dd></dl>
<dl> 
<dt><i>reformat_type</i></dt> 

<dd> <pre>  The reformat type to be create. Use enum mlx5dv_flow_action_packet_reformat_type.
    </pre> </dd></dl>
<p>MLX5DV_FLOW_ACTION_PACKET_REFORMAT_TYPE_L2_TUNNEL_TO_L2: Decap a generic L2 tunneled packet up to inner L2. MLX5DV_FLOW_ACTION_PACKET_REFORMAT_TYPE_L2_TO_L2_TUNNEL: Generic encap, <i>data</i> should contain the encapsulating headers. MLX5DV_FLOW_ACTION_PACKET_REFORMAT_TYPE_L3_TUNNEL_TO_L2: Will do decap where the inner packet starts from L3. <i>data</i> should be MAC or MAC + vlan (14 or 18 bytes) to be appended to the packet after the decap action. MLX5DV_FLOW_ACTION_PACKET_REFORMAT_TYPE_L2_TO_L3_TUNNEL: Will do encap where is L2 of the original packet will not be included. <i>data</i> should be the encapsulating header.</p>
<dl> 
<dt><i>ft_type</i></dt> 

<dd> <pre>  It defines the flow table type to which the packet reformat action
    </pre> </dd></dl>
<p>will be attached.</p> <h2>RETURN VALUE</h2>
<p>Upon success <i>mlx5dv_create_flow_action_packet_reformat</i> will return a new <i>struct ibv_flow_action</i> object, on error NULL will be returned and errno will be set.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-ibv_create_flow/">ibv_create_flow</a>(3)</i>, <i><a href="/docs/linux/man/3-ibv_create_flow_action/">ibv_create_flow_action</a>(3)</i></p>
