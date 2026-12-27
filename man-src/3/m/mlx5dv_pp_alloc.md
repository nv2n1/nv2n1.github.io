---
title: "mlx5dv_pp_alloc(3)"
name: "mlx5dv_pp_alloc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_pp_alloc/"
description: "mlx5dv_pp_alloc – Allocates a packet pacing entry"
---

<p>mlx5dv_pp_alloc – Allocates a packet pacing entry</p>
<p>mlx5dv_pp_free - Frees a packet pacing entry</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_pp *
mlx5dv_pp_alloc(<b>struct</b> ibv_context *context,
        size_t pp_context_sz,
        const void *pp_context,
        uint32_t flags);
void mlx5dv_pp_free(<b>struct</b> mlx5dv_pp *dv_pp);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create / free a packet pacing entry which can be used for some device commands over the DEVX interface.</p>
<p>The DEVX API enables direct access from the user space area to the mlx5 device driver, the packet pacing information is needed for few commands where a packet pacing index is needed.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>RDMA device context to work on, need to be opened with DEVX support by using mlx5dv_open_device().</dd> 
<dt><i>pp_context_sz</i></dt> 
<dd>Length of <i>pp_context</i> input buffer.</dd> 
<dt><i>pp_context</i></dt> 
<dd>Packet pacing context according to the device specification.</dd> 
<dt><i>flags</i></dt> 
<dd>MLX5DV_PP_ALLOC_FLAGS_DEDICATED_INDEX: allocate a dedicated index.</dd>
</dl> <h3>dv_pp</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_pp {
    uint16_t index;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>index</i></dt> 
<dd>The device index to be used.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon success <i>mlx5dv_pp_alloc</i> returns a pointer to the created packet pacing object, on error NULL will be returned and errno will be set.</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_open_device</b>, <b>mlx5dv_devx_obj_create</b></p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
