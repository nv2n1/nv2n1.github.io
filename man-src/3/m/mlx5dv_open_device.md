---
title: "mlx5dv_open_device(3)"
name: "mlx5dv_open_device"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_open_device/"
description: "mlx5dv_open_device – Open an RDMA device context for the mlx5 provider"
---

<p>mlx5dv_open_device – Open an RDMA device context for the mlx5 provider</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> ibv_context *
mlx5dv_open_device(<b>struct</b> ibv_device *device, <b>struct</b> mlx5dv_context_attr *attr);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Open an RDMA device context with specific mlx5 provider attributes.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>RDMA device to open.</dd>
</dl>
<p><i>attr</i></p> <h3>mlx5dv_context_attr</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_context_attr {
        uint32_t flags;
        uint64_t comp_mask;
        <b>struct</b> ibv_fd_arr *fds;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>flags</i></dt> 

<dd> <pre>  A bitwise OR of the various values described below.
  *MLX5DV_CONTEXT_FLAGS_DEVX*:
  Allocate a DEVX context
    </pre> </dd></dl>
<dl> 
<dt><i>comp_mask</i></dt> 

<dd> <pre>  Bitmask specifying what fields in the structure are valid
  *MLX5DV_CONTEXT_ATTR_MASK_FD_ARRAY*:
  Valid value in *fds*
    </pre> </dd></dl>
<dl> 
<dt><i>fds</i></dt> 

<dd> <pre>  Used to pass a file descriptor array.
    </pre> </dd></dl> <h3>ibv_fd_arr</h3>
<dl> 
 
<dd> <pre><b>struct</b> ibv_fd_arr {
        int *arr;
        uint32_t count;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>arr</i></dt> 

<dd> <pre> Pointer to the file descriptor array.
    </pre> </dd></dl>
<dl> 
<dt><i>count</i></dt> 

<dd> <pre> Number of elements in the array.
    </pre> </dd></dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the allocated device context, or NULL if the request fails.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a>(3)</i></p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
