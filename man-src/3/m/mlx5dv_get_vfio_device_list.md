---
title: "mlx5dv_get_vfio_device_list(3)"
name: "mlx5dv_get_vfio_device_list"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_get_vfio_device_list/"
description: "mlx5dv_get_vfio_device_list – Get list of available devices to be used over VFIO"
---

<p>mlx5dv_get_vfio_device_list – Get list of available devices to be used over VFIO</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> ibv_device **
mlx5dv_get_vfio_device_list(<b>struct</b> mlx5dv_vfio_context_attr *attr);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns a NULL-terminated array of devices based on input <i>attr</i>.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>attr</i></dt> 
<dd>Describe the VFIO devices to return in list.</dd>
</dl> <h3><i>attr</i> argument</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_vfio_context_attr {
    const char *pci_name;
    uint32_t flags;
    uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>pci_name</i></dt> 

<dd> <pre> The PCI name of the required device.
    </pre> </dd></dl>
<dl> 
<dt><i>flags</i></dt> 

<dd> <pre>  A bitwise OR of the various values described below.
  *MLX5DV_VFIO_CTX_FLAGS_INIT_LINK_DOWN*:
  Upon device initialization link should stay down.
    </pre> </dd></dl>
<dl> 
<dt><i>comp_mask</i></dt> 

<dd> <pre>  Bitmask specifying what fields in the structure are valid.
    </pre> </dd></dl> <h2>RETURN VALUE</h2>
<p>Returns the array of the matching devices, or sets errno and returns NULL if the request fails.</p> <h2>NOTES</h2>
<p>Client code should open all the devices it intends to use with ibv_open_device() before calling ibv_free_device_list(). Once it frees the array with ibv_free_device_list(), it will be able to use only the open devices; pointers to unopened devices will no longer be valid.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-ibv_open_device/">ibv_open_device</a>(3)</i> <i><a href="/docs/linux/man/3-ibv_free_device_list/">ibv_free_device_list</a>(3)</i></p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@nvidia.com">yishaih@nvidia.com</a></p>
