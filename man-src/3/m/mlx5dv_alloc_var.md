---

title: "mlx5dv_alloc_var(3)"
name: "mlx5dv_alloc_var"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_alloc_var/"
description: "mlx5dv_alloc_var – Allocates a VAR"
---

<p>mlx5dv_alloc_var – Allocates a VAR</p>
<p>mlx5dv_free_var - Frees a VAR</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_var *
mlx5dv_alloc_var(<b>struct</b> ibv_context *context, uint32_t flags);
void mlx5dv_free_var(<b>struct</b> mlx5dv_var *dv_var);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create / free a VAR which can be used for some device commands over the DEVX interface.</p>
<p>The DEVX API enables direct access from the user space area to the mlx5 device driver, the VAR information is needed for few commands related to Virtio.</p>
<p>The VAR type used depends on the <i>flags</i> argument.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>RDMA device context to work on.</dd> 
<dt><i>flags</i></dt> 
<dd>Allocation flags for the VAR. 0: Allocate a standard VirtIO VAR. MLX5DV_VAR_ALLOC_FLAG_TLP: Allocate a TLP VAR for TLP emulation.</dd>
</dl> <h3>dv_var</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_var {
    uint32_t page_id;
    uint32_t length;
    off_t mmap_off;
    uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>page_id</i></dt> 
<dd>The device page id to be used.</dd> 
<dt><i>length</i></dt> 
<dd>The mmap length parameter to be used for mapping a VA to the allocated VAR entry.</dd> 
<dt><i>mmap_off</i></dt> 
<dd>The mmap offset parameter to be used for mapping a VA to the allocated VAR entry.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon success <i>mlx5dv_alloc_var</i> returns a pointer to the created VAR ,on error NULL will be returned and errno will be set.</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_import_var</b>(3), <b>mlx5dv_export_var</b>(3), <b><a href="/docs/linux/man/3-mlx5dv_open_device/">mlx5dv_open_device</a></b>(3), <b><a href="/docs/linux/man/3-mlx5dv_devx_obj_create/">mlx5dv_devx_obj_create</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
<p>Maher Sanalla <a href="mailto:msanalla@nvidia.com">msanalla@nvidia.com</a></p>
