---

title: "mlx5dv_devx_subscribe_devx_event_fd(3)"
name: "mlx5dv_devx_subscribe_devx_event_fd"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_subscribe_devx_event_fd/"
description: "mlx5dv_devx_subscribe_devx_event – Subscribe over an event channel for device events."
---

<p>mlx5dv_devx_subscribe_devx_event – Subscribe over an event channel for device events.</p>
<p>mlx5dv_devx_subscribe_devx_event_fd - Subscribe over an event channel for device events to signal eventfd.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_devx_subscribe_devx_event(<b>struct</b> mlx5dv_devx_event_channel *dv_event_channel,
                     <b>struct</b> mlx5dv_devx_obj *obj,
                     uint16_t events_sz,
                     uint16_t events_num[],
                     uint64_t cookie)
int mlx5dv_devx_subscribe_devx_event_fd(<b>struct</b> mlx5dv_devx_event_channel *dv_event_channel,
                    int fd,
                    <b>struct</b> mlx5dv_devx_obj *obj,
                    uint16_t event_num)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Subscribe over a DEVX event channel for device events.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>dv_event_channel</i></dt> 
<dd>Event channel to subscribe over.</dd> 
<dt><i>fd</i></dt> 
<dd>A file descriptor that previously was opened by the eventfd() system call.</dd> 
<dt><i>obj</i></dt> 
<dd>DEVX object that <i>events_num</i> relates to, can be NULL for unaffiliated events.</dd> 
<dt><i>events_sz</i></dt> 
<dd>Size of the <i>events_num</i> buffer that holds the events to subscribe for.</dd> 
<dt><i>events_num</i></dt> 
<dd>Holds the required event numbers to subscribe for, numbers are according to the device specification.</dd> 
<dt><i>cookie</i></dt> 
<dd>The value to be returned back when reading the event, can be used as an ID for application use.</dd>
</dl> <h2>NOTES</h2>
<p>When mlx5dv_devx_subscribe_devx_event_fd will be used the <i>fd</i> will be signaled once an event has occurred.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-mlx5dv_open_device/">mlx5dv_open_device</a>(3)</i>, <i><a href="/docs/linux/man/3-mlx5dv_devx_create_event_channel/">mlx5dv_devx_create_event_channel</a>(3)</i>, <i><a href="/docs/linux/man/3-mlx5dv_devx_get_event/">mlx5dv_devx_get_event</a>(3)</i></p>
<p>#AUTHOR</p>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
