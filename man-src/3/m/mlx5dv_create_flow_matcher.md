---

title: "mlx5dv_create_flow_matcher(3)"
name: "mlx5dv_create_flow_matcher"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_create_flow_matcher/"
description: "mlx5dv_create_flow_matcher – creates a matcher to be used with mlx5dv_create_flow(3)"
---

<p>mlx5dv_create_flow_matcher – creates a matcher to be used with <i><a href="/docs/linux/man/3-mlx5dv_create_flow/">mlx5dv_create_flow</a>(3)</i></p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_flow_matcher *
mlx5dv_create_flow_matcher(<b>struct</b> ibv_context *context,
               <b>struct</b> mlx5dv_flow_matcher_attr *attr)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>mlx5dv_create_flow_matcher()</b> creates a flow matcher (mask) to be used with <i><a href="/docs/linux/man/3-mlx5dv_create_flow/">mlx5dv_create_flow</a>(3)</i>.</p> <h2>ARGUMENTS</h2>
<p>Please see <i><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a>(3)</i> for <i>context</i>.</p> <h3><i>attr</i></h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_flow_matcher_attr {
    <b>enum</b> ibv_flow_attr_type type;
    uint32_t flags; <i>/* From enum ibv_flow_flags */</i>
    uint16_t priority;
    uint8_t match_criteria_enable; <i>/* Device spec format */</i>
    <b>struct</b> mlx5dv_flow_match_parameters *match_mask;
    uint64_t comp_mask;
    <b>enum</b> mlx5dv_flow_table_type ft_type;
    uint32_t ib_port;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>type</i></dt> 
<dd>Type of matcher to be created: IBV_FLOW_ATTR_NORMAL: Normal rule according to specification.</dd> 
<dt><i>flags</i></dt> 
<dd>special flags to control rule: 0: Nothing or zero value means matcher will store ingress flow rules. IBV_FLOW_ATTR_FLAGS_EGRESS: Specified this matcher will store egress flow rules.</dd> 
<dt><i>priority</i></dt> 
<dd>See <i><a href="/docs/linux/man/3-ibv_create_flow/">ibv_create_flow</a>(3)</i>.</dd> 
<dt><i>match_criteria_enable</i></dt> 
<dd>What match criteria is configured in <i>match_mask</i>, passed in device spec format.</dd>
</dl> <h3><i>match_mask</i></h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_flow_match_parameters {
    size_t match_sz;
    uint64_t match_buf[]; <i>/* Device spec format */</i>
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>match_sz</i></dt> 
<dd>Size in bytes of <i>match_buf</i>.</dd> 
<dt><i>match_buf</i></dt> 
<dd>Set which mask to be used, passed in device spec format.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>MLX5DV_FLOW_MATCHER_MASK_FT_TYPE for <i>ft_type</i></dd>
</dl>
<p>MLX5DV_FLOW_MATCHER_MASK_IB_PORT for <i>ib_port</i></p> <h3><i>ft_type</i></h3>
<p>Specified in which flow table type, the matcher will store the flow rules: MLX5DV_FLOW_TABLE_TYPE_NIC_RX: Specified this matcher will store ingress flow rules. MLX5DV_FLOW_TABLE_TYPE_NIC_TX Specified this matcher will store egress flow rules. MLX5DV_FLOW_TABLE_TYPE_FDB : Specified this matcher will store FDB rules. MLX5DV_FLOW_TABLE_TYPE_RDMA_RX: Specified this matcher will store ingress RDMA flow rules. MLX5DV_FLOW_TABLE_TYPE_RDMA_TX: Specified this matcher will store egress RDMA flow rules. MLX5DV_FLOW_TABLE_TYPE_RDMA_TRANSPORT_RX: Specified this matcher will store RDMA transport domain flow rules. MLX5DV_FLOW_TABLE_TYPE_RDMA_TRANSPORT_TX: Specified this matcher will store RDMA transport domain flow rules.</p> <h3><i>ib_port</i></h3>
<p>Specified to which vport attach the matcher, this is valid and required only when creating the steering RDMA transport domain flow table: MLX5DV_FLOW_TABLE_TYPE_RDMA_TRANSPORT_RX MLX5DV_FLOW_TABLE_TYPE_RDMA_TRANSPORT_TX</p> <h2>RETURN VALUE</h2>
<p><b>mlx5dv_create_flow_matcher</b> returns a pointer to <i>mlx5dv_flow_matcher</i>, on error NULL will be returned and errno will be set.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a>(3)</i>, <i><a href="/docs/linux/man/3-ibv_create_flow/">ibv_create_flow</a>(3)</i></p> <h2>AUTHOR</h2>
<p>Mark Bloch <a href="mailto:markb@mellanox.com">markb@mellanox.com</a></p>
