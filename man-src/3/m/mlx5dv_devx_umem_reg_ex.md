---
title: "mlx5dv_devx_umem_reg_ex(3)"
name: "mlx5dv_devx_umem_reg_ex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_umem_reg_ex/"
description: "mlx5dv_devx_umem_reg – Register a user memory to be used by the devx interface"
---

<p>mlx5dv_devx_umem_reg – Register a user memory to be used by the devx interface</p>
<p>mlx5dv_devx_umem_reg_ex - Register a user memory to be used by the devx interface</p>
<p>mlx5dv_devx_umem_dereg - Deregister a devx umem object</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_devx_umem {
    uint32_t umem_id;
};
<b>struct</b> mlx5dv_devx_umem *
mlx5dv_devx_umem_reg(<b>struct</b> ibv_context *context, void *addr, size_t size,
             uint32_t access)
<b>struct</b> mlx5dv_devx_umem_in {
    void *addr;
    size_t size;
    uint32_t access;
    uint64_t pgsz_bitmap;
    uint64_t comp_mask;
    int dmabuf_fd;
};
<b>struct</b> mlx5dv_devx_umem *
mlx5dv_devx_umem_reg_ex(<b>struct</b> ibv_context *ctx, <b>struct</b> mlx5dv_devx_umem_in *umem_in);
int mlx5dv_devx_umem_dereg(<b>struct</b> mlx5dv_devx_umem *dv_devx_umem)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Register or deregister a user memory to be used by the devx interface.</p>
<p>The register verb exposes a UMEM DEVX object for user memory registration for DMA. The API to register the user memory gets as input the user address, length and access flags, and provides to the user as output an object which holds the UMEM ID returned by the firmware to this registered memory.</p>
<p>The user can ask for specific page sizes for the given address and length, in that case <i>mlx5dv_devx_umem_reg_ex()</i> should be used. In case the kernel couldn’t find a matching page size from the given <i>umem_in-&gt;pgsz_bitmap</i> bitmap the API will fail.</p>
<p>The user will use that UMEM ID in device direct commands that use this memory instead of the physical addresses list, for example upon <i>mlx5dv_devx_obj_create</i> to create a QP.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 

<dd> <pre>  RDMA device context to create the action on.
    </pre> </dd></dl>
<dl> 
<dt><i>addr</i></dt> 
<dd>The memory start address to register.</dd> 
<dt><i>size</i></dt> 

<dd> <pre>  The size of *addr* buffer.
    </pre> </dd></dl>
<dl> 
<dt><i>access</i></dt> 
<dd>The desired memory protection attributes; it is either 0 or the bitwise OR of one or more of <i>enum ibv_access_flags</i>.</dd> 
<dt><i>umem_in</i></dt> 
<dd>A structure holds the argument bundle.</dd> 
<dt><i>pgsz_bitmap</i></dt> 
<dd>Represents the required page sizes. umem creation will fail if it cannot be created with these page sizes.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Flags indicating the additional fields.</dd> 
<dt><i>dmabuf_fd</i></dt> 
<dd>If MLX5DV_UMEM_MASK_DMABUF is set in <i>comp_mask</i> then this value must be a FD of a dmabuf. In this mode the dmabuf is used as the backing memory to create the umem out of. The dmabuf must be pinnable. <i>addr</i> is interpreted as the starting offset of the dmabuf.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon success <i>mlx5dv_devx_umem_reg</i> / <i>mlx5dv_devx_umem_reg_ex</i> will return a new <i>struct</i> <i>mlx5dv_devx_umem</i> object, on error NULL will be returned and errno will be set.</p>
<p><i>mlx5dv_devx_umem_dereg</i> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-mlx5dv_open_device/">mlx5dv_open_device</a>(3)</i>, <i><a href="/docs/linux/man/3-ibv_reg_mr/">ibv_reg_mr</a>(3)</i>, <i><a href="/docs/linux/man/3-mlx5dv_devx_obj_create/">mlx5dv_devx_obj_create</a>(3)</i></p>
<p>#AUTHOR</p>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
