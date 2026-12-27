---
title: "mlx5dv_qp_cancel_posted_send_wrs(3)"
name: "mlx5dv_qp_cancel_posted_send_wrs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_qp_cancel_posted_send_wrs/"
description: "mlx5dv_qp_cancel_posted_send_wrs – Cancel all pending send work requests with supplied WRID in a QP in SQD state"
---

<p>mlx5dv_qp_cancel_posted_send_wrs – Cancel all pending send work requests with supplied WRID in a QP in SQD state</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_qp_cancel_posted_send_wrs(<b>struct</b> mlx5dv_qp_ex *mqp, uint64_t wr_id);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The canceled work requests are replaced with NOPs (no operation), and will generate good completions according to the signaling originally requested in the send flags, or “flushed” completions in case the QP goes to error. A work request can only be canceled when the QP is in SQD state.</p>
<p>The cancel function is a part of the signature pipelining feature. The feature allows posting a signature related transfer operation together with a SEND with a good response to the client. Normally, the application must wait for the transfer to end, check the MKEY for errors, and only then send a good or bad response. However this increases the latency of the good flow of a transaction.</p>
<p>To enable this feature, a QP must be created with the <b>MLX5DV_QP_CREATE_SIG_PIPELINING</b> creation flag. Such QP will stop after a transfer operation that failed signature validation in SQD state. <b>IBV_EVENT_SQ_DRAINED</b> is generated to inform about the new state.</p>
<p>The SEND operation that might need to be canceled due to a bad signature of a previous operation must be posted with the <b>IBV_SEND_FENCE</b> option in <b>ibv_qp_ex-&gt;wr_flags</b> field.</p>
<p>When QP stopped at SQD, it means that at least one WR caused signature error. It may not be the last WR. It may be that more than one WRs cause signature errors by the time the QP finally stopped. It is guaranteed that the QP has stopped somewhere between the WQE that generated the signature error, and the next WQE that has <b>IBV_SEND_FENCE</b> on it.</p>
<p>Software must handle the SQD event as described below:</p>
<dl> 
<dt>1.</dt> 
<dd>Poll everything (polling until 0 once) on the respective CQ, allowing the discovery of all possible signature errors.</dd> 
<dt>2.</dt> 
<dd>Look through all “open” transactions, check related signature MKEYs using <b>mlx5dv_mkey_check</b>(3), find the one with the signature error, get a <b>WRID</b> from the operation software context and handle the failed operation.</dd> 
<dt>3.</dt> 
<dd>Cancel the SEND WR by the WRID using <b>mlx5dv_qp_cancel_posted_send_wrs</b>().</dd> 
<dt>4.</dt> 
<dd>Modify the QP back to RTS state.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>mqp</i></dt> 
<dd>The QP to investigate, which must be in SQD state.</dd> 
<dt><i>wr_id</i></dt> 
<dd>The WRID to cancel.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Number of work requests that were canceled, or -errno on error.</p> <h2>NOTES</h2>
<p>A DEVX context should be opened by using <b><a href="/docs/linux/man/3-mlx5dv_open_device/">mlx5dv_open_device</a></b>(3).</p>
<p>Must be called with a QP in SQD state.</p>
<p>QP should be created with <b>MLX5DV_QP_CREATE_SIG_PIPELINING</b> creation flag. Application must listen on QP events, and expect a SQD event.</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_mkey_check</b>(3), <b>mlx5dv_wr_mkey_configure</b>(3), <b>mlx5dv_wr_set_mkey_sig_block</b>(3), <b><a href="/docs/linux/man/3-mlx5dv_create_mkey/">mlx5dv_create_mkey</a></b>(3), <b><a href="/docs/linux/man/3-mlx5dv_destroy_mkey/">mlx5dv_destroy_mkey</a></b>(3)</p> <h2>AUTHORS</h2>
<p>Oren Duer <a href="mailto:oren@nvidia.com">oren@nvidia.com</a></p>
<p>Sergey Gorenko <a href="mailto:sergeygo@nvidia.com">sergeygo@nvidia.com</a></p>
