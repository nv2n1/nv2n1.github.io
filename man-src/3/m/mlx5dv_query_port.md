---
title: "mlx5dv_query_port(3)"
name: "mlx5dv_query_port"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_query_port/"
description: "mlx5dv_query_port – Query non standard attributes of IB device port."
---

<p>mlx5dv_query_port – Query non standard attributes of IB device port.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_query_port(<b>struct</b> ibv_context *context,
              uint32_t port_num,
              <b>struct</b> mlx5dv_port *info);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Query port info which can be used for some device commands over the DEVX interface and when directly accessing the hardware resources.</p>
<p>A function that lets a user query hardware and configuration attributes associated with the port.</p> <h2>USAGE</h2>
<p>A user should provide the port number to query. On successful query <i>flags</i> will store a subset of the requested attributes which are supported/relevant for that port.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>RDMA device context to work on.</dd> 
<dt><i>port_num</i></dt> 
<dd>Port number to query.</dd> 
<dt>## <i>info</i></dt> 
<dd>Stores the returned attributes from the kernel.</dd>
<dd> <pre><b>struct</b> mlx5dv_port {
    uint64_t flags;
    uint16_t vport;
    uint16_t vport_vhca_id;
    uint16_t esw_owner_vhca_id;
    uint16_t rsvd0;
    uint64_t vport_steering_icm_rx;
    uint64_t vport_steering_icm_tx;
    <b>struct</b> mlx5dv_reg reg_c0;
};
    </pre> </dd></dl>
<dl> 
<dt><i>flags</i></dt> 
<dd>Bit field of attributes, on successful query <i>flags</i> stores the valid filled attributes.</dd>
</dl>
<p>MLX5DV_QUERY_PORT_VPORT: The vport number of that port. MLX5DV_QUERY_PORT_VPORT_VHCA_ID: The VHCA ID of <i>vport_num</i>. MLX5DV_QUERY_PORT_ESW_OWNER_VHCA_ID: The E-Switch owner of <i>vport_num</i>. MLX5DV_QUERY_PORT_VPORT_STEERING_ICM_RX: The ICM RX address when directing traffic. MLX5DV_QUERY_PORT_VPORT_STEERING_ICM_TX: The ICM TX address when directing traffic. MLX5DV_QUERY_PORT_VPORT_REG_C0: Register C0 value used to identify egress of <i>vport_num</i>.</p>
<dl> 
<dt><i>vport</i></dt> 
<dd>The VPORT number of that port.</dd> 
<dt><i>vport_vhca_id</i></dt> 
<dd>The VHCA ID of <i>vport_num</i>.</dd> 
<dt><i>rsvd0</i></dt> 
<dd>A reserved field. Not to be used.</dd> 
<dt><i>esw_owner_vhca_id</i></dt> 
<dd>The E-Switch owner of <i>vport_num</i>.</dd> 
<dt><i>vport_steering_ica_rx</i></dt> 
<dd>The ICM RX address when directing traffic.</dd> 
<dt><i>vport_steering_icm_tx</i></dt> 
<dd>The ICM TX address when directing traffic.</dd> 
<dt>## reg_c0</dt> 
<dd>Register C0 value used to identify traffic of <i>vport_num</i>.</dd>
<dd> <pre><b>struct</b> mlx5dv_reg {
        uint32_t value;
        uint32_t mask;
};
    </pre> </dd></dl>
<dl> 
<dt><i>value</i></dt> 
<dd>The value that should be used as match.</dd> 
<dt><i>mask</i></dt> 
<dd>The mask that should be used when matching.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre><b>for</b> (i = 1; i &lt;= ports; i++) {
    ret = mlx5dv_query_port(context, i, &amp;port_info);
    <b>if</b> (ret) {
        printf(&quot;Error querying port %d\n&quot;, i);
        <b>break</b>;
    }
    printf(&quot;Port: %d:\n&quot;, i);
    <b>if</b> (port_info.flags &amp; MLX5DV_QUERY_PORT_VPORT)
        printf(&quot;\tvport_num: 0x%x\n&quot;, port_info.vport_num);
    <b>if</b> (port_info.flags &amp; MLX5DV_QUERY_PORT_VPORT_REG_C0)
        printf(&quot;\treg_c0: val: 0x%x mask: 0x%x\n&quot;,
                port_info.reg_c0.value,
                port_info.reg_c0.mask);
}
    </pre> </dd>
</dl>
<p>Mark Bloch <a href="mailto:mbloch@nvidia.com">mbloch@nvidia.com</a></p>
