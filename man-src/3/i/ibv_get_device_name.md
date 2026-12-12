---

title: "ibv_get_device_name(3)"
name: "ibv_get_device_name"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_get_device_name/"
description: "ibv_get_device_name - get an RDMA device's name"
---

ibv_get_device_name - get an RDMA device's name 

<h2>SYNOPSIS</h2>

<dl>
<dd> <pre><code>
#include &lt;infiniband/verbs.h&gt;
const char *ibv_get_device_name(struct ibv_device *device);
</code></pre></dd></dl>

<h2>DESCRIPTION</h2>

 

 ibv_get_device_name() returns a human-readable name associated with the RDMA device device.

<h2>RETURN VALUE</h2>

 

 ibv_get_device_name() returns a pointer to the device name, or NULL if the request fails.

<h2>SEE ALSO</h2>

 

 ibv_get_device_guid(3), ibv_get_device_list(3), ibv_open_device(3)

<h2>AUTHOR</h2>

 

 Dotan Barak &lt;dotanba [at] gmail.com&gt;
