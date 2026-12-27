---
title: "mlx5dv_devx_destroy_eq(3)"
name: "mlx5dv_devx_destroy_eq"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_destroy_eq/"
description: "mlx5dv_devx_create_eq – Create an EQ object"
---

<p>mlx5dv_devx_create_eq – Create an EQ object</p>
<p>mlx5dv_devx_destroy_eq - Destroy an EQ object</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_devx_eq *
mlx5dv_devx_create_eq(<b>struct</b> ibv_context *ibctx, const void *in, size_t inlen,
              void *out, size_t outlen);
int mlx5dv_devx_destroy_eq(<b>struct</b> mlx5dv_devx_eq *eq);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create / Destroy an EQ object. Upon creation, the caller prepares the in/out mail boxes based on the device specification format; For the input mailbox, caller needs to prepare all fields except “eqc.log_page_size” and the pas list, which will be set by the driver. The “eqc.intr” field should be used from the output of mlx5dv_devx_alloc_msi_vector().</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ibctx</i></dt> 
<dd>RDMA device context to create the action on.</dd> 
<dt><i>in</i></dt> 
<dd>A buffer which contains the command’s input data provided in a device specification format.</dd> 
<dt><i>inlen</i></dt> 
<dd>The size of <i>in</i> buffer in bytes.</dd> 
<dt><i>out</i></dt> 
<dd>A buffer which contains the command’s output data according to the device specification format.</dd> 
<dt><i>outlen</i></dt> 
<dd>The size of <i>out</i> buffer in bytes.</dd> 
<dt><i>eq</i></dt> 
<dd>The EQ object to work on.</dd>
<dd> <pre><b>struct</b> mlx5dv_devx_eq {
    void *vaddr;
};
    </pre> </dd></dl>
<dl> 
<dt><i>vaddr</i></dt> 
<dd>EQ VA that was allocated in the driver for.</dd>
</dl> <h2>NOTES</h2>
<p>mlx5dv_devx_query_eqn() will not support vectors which are used by mlx5dv_devx_create_eq().</p> <h2>RETURN VALUE</h2>
<p>Upon success <i>mlx5dv_devx_create_eq</i> will return a new <i>struct mlx5dv_devx_eq</i>; On error NULL will be returned and errno will be set.</p>
<p>Upon success <i>mlx5dv_devx_destroy_eq</i> will return 0, on error errno will be returned.</p>
<p>If the error value is EREMOTEIO, outbox.status and outbox.syndrome will contain the command failure details.</p> <h2>SEE ALSO</h2>
<p><i>mlx5dv_devx_alloc_msi_vector(3)</i>, <i><a href="/docs/linux/man/3-mlx5dv_devx_query_eqn/">mlx5dv_devx_query_eqn</a>(3)</i></p> <h2>AUTHOR</h2>
<p>Mark Zhang <a href="mailto:markzhang@nvidia.com">markzhang@nvidia.com</a></p>
