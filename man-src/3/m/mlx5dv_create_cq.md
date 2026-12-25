---

title: "mlx5dv_create_cq(3)"
name: "mlx5dv_create_cq"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_create_cq/"
description: "mlx5dv_create_cq – creates a completion queue (CQ)"
---

<p>mlx5dv_create_cq – creates a completion queue (CQ)</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> ibv_cq_ex *mlx5dv_create_cq(<b>struct</b> ibv_context *context,
                   <b>struct</b> ibv_cq_init_attr_ex *cq_attr,
                   <b>struct</b> mlx5dv_cq_init_attr *mlx5_cq_attr);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>mlx5dv_create_cq()</b> creates a completion queue (CQ) with specific driver properties.</p> <h2>ARGUMENTS</h2>
<p>Please see <b><a href="/docs/linux/man/3-ibv_create_cq_ex/">ibv_create_cq_ex</a>(3)</b> man page for <b>context</b> and <b>cq_attr</b></p> <h3>mlx5_cq_attr</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_cq_init_attr {
    uint64_t comp_mask;
    uint8_t  cqe_comp_res_format;
    uint32_t flags;
    uint16_t cqe_size;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>comp_mask</i></dt> 
<dd>Bitmask specifying what fields in the structure are valid:</dd>
</dl>
<p>MLX5DV_CQ_INIT_ATTR_MASK_COMPRESSED_CQE enables creating a CQ in a mode that few CQEs may be compressed into a single CQE, valid values in <i>cqe_comp_res_format</i> MLX5DV_CQ_INIT_ATTR_MASK_FLAGS valid values in <i>flags</i> MLX5DV_CQ_INIT_ATTR_MASK_CQE_SIZE valid values in <i>cqe_size</i></p>
<dl> 
<dt><i>cqe_comp_res_format</i></dt> 
<dd>A bitwise OR of the various CQE response formats of the responder side:</dd>
</dl>
<p>MLX5DV_CQE_RES_FORMAT_HASH CQE compression with hash MLX5DV_CQE_RES_FORMAT_CSUM CQE compression with RX checksum MLX5DV_CQE_RES_FORMAT_CSUM_STRIDX CQE compression with stride index</p>
<dl> 
<dt><i>flags</i></dt> 
<dd>A bitwise OR of the various values described below:</dd>
</dl>
<p>MLX5DV_CQ_INIT_ATTR_FLAGS_CQE_PAD create a padded 128B CQE</p>
<dl> 
<dt><i>cqe_size</i></dt> 
<dd>configure the CQE size to be 64 or 128 bytes other values will fail mlx5dv_create_cq.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>mlx5dv_create_cq()</b> returns a pointer to the created CQ, or NULL if the request fails and errno will be set.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_create_cq_ex/">ibv_create_cq_ex</a></b>(3),</p> <h2>AUTHOR</h2>
<p>Yonatan Cohen <a href="mailto:yonatanc@mellanox.com">yonatanc@mellanox.com</a></p>
