---
title: "ibv_get_device_index(3)"
name: "ibv_get_device_index"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_get_device_index/"
description: "ibv_get_device_index – get an RDMA device index"
---

<p>ibv_get_device_index – get an RDMA device index</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_get_device_index(<b>struct</b> ibv_device *device);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_get_device_index()</b> returns stable IB device index as it is assigned by the kernel.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_get_device_index()</b> returns an index, or -1 if the kernel doesn’t support device indexes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_get_device_name/">ibv_get_device_name</a></b>(3), <b><a href="/docs/linux/man/3-ibv_get_device_guid/">ibv_get_device_guid</a></b>(3), <b><a href="/docs/linux/man/3-ibv_get_device_list/">ibv_get_device_list</a></b>(3), <b><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Leon Romanovsky <a href="mailto:leonro@mellanox.com">leonro@mellanox.com</a></p>
