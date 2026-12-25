---

title: "mlx5dv_devx_destroy_event_channel(3)"
name: "mlx5dv_devx_destroy_event_channel"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_destroy_event_channel/"
description: "mlx5dv_devx_create_event_channel – Create an event channel to be used for DEVX asynchronous events."
---

<p>mlx5dv_devx_create_event_channel – Create an event channel to be used for DEVX asynchronous events.</p>
<p>mlx5dv_devx_destroy_event_channel - Destroy a DEVX event channel.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_devx_event_channel {
    int fd;
};
<b>struct</b> mlx5dv_devx_event_channel *
mlx5dv_devx_create_event_channel(<b>struct</b> ibv_context *context,
                                 <b>enum</b> mlx5dv_devx_create_event_channel_flags flags)
void mlx5dv_devx_destroy_event_channel(<b>struct</b> mlx5dv_devx_event_channel *event_channel)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Create or destroy a channel to be used for DEVX asynchronous events.</p>
<p>The create verb exposes an mlx5dv_devx_event_channel object that can be used to read asynchronous DEVX events. This lets an application to subscribe to get device events and once an event occurred read it from this object.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 

<dd> <pre>  RDMA device context to create the channel on.
    </pre> </dd></dl>
<dl> 
<dt><i>flags</i></dt> 
<dd>MLX5DV_DEVX_CREATE_EVENT_CHANNEL_FLAGS_OMIT_EV_DATA: omit the event data on this channel.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon success <i>mlx5dv_devx_create_event_channel</i> will return a new <i>struct mlx5dv_devx_event_channel</i> object, on error NULL will be returned and errno will be set.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-mlx5dv_open_device/">mlx5dv_open_device</a>(3)</i>, <i><a href="/docs/linux/man/3-mlx5dv_devx_obj_create/">mlx5dv_devx_obj_create</a>(3)</i></p>
<p>#AUTHOR</p>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
