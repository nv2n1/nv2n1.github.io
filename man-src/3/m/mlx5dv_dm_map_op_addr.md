---
title: "mlx5dv_dm_map_op_addr(3)"
name: "mlx5dv_dm_map_op_addr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_dm_map_op_addr/"
description: "mlx5dv_dm_map_op_addr – Get operation address of a device memory (DM)"
---

<p>mlx5dv_dm_map_op_addr – Get operation address of a device memory (DM)</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
void *mlx5dv_dm_map_op_addr(<b>struct</b> ibv_dm *dm, uint8_t op);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>mlx5dv_dm_map_op_addr()</b> returns a mmaped address to the device memory for the requested <b>op</b>.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>dm</i></dt> 

<dd> <pre>  The associated ibv_dm for this operation.
    </pre> </dd></dl>
<dl> 
<dt><i>op</i></dt> 

<dd> <pre>  Indicates the DM operation type, based on device specification.
    </pre> </dd></dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the mmaped address, on error NULL will be returned and errno will be set.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_alloc_dm/">ibv_alloc_dm</a></b>(3), <b><a href="/docs/linux/man/3-mlx5dv_alloc_dm/">mlx5dv_alloc_dm</a></b>(3),</p> <h2>AUTHOR</h2>
<p>Maor Gottlieb <a href="mailto:maorg@nvidia.com">maorg@nvidia.com</a></p>
