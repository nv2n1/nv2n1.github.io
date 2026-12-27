---
title: "mlx5dv_map_ah_to_qp(3)"
name: "mlx5dv_map_ah_to_qp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_map_ah_to_qp/"
description: "mlx5dv_map_ah_to_qp – Map the destination path information in address handle (AH) to the information extracted from the qp."
---

<p>mlx5dv_map_ah_to_qp – Map the destination path information in address handle (AH) to the information extracted from the qp.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_map_ah_to_qp(<b>struct</b> ibv_ah *ah, uint32_t qp_num);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This API maps the destination path information in address handle (<i>ah</i>) to the information extracted from the qp (e.g. congestion control from ECE).</p>
<p>This API serves as an enhancement to DC and UD QPs to achieve better performance by using per-address congestion control (CC) algorithms, enabling DC/UD QPs to use multiple CC algorithms in the same datacenter.</p>
<p>The mapping created by this API is implicitly destroyed when the address handle is destroyed. It is not affected by the destruction of QP <i>qp_num</i>.</p>
<p>A duplicate mapping to the same address handle is ignored. As this API is just a hint for the hardware in this case it would do nothing and return success regardless of the new qp_num ECE.</p>
<p>The function must be called after ECE negotiation/preconfiguration was done by some external means.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ah</i></dt> 
<dd>The target’s address handle.</dd> 
<dt><i>qp_num</i></dt> 
<dd>The initiator QP from which congestion control information is extracted from its ECE.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon success, returns 0; Upon failure, the value of errno is returned.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a>(7)</i>, <i>rdma_get_remote_ece(3)</i>, <i>ibv_query_ece(3)</i>, <i>ibv_set_ece(3)</i></p> <h2>AUTHOR</h2>
<p>Yochai Cohen <a href="mailto:yochai@nvidia.com">yochai@nvidia.com</a></p>
<p>Patrisious Haddad <a href="mailto:phaddad@nvidia.com">phaddad@nvidia.com</a></p>
