---
title: "mlx5dv_modify_qp_udp_sport(3)"
name: "mlx5dv_modify_qp_udp_sport"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_modify_qp_udp_sport/"
description: "mlx5dv_modify_qp_udp_sport – Modify the UDP source port of a given QP"
---

<p>mlx5dv_modify_qp_udp_sport – Modify the UDP source port of a given QP</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_modify_qp_udp_sport(<b>struct</b> ibv_qp *qp, uint16_t udp_sport)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The UDP source port is used to create entropy for network routers (ECMP), load balancers and 802.3ad link aggregation switching that are not aware of RoCE IB headers.</p>
<p>This API enables modifying the configured UDP source port of a given RC/UC QP when QP is in RTS state.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>qp</i></dt> 
<dd>The ibv_qp object to issue the action on.</dd> 
<dt><i>udp_sport</i></dt> 
<dd>The UDP source port to set for the QP.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>AUTHOR</h2>
<p>Maor Gottlieb <a href="mailto:maorg@nvidia.com">maorg@nvidia.com</a></p>
