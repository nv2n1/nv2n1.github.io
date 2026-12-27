---
title: "mlx5dv_devx_alloc_msi_vector(3)"
name: "mlx5dv_devx_alloc_msi_vector"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_alloc_msi_vector/"
description: "mlx5dv_devx_alloc_msi_vector – Allocate an msi vector to be used for creating an EQ."
---

<p>mlx5dv_devx_alloc_msi_vector – Allocate an msi vector to be used for creating an EQ.</p>
<p>mlx5dv_devx_free_msi_vector - Release an msi vector.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_devx_msi_vector *
mlx5dv_devx_alloc_msi_vector(<b>struct</b> ibv_context *ibctx);
int mlx5dv_devx_free_msi_vector(<b>struct</b> mlx5dv_devx_msi_vector *msi);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Allocate or free an msi vector to be used for creating an EQ.</p>
<p>The allocate API exposes a mlx5dv_devx_msi_vector object, which includes an msi vector and a fd. The vector can be used as the “eqc.intr” field when creating an EQ, while the fd (created as non-blocking) can be polled to see once there is some data on that EQ.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ibctx</i></dt> 
<dd>RDMA device context to create the action on.</dd> 
<dt><i>msi</i></dt> 
<dd>The msi vector object to work on.</dd>
</dl> <h3>msi_vector</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_devx_msi_vector {
    int vector;
    int fd;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>vector</i></dt> 
<dd>The vector to be used when creating the EQ over the device specification.</dd> 
<dt><i>fd</i></dt> 
<dd>The FD that will be used for polling.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon success <i>mlx5dv_devx_alloc_msi_vector</i> will return a new <i>struct mlx5dv_devx_msi_vector</i>; On error NULL will be returned and errno will be set.</p>
<p>Upon success <i>mlx5dv_devx_free_msi_vector</i> will return 0, on error errno will be returned.</p> <h2>AUTHOR</h2>
<p>Mark Zhang <a href="mailto:markzhang@nvidia.com">markzhang@nvidia.com</a></p>
