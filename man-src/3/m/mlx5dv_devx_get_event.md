---

title: "mlx5dv_devx_get_event(3)"
name: "mlx5dv_devx_get_event"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_get_event/"
description: "mlx5dv_devx_get_event – Get an asynchronous event."
---

<p>mlx5dv_devx_get_event – Get an asynchronous event.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_devx_async_event_hdr {
    uint64_t    cookie;
    uint8_t     out_data[];
};
ssize_t mlx5dv_devx_get_event(<b>struct</b> mlx5dv_devx_event_channel *event_channel,
                              <b>struct</b> mlx5dv_devx_async_event_hdr *event_data,
                              size_t event_resp_len)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Get a device event on the given <i>event_channel</i>. Post a successful subscription over the event channel by calling to mlx5dv_devx_subscribe_devx_event() the application should use this API to get the response once an event has occurred.</p>
<p>Upon response the <i>cookie</i> that was supplied upon the subscription is returned and the <i>out_data</i> includes the data itself. The <i>out_data</i> may be omitted in case the channel was created with the omit data flag.</p>
<p>The application must supply a large enough buffer to hold the event according to the device specification, the buffer size is given by the input <i>event_resp_len</i> parameter.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>event_channel</i></dt> 

<dd> <pre>  The channel to get the event over.
    </pre> </dd></dl>
<dl> 
<dt><i>event_data</i></dt> 
<dd>The output data from the asynchronous event.</dd> 
<dt><i>event_resp_len</i></dt> 
<dd>The output buffer size to hold the response.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon success <i>mlx5dv_devx_get_event</i> will return the number of bytes read, otherwise -1 will be returned and errno was set.</p> <h2>NOTES</h2>
<p>In case the <i>event_channel</i> was created with the omit data flag, events having the same type may be combined per subscription and be reported once with the matching <i>cookie</i>. In that mode of work, ordering is not preserved between those events to other on this channel.</p>
<p>On the other hand, when each event should hold the device data ordering is preserved, however, events might be loose as of lack of kernel memory, in that case EOVERFLOW will be reported.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-mlx5dv_open_device/">mlx5dv_open_device</a>(3)</i>, <i><a href="/docs/linux/man/3-mlx5dv_devx_subscribe_devx_event/">mlx5dv_devx_subscribe_devx_event</a>(3)</i></p>
<p>#AUTHOR</p>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
