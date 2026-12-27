---
title: "mlx5dv_wr_set_dc_addr_stream(3)"
name: "mlx5dv_wr_set_dc_addr_stream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_wr_set_dc_addr_stream/"
description: "mlx5dv_wr_set_dc_addr – Attach a DC info to the last work request"
---

<p>mlx5dv_wr_set_dc_addr – Attach a DC info to the last work request</p>
<p>mlx5dv_wr_raw_wqe - Build a raw work request</p>
<p>mlx5dv_wr_memcpy - Build a DMA memcpy work request</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
static <b>inline</b> void mlx5dv_wr_set_dc_addr(<b>struct</b> mlx5dv_qp_ex *mqp,
                                         <b>struct</b> ibv_ah *ah,
                                         uint32_t remote_dctn,
                                         uint64_t remote_dc_key);
static <b>inline</b> void mlx5dv_wr_set_dc_addr_stream(<b>struct</b> mlx5dv_qp_ex *mqp,
                        <b>struct</b> ibv_ah *ah,
                        uint32_t remote_dctn,
                        uint64_t remote_dc_key,
                        uint16_t stream_id);
<b>struct</b> mlx5dv_mr_interleaved {
    uint64_t        addr;
    uint32_t        bytes_count;
    uint32_t        bytes_skip;
    uint32_t        lkey;
};
static <b>inline</b> void mlx5dv_wr_mr_interleaved(<b>struct</b> mlx5dv_qp_ex *mqp,
                        <b>struct</b> mlx5dv_mkey *mkey,
                        uint32_t access_flags, <i>/* use enum ibv_access_flags */</i>
                        uint32_t repeat_count,
                        uint16_t num_interleaved,
                        <b>struct</b> mlx5dv_mr_interleaved *data);
static <b>inline</b> void mlx5dv_wr_mr_list(<b>struct</b> mlx5dv_qp_ex *mqp,
                      <b>struct</b> mlx5dv_mkey *mkey,
                      uint32_t access_flags, <i>/* use enum ibv_access_flags */</i>
                      uint16_t num_sges,
                      <b>struct</b> ibv_sge *sge);
static <b>inline</b> int mlx5dv_wr_raw_wqe(<b>struct</b> mlx5dv_qp_ex *mqp, const void *wqe);
static <b>inline</b> void mlx5dv_wr_memcpy(<b>struct</b> mlx5dv_qp_ex *mqp_ex,
                    uint32_t dest_lkey, uint64_t dest_addr,
                    uint32_t src_lkey, uint64_t src_addr,
                    size_t length)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The MLX5DV work request APIs (mlx5dv_wr_*) is an extension for IBV work request API (ibv_wr_*) with mlx5 specific features for send work request. This may be used together with or without ibv_wr_* calls.</p> <h2>USAGE</h2>
<p>To use these APIs a QP must be created using mlx5dv_create_qp() with <i>send_ops_flags</i> of struct ibv_qp_init_attr_ex set.</p>
<p>If the QP does not support all the requested work request types then QP creation will fail.</p>
<p>The mlx5dv_qp_ex is extracted from the IBV_QP by ibv_qp_to_qp_ex() and mlx5dv_qp_ex_from_ibv_qp_ex(). This should be used to apply the mlx5 specific features on the posted WR.</p>
<p>A work request creation requires to use the ibv_qp_ex as described in the man for ibv_wr_post and mlx5dv_qp with its available builders and setters.</p> <h3>QP Specific builders</h3>
<dl> 
<dt><i>RC</i> QPs</dt> 
<dd><i>mlx5dv_wr_mr_interleaved()</i></dd>
</dl>
<p>registers an interleaved memory layout by using an indirect mkey and some interleaved data. The layout of the memory pointed by the mkey after its registration will be the <i>data</i> representation for the <i>num_interleaved</i> entries. This single layout representation is repeated by <i>repeat_count</i>. The <i>data</i> as described by struct mlx5dv_mr_interleaved will hold real data defined by <i>bytes_count</i> and then a padding of <i>bytes_skip</i>. Post a successful registration, RDMA operations can use this <i>mkey</i>. The hardware will scatter the data according to the pattern. The <i>mkey</i> should be used in a zero-based mode. The <i>addr</i> field in its <i>ibv_sge</i> is an offset in the total data. To create this <i>mkey</i> mlx5dv_create_mkey() should be used. Current implementation requires the IBV_SEND_INLINE option to be on in <i>ibv_qp_ex-&gt;wr_flags</i> field. To be able to have more than 3 <i>num_interleaved</i> entries, the QP should be created with a larger WQE size that may fit it. This should be done using the <i>max_inline_data</i> attribute of <i>struct ibv_qp_cap</i> upon its creation. As one entry will be consumed for strided header, the <i>mkey</i> should be created with one more entry than the required <i>num_interleaved</i>. In case <i>ibv_qp_ex-&gt;wr_flags</i> turns on IBV_SEND_SIGNALED, the reported WC opcode will be MLX5DV_WC_UMR. Unregister the <i>mkey</i> to enable another pattern registration should be done via ibv_post_send with IBV_WR_LOCAL_INV opcode. <i>mlx5dv_wr_mr_list()</i> registers a memory layout based on list of ibv_sge. The layout of the memory pointed by the <i>mkey</i> after its registration will be based on the list of <i>sge</i> counted by <i>num_sges</i>. Post a successful registration RDMA operations can use this <i>mkey</i>, the hardware will scatter the data according to the pattern. The <i>mkey</i> should be used in a zero-based mode, the <i>addr</i> field in its <i>ibv_sge</i> is an offset in the total data. Current implementation requires the IBV_SEND_INLINE option to be on in <i>ibv_qp_ex-&gt;wr_flags</i> field. To be able to have more than 4 <i>num_sge</i> entries, the QP should be created with a larger WQE size that may fit it. This should be done using the <i>max_inline_data</i> attribute of <i>struct ibv_qp_cap</i> upon its creation. In case <i>ibv_qp_ex-&gt;wr_flags</i> turns on IBV_SEND_SIGNALED, the reported WC opcode will be MLX5DV_WC_UMR. Unregister the <i>mkey</i> to enable other pattern registration should be done via ibv_post_send with IBV_WR_LOCAL_INV opcode.</p>
<dl> 
<dt><i>RC</i> or <i>DCI</i> QPs</dt> 
<dd><i>mlx5dv_wr_memcpy()</i></dd>
</dl>
<p>Builds a DMA memcpy work request to copy data of length <i>length</i> from <i>src_addr</i> to <i>dest_addr</i>. The copy operation will be done using the DMA MMO functionality of the device to copy data on PCI bus. The MLX5DV_QP_EX_WITH_MEMCPY flag in <i>mlx5dv_qp_init_attr.send_ops_flags</i> needs to be set during QP creation. If the device or QP doesn’t support it then QP creation will fail. The maximum memcpy length that is supported by the device is reported in <i>mlx5dv_context-&gt;max_wr_memcpy_length</i>. A zero value in <i>mlx5dv_context-&gt;max_wr_memcpy_length</i> means the device doesn’t support memcpy operations. IBV_SEND_FENCE indicator should be used on a following send request which is dependent on <i>dest_addr</i> of the memcpy operation. In case <i>ibv_qp_ex-&gt;wr_flags</i> turns on IBV_SEND_SIGNALED, the reported WC opcode will be MLX5DV_WC_MEMCPY.</p> <h3>Raw WQE builders</h3>
<dl> 
<dt><i>mlx5dv_wr_raw_wqe()</i></dt> 
<dd>It is used to build a custom work request (WQE) and post it on a normal QP. The caller needs to set all details of the WQE (except the “ctrl.wqe_index” and “ctrl.signature” fields, which is the driver’s responsibility to set). The MLX5DV_QP_EX_WITH_RAW_WQE flag in mlx5_qp_attr.send_ops_flags needs to be set.</dd>
</dl>
<p>The wr_flags are ignored as it’s the caller’s responsibility to set flags in WQE. No matter what the send opcode is, the work completion opcode for a raw WQE is IBV_WC_DRIVER2.</p> <h3>QP Specific setters</h3>
<dl> 
<dt><i>DCI</i> QPs</dt> 
<dd><i>mlx5dv_wr_set_dc_addr()</i> must be called to set the DCI WR properties. The destination address of the work is specified by <i>ah</i>, the remote DCT number is specified by <i>remote_dctn</i> and the DC key is specified by <i>remote_dc_key</i>. This setter is available when the QP transport is DCI and send_ops_flags in struct ibv_qp_init_attr_ex is set. The available builders and setters for DCI QP are the same as RC QP. DCI QP created with MLX5DV_QP_INIT_ATTR_MASK_DCI_STREAMS can call <i>mlx5dv_wr_set_dc_addr_stream()</i> to define the <i>stream_id</i> of the operation to allow HW to choose one of the multiple concurrent DCI resources. Calls to <i>mlx5dv_wr_set_dc_addr()</i> are equivalent to using <i>stream_id</i>=0</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre><i>/* create DC QP type and specify the required send opcodes */</i>
attr_ex.qp_type = IBV_QPT_DRIVER;
attr_ex.comp_mask |= IBV_QP_INIT_ATTR_SEND_OPS_FLAGS;
attr_ex.send_ops_flags |= IBV_QP_EX_WITH_RDMA_WRITE;
attr_dv.comp_mask |= MLX5DV_QP_INIT_ATTR_MASK_DC;
attr_dv.dc_init_attr.dc_type = MLX5DV_DCTYPE_DCI;
ibv_qp *qp = mlx5dv_create_qp(ctx, attr_ex, attr_dv);
ibv_qp_ex *qpx = ibv_qp_to_qp_ex(qp);
mlx5dv_qp_ex *mqpx = mlx5dv_qp_ex_from_ibv_qp_ex(qpx);
ibv_wr_start(qpx);
<i>/* Use ibv_qp_ex object to set WR generic attributes */</i>
qpx-&gt;wr_id = my_wr_id_1;
qpx-&gt;wr_flags = IBV_SEND_SIGNALED;
ibv_wr_rdma_write(qpx, rkey, remote_addr_1);
ibv_wr_set_sge(qpx, lkey, local_addr_1, length_1);
<i>/* Use mlx5 DC setter using mlx5dv_qp_ex object */</i>
mlx5dv_wr_set_wr_dc_addr(mqpx, ah, remote_dctn, remote_dc_key);
ret = ibv_wr_complete(qpx);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_post_send/">ibv_post_send</a></b>(3), <b><a href="/docs/linux/man/3-ibv_create_qp_ex/">ibv_create_qp_ex</a>(3)</b>, <b><a href="/docs/linux/man/3-ibv_wr_post/">ibv_wr_post</a>(3)</b>, <b><a href="/docs/linux/man/3-mlx5dv_create_mkey/">mlx5dv_create_mkey</a>(3)</b>.</p> <h2>AUTHOR</h2>
<p>Guy Levi <a href="mailto:guyle@mellanox.com">guyle@mellanox.com</a></p>
<p>Mark Zhang <a href="mailto:markzhang@nvidia.com">markzhang@nvidia.com</a></p>
