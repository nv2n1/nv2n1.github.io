---

title: "ibv_get_device_name(3)"
name: "ibv_get_device_name"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_get_device_name/"
description: "ibv_get_device_name – get an RDMA device’s name"
---

<p>ibv_get_device_name – get an RDMA device’s name</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
const char *ibv_get_device_name(<b>struct</b> ibv_device *device);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_get_device_name()</b> returns a human-readable name associated with the RDMA device <i>device</i>.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_get_device_name()</b> returns a pointer to the device name, or NULL if the request fails.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_get_device_guid/">ibv_get_device_guid</a></b>(3), <b><a href="/docs/linux/man/3-ibv_get_device_list/">ibv_get_device_list</a></b>(3), <b><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Dotan Barak <a href="mailto:dotanba@gmail.com">dotanba@gmail.com</a></p>
