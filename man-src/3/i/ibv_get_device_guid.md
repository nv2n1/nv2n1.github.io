---

title: "ibv_get_device_guid(3)"
name: "ibv_get_device_guid"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_get_device_guid/"
description: "ibv_get_device_guid – get an RDMA device’s GUID"
---

<p>ibv_get_device_guid – get an RDMA device’s GUID</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
uint64_t ibv_get_device_guid(<b>struct</b> ibv_device *device);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_get_device_guid()</b> returns the Global Unique IDentifier (GUID) of the RDMA device <i>device</i>.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_get_device_guid()</b> returns the GUID of the device in network byte order.</p> <h2>SEE ALSO</h2>
<p><b>ibv_get_device_index</b>(3), <b><a href="/docs/linux/man/3-ibv_get_device_list/">ibv_get_device_list</a></b>(3), <b><a href="/docs/linux/man/3-ibv_get_device_name/">ibv_get_device_name</a></b>(3), <b><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Dotan Barak <a href="mailto:dotanba@gmail.com">dotanba@gmail.com</a></p>
