---
title: "mlx5dv_wr_set_mkey_layout_interleaved(3)"
name: "mlx5dv_wr_set_mkey_layout_interleaved"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_wr_set_mkey_layout_interleaved/"
description: "mlx5dv_wr_mkey_configure – Create a work request to configure an MKEY"
---

<p>mlx5dv_wr_mkey_configure – Create a work request to configure an MKEY</p>
<p>mlx5dv_wr_set_mkey_access_flags - Set the memory protection attributes for an MKEY</p>
<p>mlx5dv_wr_set_mkey_layout_list - Set a memory layout for an MKEY based on SGE list</p>
<p>mlx5dv_wr_set_mkey_layout_interleaved - Set an interleaved memory layout for an MKEY</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
static <b>inline</b> void mlx5dv_wr_mkey_configure(<b>struct</b> mlx5dv_qp_ex *mqp,
                                            <b>struct</b> mlx5dv_mkey *mkey,
                                            uint8_t num_setters,
                                            <b>struct</b> mlx5dv_mkey_conf_attr *attr);
static <b>inline</b> void mlx5dv_wr_set_mkey_access_flags(<b>struct</b> mlx5dv_qp_ex *mqp,
                                                   uint32_t access_flags);
static <b>inline</b> void mlx5dv_wr_set_mkey_layout_list(<b>struct</b> mlx5dv_qp_ex *mqp,
                                                  uint16_t num_sges,
                                                  const <b>struct</b> ibv_sge *sge);
static <b>inline</b> void mlx5dv_wr_set_mkey_layout_interleaved(<b>struct</b> mlx5dv_qp_ex *mqp,
                                                         uint32_t repeat_count,
                                                         uint16_t num_interleaved,
                                                         const <b>struct</b> mlx5dv_mr_interleaved *data);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The MLX5DV MKEY configure API and the related setters (mlx5dv_wr_set_mkey*) are an extension of IBV work request API (ibv_wr*) with specific features for MLX5DV MKEY.</p>
<p>MKEYs allow creation of virtually-contiguous address spaces out of non-contiguous chunks of memory regions already registered with the hardware. Additionally it provides access to some advanced hardware offload features, e.g. signature offload.</p>
<p>These APIs are intended to be used to access additional functionality beyond what is provided by <b>mlx5dv_wr_mr_list</b>() and <b>mlx5dv_wr_mr_interleaved</b>(). The MKEY features can be optionally enabled using the mkey configure setters. It allows using different features in the same MKEY.</p> <h2>USAGE</h2>
<p>To use these APIs a QP must be created using <b><a href="/docs/linux/man/3-mlx5dv_create_qp/">mlx5dv_create_qp</a></b>(3) which allows setting the <b>MLX5DV_QP_EX_WITH_MKEY_CONFIGURE</b> in <b>send_ops_flags</b>.</p>
<p>The MKEY configuration work request is created by calling <b>mlx5dv_wr_mkey_configure</b>(), a WR builder function, followed by required setter functions. <i>num_setters</i> is a number of required setters for the WR. All setters are optional. <i>num_setters</i> can be zero to apply <i>attr</i> only. Each setter can be called only once per the WR builder.</p>
<p>The WR configures <i>mkey</i> and applies <i>attr</i> of the builder function and setter functions’ arguments for it. If <i>mkey</i> is already configured, the WR overrides some <i>mkey</i> properties depends on builder and setter functions’ arguments (see details in setters’ description). To clear configuration of <i>mkey</i>, use <b>ibv_post_send</b>() with <b>IBV_WR_LOCAL_INV</b> opcode or <b>ibv_wr_local_inv</b>().</p>
<p>Current implementation requires the <b>IBV_SEND_INLINE</b> option to be set in <b>wr_flags</b> field of <b>ibv_qp_ex</b> structure prior to builder function call. Non-inline payload is currently not supported by this API. Please note that inlining here is done for MKEY configuration data, not for user data referenced by data layouts.</p>
<p>Once MKEY is configured, it may be used in subsequent work requests (SEND, RDMA_READ, RDMA_WRITE, etc). If these work requests are posted on the same QP, there is no need to wait for completion of MKEY configuration work request. They can be posted immediately after the last setter (or builder if no setters). Usually there is no need to even request a completion for MKEY configuration work request.</p>
<p>If completion is requested for MKEY configuration work request it will be delivered with the <b>IBV_WC_DRIVER1</b> opcode.</p> <h3>Builder function</h3>
<dl> 
<dt><b>mlx5dv_wr_mkey_configure()</b></dt> 
<dd>Post a work request to configure an existing MKEY. With this call alone, it is possible to configure the MKEY and keep or reset signature attributes. This call may be followed by zero or more optional setters.</dd>
</dl> <dl> 
<dt><i>mqp</i></dt> 
<dd>The QP to post the work request on.</dd> 
<dt><i>mkey</i></dt> 
<dd>The MKEY to configure.</dd> 
<dt><i>num_setters</i></dt> 
<dd>The number of setters that must be called after this function.</dd> 
<dt><i>attr</i></dt> 
<dd>The MKEY configuration attributes</dd>
</dl> <h3>MKEY configuration attributes</h3>
<p>MKEY configuration attributes are provided in <b>mlx5dv_mkey_conf_attr</b> structure.</p>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_mkey_conf_attr {
        uint32_t conf_flags;
        uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>conf_flags</i></dt> 
<dd>Bitwise OR of the following flags:</dd>
</dl> <dl> 
<dt><b>MLX5DV_MKEY_CONF_FLAG_RESET_SIG_ATTR</b></dt> 
<dd>Reset the signature attributes of the MKEY. If not set, previously configured signature attributes will be kept.</dd>
</dl> <dl> 
<dt><i>comp_mask</i></dt> 
<dd>Reserved for future extension, must be 0 now.</dd>
</dl> <h3>Generic setters</h3>
<dl> 
<dt><b>mlx5dv_wr_set_mkey_access_flags()</b></dt> 
<dd>Set the memory protection attributes for the MKEY. If the MKEY is configured, the setter overrides the previous value. For example, two MKEY configuration WRs are posted. The first one sets <b>IBV_ACCESS_REMOTE_READ</b>. The second one sets <b>IBV_ACCESS_REMOTE_WRITE</b>. In this case, the second WR overrides the memory protection attributes, and only <b>IBV_ACCESS_REMOTE_WRITE</b> is allowed for the MKEY when the WR is completed.</dd>
</dl> <dl> 
<dt><i>mqp</i></dt> 
<dd>The QP where an MKEY configuration work request was created by <b>mlx5dv_wr_mkey_configure()</b>.</dd> 
<dt><i>access_flags</i></dt> 
<dd>The desired memory protection attributes; it is either 0 or the bitwise OR of one or more of flags in <b>enum ibv_access_flags</b>.</dd>
</dl> <h3>Data layout setters</h3>
<p>Data layout setters define how data referenced by the MKEY will be scattered/gathered in the memory. In order to use MKEY with RDMA operations, it must be configured with a layout.</p>
<p>Not more than one data layout setter may follow builder function. Layout can be updated in the next calls to builder function.</p>
<p>When MKEY is used in RDMA operations, it should be used in a zero-based mode, i.e. the <b>addr</b> field in <b>ibv_sge</b> structure is an offset in the total data.</p>
<dl> 
<dt><b>mlx5dv_wr_set_mkey_layout_list()</b></dt> 
<dd>Set a memory layout for an MKEY based on SGE list. If the MKEY is configured and the data layout was defined by some data layout setter (not necessary this one), the setter overrides the previous value.</dd>
</dl> <p>Default WQE size can fit only 4 SGE entries. To allow more, the QP should be created with a larger WQE size that may fit it. This should be done using the <b>max_inline_data</b> attribute of <b>struct ibv_qp_cap</b> upon QP creation.</p>
<dl> 
<dt><i>mqp</i></dt> 
<dd>The QP where an MKEY configuration work request was created by <b>mlx5dv_wr_mkey_configure()</b>.</dd> 
<dt><i>num_sges</i></dt> 
<dd>Number of SGEs in the list.</dd> 
<dt><i>sge</i></dt> 
<dd>Pointer to the list of <b>ibv_sge</b> structures.</dd>
</dl> <dl> 
<dt><b>mlx5dv_wr_set_mkey_layout_interleaved()</b></dt> 
<dd>Set an interleaved memory layout for an MKEY. If the MKEY is configured and the data layout was defined by some data layout setter (not necessary this one), the setter overrides the previous value.</dd>
</dl> <p>Default WQE size can fit only 3 interleaved entries. To allow more, the QP should be created with a larger WQE size that may fit it. This should be done using the <b>max_inline_data</b> attribute of <b>struct ibv_qp_cap</b> upon QP creation.</p>
<p>As one entry will be consumed for strided header, the MKEY should be created with one more entry than the required <i>num_interleaved</i>.</p>
<dl> 
<dt><i>mqp</i></dt> 
<dd>The QP where an MKEY configuration work request was created by <b>mlx5dv_wr_mkey_configure()</b>.</dd> 
<dt><i>repeat_count</i></dt> 
<dd>The <i>data</i> layout representation is repeated <i>repeat_count</i> times.</dd> 
<dt><i>num_interleaved</i></dt> 
<dd>Number of entries in the <i>data</i> representation.</dd> 
<dt><i>data</i></dt> 
<dd>Pointer to the list of interleaved data layout descriptions.</dd>
</dl>
<p>Interleaved data layout is described by <b>mlx5dv_mr_interleaved</b> structure.</p>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_mr_interleaved {
    uint64_t addr;
    uint32_t bytes_count;
    uint32_t bytes_skip;
    uint32_t lkey;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>addr</i></dt> 
<dd>Start address of the local memory buffer.</dd> 
<dt><i>bytes_count</i></dt> 
<dd>Number of data bytes to put into the buffer.</dd> 
<dt><i>bytes_skip</i></dt> 
<dd>Number of bytes to skip in the buffer before the next data block.</dd> 
<dt><i>lkey</i></dt> 
<dd>Key of the local Memory Region</dd>
</dl> <h3>Signature setters</h3>
<p>The signature attributes of the MKEY allow adding/modifying/stripping/validating integrity fields when transmitting data from memory to network and when receiving data from network to memory.</p>
<p>Use the signature setters to set/update the signature attributes of the MKEY. To reset the signature attributes without invalidating the MKEY, use the <b>MLX5DV_MKEY_CONF_FLAG_RESET_SIG_ATTR</b> flag.</p>
<dl> 
<dt><b>mlx5dv_wr_set_mkey_sig_block</b>()</dt> 
<dd>Set MKEY block signature attributes. If the MKEY is already configured with the signature attributes, the setter overrides the previous value. See dedicated man page for <b>mlx5dv_wr_set_mkey_sig_block</b>(3).</dd>
</dl> <h3>Crypto setter</h3>
<p>The crypto attributes of the MKey allow encryption and decryption of transmitted data from memory to network and when receiving data from network to memory.</p>
<p>Use the crypto setter to set/update the crypto attributes of the MKey. When the MKey is created with <b>MLX5DV_MKEY_INIT_ATTR_FLAGS_CRYPTO</b> it must be configured with crypto attributes before the MKey can be used.</p>
<dl> 
<dt><b>mlx5dv_wr_set_mkey_crypto()</b></dt> 
<dd>Set MKey crypto attributes. If the MKey is already configured with crypto attributes, the setter overrides the previous value. see dedicated man page for <b>mlx5dv_wr_set_mkey_crypto</b>(3).</dd>
</dl> <h2>EXAMPLES</h2> <h3>Create QP and MKEY</h3>
<p>Code below creates a QP with MKEY configure operation support and an indirect mkey.</p>
<dl> 
 
<dd> <pre><i>/* Create QP with MKEY configure support */</i>
<b>struct</b> ibv_qp_init_attr_ex attr_ex = {};
attr_ex.comp_mask |= IBV_QP_INIT_ATTR_SEND_OPS_FLAGS;
attr_ex.send_ops_flags |= IBV_QP_EX_WITH_RDMA_WRITE;
<b>struct</b> mlx5dv_qp_init_attr attr_dv = {};
attr_dv.comp_mask |= MLX5DV_QP_INIT_ATTR_MASK_SEND_OPS_FLAGS;
attr_dv.send_ops_flags = MLX5DV_QP_EX_WITH_MKEY_CONFIGURE;
ibv_qp *qp = mlx5dv_create_qp(ctx, attr_ex, attr_dv);
ibv_qp_ex *qpx = ibv_qp_to_qp_ex(qp);
mlx5dv_qp_ex *mqpx = mlx5dv_qp_ex_from_ibv_qp_ex(qpx);
mkey_attr.create_flags = MLX5DV_MKEY_INIT_ATTR_FLAGS_INDIRECT;
<b>struct</b> mlx5dv_mkey *mkey = mlx5dv_create_mkey(&amp;mkey_attr);
    </pre> </dd>
</dl> <h3>List data layout configuration</h3>
<p>Code below configures an MKEY which allows remote access for read and write and is based on SGE list layout with two entries. When this MKEY is used in RDMA write operation, data will be scattered between two memory regions. The first 64 bytes will go to memory referenced by <b>mr1</b>. The next 4096 bytes will go to memory referenced by <b>mr2</b>.</p>
<dl> 
 
<dd> <pre>ibv_wr_start(qpx);
qpx-&gt;wr_id = my_wr_id_1;
qpx-&gt;wr_flags = IBV_SEND_INLINE;
<b>struct</b> mlx5dv_mkey_conf_attr mkey_attr = {};
mlx5dv_wr_mkey_configure(mqpx, mkey, 2, &amp;mkey_attr);
mlx5dv_wr_set_mkey_access_flags(mqpx, IBV_ACCESS_REMOTE_READ | IBV_ACCESS_REMOTE_WRITE);
<b>struct</b> ibv_sge sgl[2];
sgl[0].addr = mr1-&gt;addr;
sgl[0].length = 64;
sgl[0].lkey = mr1-&gt;lkey;
sgl[1].addr = mr2-&gt;addr;
sgl[1].length = 4096;
sgl[1].lkey = mr2-&gt;lkey;
mlx5dv_wr_set_mkey_layout_list(mqpx, 2, sgl);
ret = ibv_wr_complete(qpx);
    </pre> </dd>
</dl> <h3>Interleaved data layout configuration</h3>
<p>Code below configures an MKEY which allows remote access for read and write and is based on interleaved data layout with two entries and repeat count of two. When this MKEY is used in RDMA write operation, data will be scattered between two memory regions. The first 512 bytes will go to memory referenced by <b>mr1</b> at offset 0. The next 8 bytes will go to memory referenced by <b>mr2</b> at offset 0. The next 512 bytes will go to memory referenced by <b>mr1</b> at offset 516. The next 8 bytes will go to memory referenced by <b>mr2</b> at offset 8.</p>
<dl> 
 
<dd> <pre>ibv_wr_start(qpx);
qpx-&gt;wr_id = my_wr_id_1;
qpx-&gt;wr_flags = IBV_SEND_INLINE;
<b>struct</b> mlx5dv_mkey_conf_attr mkey_attr = {};
mlx5dv_wr_mkey_configure(mqpx, mkey, 2, &amp;mkey_attr);
mlx5dv_wr_set_mkey_access_flags(mqpx, IBV_ACCESS_REMOTE_READ | IBV_ACCESS_REMOTE_WRITE);
<b>struct</b> mlx5dv_mr_interleaved data[2];
data[0].addr = mr1-&gt;addr;
data[0].bytes_count = 512;
data[0].bytes_skip = 4;
data[0].lkey = mr1-&gt;lkey;
data[1].addr = mr2-&gt;addr;
data[1].bytes_count = 8;
data[1].bytes_skip = 0;
data[1].lkey = mr2-&gt;lkey;
mlx5dv_wr_set_mkey_layout_interleaved(mqpx, 2, 2, &amp;data);
ret = ibv_wr_complete(qpx);
    </pre> </dd>
</dl> <h2>NOTES</h2>
<p>A DEVX context should be opened by using <b><a href="/docs/linux/man/3-mlx5dv_open_device/">mlx5dv_open_device</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mlx5dv_create_mkey/">mlx5dv_create_mkey</a></b>(3), <b><a href="/docs/linux/man/3-mlx5dv_create_qp/">mlx5dv_create_qp</a></b>(3), <b>mlx5dv_wr_set_mkey_sig_block</b>(3), <b>mlx5dv_wr_set_mkey_crypto</b>(3)</p> <h2>AUTHORS</h2>
<p>Oren Duer <a href="mailto:oren@nvidia.com">oren@nvidia.com</a></p>
<p>Sergey Gorenko <a href="mailto:sergeygo@nvidia.com">sergeygo@nvidia.com</a></p>
<p>Evgenii Kochetov <a href="mailto:evgeniik@nvidia.com">evgeniik@nvidia.com</a></p>
