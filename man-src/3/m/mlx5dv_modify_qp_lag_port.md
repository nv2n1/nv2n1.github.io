---
title: "mlx5dv_modify_qp_lag_port(3)"
name: "mlx5dv_modify_qp_lag_port"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_modify_qp_lag_port/"
description: "mlx5dv_modify_qp_lag_port – Modify the lag port information of a given QP"
---

<p>mlx5dv_modify_qp_lag_port – Modify the lag port information of a given QP</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_modify_qp_lag_port(<b>struct</b> ibv_qp *qp, uint8_t port_num);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This API enables modifying the configured port num of a given QP.</p>
<p>If the QP state is modified later, the port num may be implicitly re-configured.</p>
<p>Use query mlx5dv_query_qp_lag_port to check the configured and active port num values.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>qp</i></dt> 
<dd>The ibv_qp object to issue the action on.</dd> 
<dt><i>port_num</i></dt> 
<dd>The port_num to set for the QP.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>0 on success; EOPNOTSUPP if not in LAG mode, or other errno value on other failures.</p> <h2>SEE ALSO</h2>
<p><i>mlx5dv_query_qp_lag_port(3)</i></p> <h2>AUTHOR</h2>
<p>Aharon Landau <a href="mailto:aharonl@mellanox.com">aharonl@mellanox.com</a></p>
