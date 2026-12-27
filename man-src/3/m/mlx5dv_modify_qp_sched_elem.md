---
title: "mlx5dv_modify_qp_sched_elem(3)"
name: "mlx5dv_modify_qp_sched_elem"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_modify_qp_sched_elem/"
description: "mlx5dv_modify_qp_sched_elem – Connect a QP with a requestor and/or a responder scheduling element"
---

<p>mlx5dv_modify_qp_sched_elem – Connect a QP with a requestor and/or a responder scheduling element</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>int mlx5dv_modify_qp_sched_elem(<b>struct</b> ibv_qp *qp,
                <b>struct</b> mlx5dv_sched_leaf *requestor,
                <b>struct</b> mlx5dv_sched_leaf *responder);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The QP scheduling element (SE) allows the association of a QP to a SE tree. The SE is described in <i>mlx5dv_sched_node_create(3)</i> man page.</p>
<p>By default, all QPs are not associated to SE. The default setting is ensuring fair bandwidth allocation with no maximum bandwidth limiting.</p>
<p>A QP can be associate to a requestor and/or a responder SE following the IB spec definition.</p> <h2>RETURN VALUE</h2>
<p>upon success 0 is returned or the value of errno on a failure.</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_sched_node_create</b>(3)</p> <h2>AUTHOR</h2>
<p>Mark Zhang <a href="mailto:markzhang@nvidia.com">markzhang@nvidia.com</a> Ariel Almog <a href="mailto:ariela@nvidia.com">ariela@nvidia.com</a></p>
