---
title: "mlx5dv_reg_dmabuf_mr(3)"
name: "mlx5dv_reg_dmabuf_mr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_reg_dmabuf_mr/"
description: "mlx5dv_reg_dmabuf_mr – Register a dma-buf based memory region (MR)"
---

<p>mlx5dv_reg_dmabuf_mr – Register a dma-buf based memory region (MR)</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> ibv_mr *mlx5dv_reg_dmabuf_mr(<b>struct</b> ibv_pd *pd, uint64_t offset,
                                    size_t length, uint64_t iova, int fd,
                                    int access, int mlx5_access)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Register a dma-buf based memory region (MR), it follows the functionality of <i>ibv_reg_dmabuf_mr()</i> with the ability to supply specific mlx5 access flags.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>pd</i></dt> 
<dd>The associated protection domain.</dd> 
<dt><i>offset</i></dt> 
<dd>The offset of the dma-buf where the MR starts.</dd> 
<dt><i>length</i></dt> 

<dd> <pre>  The length of the MR.
    </pre> </dd></dl>
<dl> 
<dt><i>iova</i></dt> 
<dd>Specifies the virtual base address of the MR when accessed through a lkey or rkey. It must have the same page offset as <i>offset</i> and be aligned with the system page size.</dd> 
<dt><i>fd</i></dt> 
<dd>The file descriptor that the dma-buf is identified by.</dd> 
<dt><i>access</i></dt> 
<dd>The desired memory protection attributes; it is either 0 or the bitwise OR of one or more of <i>enum ibv_access_flags</i>.</dd> 
<dt><i>mlx5_access</i></dt> 
<dd>A specific device access flags, it is either 0 or the below.</dd>
</dl>
<p><i>MLX5DV_REG_DMABUF_ACCESS_DATA_DIRECT</i> if set, this MR will be accessed through the Data Direct engine bonded with that RDMA device.</p> <h2>RETURN VALUE</h2>
<p>Upon success returns a pointer to the registered MR, or NULL if the request fails, in that case the value of errno indicates the failure reason.</p> <h2>SEE ALSO</h2>
<p><i>ibv_reg_dmabuf_mr(3)</i>, <i>mlx5dv_get_data_direct_sysfs_path(3)</i></p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@nvidia.com">yishaih@nvidia.com</a></p>
