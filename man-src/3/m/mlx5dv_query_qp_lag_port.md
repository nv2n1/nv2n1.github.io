---
title: "mlx5dv_query_qp_lag_port(3)"
name: "mlx5dv_query_qp_lag_port"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_query_qp_lag_port/"
description: "mlx5dv_query_qp_lag_port – Query the lag port information of a given QP"
---

<p>mlx5dv_query_qp_lag_port – Query the lag port information of a given QP</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_query_qp_lag_port(<b>struct</b> ibv_qp *qp, uint8_t *port_num,
                 uint8_t *active_port_num);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This API returns the configured and active port num of a given QP in mlx5 devices.</p>
<p>The active port num indicates which port that the QP sends traffic out in a LAG configuration.</p>
<p>The num_lag_ports field of struct mlx5dv_context greater than 1 means LAG is supported on this device.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>qp</i></dt> 
<dd>The ibv_qp object to issue the action on.</dd> 
<dt><i>port_num</i></dt> 
<dd>The configured port num of the QP.</dd> 
<dt><i>active_port_num</i></dt> 
<dd>The current port num of the QP, which may different from the configured value because of the bonding status.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>0 on success; EOPNOTSUPP if not in LAG mode, or other errno value on other failures.</p> <h2>SEE ALSO</h2>
<p><i>mlx5dv_modify_qp_lag_port(3)</i></p> <h2>AUTHOR</h2>
<p>Aharon Landau <a href="mailto:aharonl@mellanox.com">aharonl@mellanox.com</a></p>
