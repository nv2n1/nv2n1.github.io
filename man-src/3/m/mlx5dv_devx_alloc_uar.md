---

title: "mlx5dv_devx_alloc_uar(3)"
name: "mlx5dv_devx_alloc_uar"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_alloc_uar/"
description: "mlx5dv_devx_alloc_uar – Allocates a DEVX UAR"
---

<p>mlx5dv_devx_alloc_uar – Allocates a DEVX UAR</p>
<p>mlx5dv_devx_free_uar - Frees a DEVX UAR</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_devx_uar *mlx5dv_devx_alloc_uar(<b>struct</b> ibv_context *context,
                                              uint32_t flags);
void mlx5dv_devx_free_uar(<b>struct</b> mlx5dv_devx_uar *devx_uar);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create / free a DEVX UAR which is needed for other device commands over the DEVX interface.</p>
<p>The DEVX API enables direct access from the user space area to the mlx5 device driver, the UAR information is needed for few commands as of QP creation.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>RDMA device context to work on.</dd> 
<dt><i>flags</i></dt> 
<dd>Allocation flags for the UAR. MLX5DV_UAR_ALLOC_TYPE_BF: Allocate UAR with Blueflame properties. MLX5DV_UAR_ALLOC_TYPE_NC: Allocate UAR with non-cache properties. MLX5DV_UAR_ALLOC_TYPE_NC_DEDICATED: Allocate a dedicated UAR with non-cache properties.</dd>
</dl> <h3>devx_uar</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_devx_uar {
    void *reg_addr;
    void *base_addr;
    uint32_t page_id;
    off_t mmap_off;
    uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>reg_addr</i></dt> 
<dd>The write address of DB/BF.</dd> 
<dt><i>base_addr</i></dt> 
<dd>The base address of the UAR.</dd> 
<dt><i>page_id</i></dt> 
<dd>The device page id to be used.</dd> 
<dt><i>mmap_off</i></dt> 
<dd>The mmap offset parameter to be used for re-mapping, to be used by a secondary process.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon success <i>mlx5dv_devx_alloc_uar</i> will return a new <i>struct mlx5dv_devx_uar</i>, on error NULL will be returned and errno will be set.</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_open_device</b>, <b>mlx5dv_devx_obj_create</b></p>
<p>#AUTHOR</p>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
