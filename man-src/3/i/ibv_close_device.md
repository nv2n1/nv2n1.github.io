---

title: "ibv_close_device(3)"
name: "ibv_close_device"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_close_device/"
description: "ibv_open_device, ibv_close_device – open and close an RDMA device context"
---

<p>ibv_open_device, ibv_close_device – open and close an RDMA device context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/verbs.h&gt;
struct ibv_context *ibv_open_device(struct ibv_device *device);
int ibv_close_device(struct ibv_context *context);</code></pre><h2>DESCRIPTION</h2>
<p><b>ibv_open_device()</b> opens the device <i>device</i> and creates a context for further use.</p>
<p><b>ibv_close_device()</b> closes the device context <i>context.</i></p> <h2>RETURN VALUE</h2>
<p><b>ibv_open_device()</b> returns a pointer to the allocated device context, or NULL if the request fails.</p>
<p><b>ibv_close_device()</b> returns 0 on success, -1 on failure.</p> <h2>NOTES</h2>
<p><b>ibv_close_device()</b> does not release all the resources allocated using context <i>context.</i> To avoid resource leaks, the user should release all associated resources before closing a context.</p>
<p>Setting the environment variable **RDMAV_ALLOW_DISASSOC_DESTROY** tells the library to relate an EIO from destroy commands as a success as the kernel resources were already released. This comes to prevent memory leakage in the user space area upon device disassociation. Applications using this flag cannot call ibv_get_cq_event or ibv_get_async_event concurrently with any call to an object destruction function.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_get_device_list/">ibv_get_device_list</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_device/">ibv_query_device</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_port/">ibv_query_port</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_gid/">ibv_query_gid</a></b>(3), <b><a href="/docs/linux/man/3-ibv_query_pkey/">ibv_query_pkey</a></b>(3)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Dotan Barak &lt;dotanba@gmail.com&gt;</dt> 

</dl>
