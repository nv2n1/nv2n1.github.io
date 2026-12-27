---
title: "mlx5dv_dci_stream_id_reset(3)"
name: "mlx5dv_dci_stream_id_reset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_dci_stream_id_reset/"
description: "mlx5dv_dci_stream_id_reset – Reset stream_id of a given DCI QP"
---

<p>mlx5dv_dci_stream_id_reset – Reset stream_id of a given DCI QP</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_dci_stream_id_reset(<b>struct</b> ibv_qp *qp, uint16_t stream_id);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Used by SW to reset an errored <i>stream_id</i> in the HW DCI context.</p>
<p>On work completion with error, the application should call ibv_query_qp() to check if the QP was moved to an error state, or it’s still operational (in RTS state), which means that the specific <i>stream_id</i> that caused the completion with error is in error state.</p>
<p>Errors which are stream related will cause only that <i>stream_id’s</i> work request to be flushed as they are handled in order in the send queue. Once all <i>stream_id</i> WR’s are flushed, application should reset the errored <i>stream_id</i> by calling mlx5dv_dci_stream_id_reset(). Work requested for other <i>stream_id’s</i> will continue to be processed by the QP. The DCI QP will move to an error state and stop operating once the number of unique <i>stream_id</i> in error reaches the DCI QP’s `log_num_errored' streams defined by SW.</p>
<p>Application should use the `wr_id' in the ibv_wc to find the <i>stream_id</i> from it’s private context.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>qp</i></dt> 
<dd>The ibv_qp object to issue the action on.</dd> 
<dt><i>stream_id</i></dt> 
<dd>The DCI stream channel id that need to be reset.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>AUTHOR</h2>
<p>Lior Nahmanson <a href="mailto:liorna@nvidia.com">liorna@nvidia.com</a></p>
