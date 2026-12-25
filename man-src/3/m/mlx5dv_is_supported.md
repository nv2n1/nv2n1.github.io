---
title: "mlx5dv_is_supported(3)"
name: "mlx5dv_is_supported"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_is_supported/"
description: "mlx5dv_is_supported – Check whether an RDMA device implemented by the mlx5 provider"
---

<p>mlx5dv_is_supported – Check whether an RDMA device implemented by the mlx5 provider</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
bool mlx5dv_is_supported(<b>struct</b> ibv_device *device);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>mlx5dv functions may be called only if this function returns true for the RDMA device.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>RDMA device to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if device is implemented by mlx5 provider.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-mlx5dv/">mlx5dv</a>(7)</i></p> <h2>AUTHOR</h2>
<p>Artemy Kovalyov <a href="mailto:artemyko@mellanox.com">artemyko@mellanox.com</a></p>
