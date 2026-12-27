---
title: "mlx5dv_vfio_get_events_fd(3)"
name: "mlx5dv_vfio_get_events_fd"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_vfio_get_events_fd/"
description: "mlx5dv_vfio_get_events_fd – Get the file descriptor to manage driver events."
---

<p>mlx5dv_vfio_get_events_fd – Get the file descriptor to manage driver events.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_vfio_get_events_fd(<b>struct</b> ibv_context *ctx);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the file descriptor to be used for managing driver events.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ctx</i></dt> 
<dd>device context that was opened for VFIO by calling mlx5dv_get_vfio_device_list().</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the internal matching file descriptor.</p> <h2>NOTES</h2>
<p>Client code should poll the returned file descriptor and once there is some data to be managed immediately call <i>mlx5dv_vfio_process_events()</i>.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a>(3)</i> <i><a href="/docs/linux/man/3-ibv_free_device_list/">ibv_free_device_list</a>(3)</i> <i>mlx5dv_get_vfio_device_list(3)</i></p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@nvidia.com">yishaih@nvidia.com</a></p>
