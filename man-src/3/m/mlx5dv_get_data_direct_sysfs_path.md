---
title: "mlx5dv_get_data_direct_sysfs_path(3)"
name: "mlx5dv_get_data_direct_sysfs_path"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_get_data_direct_sysfs_path/"
description: "mlx5dv_get_data_direct_sysfs_path – Get the sysfs path of a data direct device"
---

<p>mlx5dv_get_data_direct_sysfs_path – Get the sysfs path of a data direct device</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_get_data_direct_sysfs_path(<b>struct</b> ibv_context *context, char *buf,
                                      size_t buf_len)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Get the sysfs path of the data direct device that is associated with the given <i>context</i>.</p>
<p>This lets an application to discover whether/which data direct device is associated with the given <i>context</i>.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>RDMA device context to work on.</dd> 
<dt><i>buf</i></dt> 
<dd>The buffer where to place the sysfs path of the associated data direct device.</dd> 
<dt><i>buf_len</i></dt> 

<dd> <pre>  The length of the buffer.
    </pre> </dd></dl> <h2>RETURN VALUE</h2>
<p>Upon success 0 is returned or the value of errno on a failure.</p> <h2>ERRORS</h2>
<p>The below specific error values should be considered.</p>
<dl> 
<dt>ENODEV</dt> 

<dd> <pre>  There is no associated data direct device for the given *context*.
    </pre> </dd></dl>
<dl> 
<dt>ENOSPC</dt> 

<dd> <pre>  The input buffer size is too small to hold the full sysfs path.
    </pre> </dd></dl> <h2>NOTES</h2>
<p>Upon succees, the caller should add the /sys/ prefix to get the full sysfs path.</p> <h2>SEE ALSO</h2>
<p><i>mlx5dv_reg_dmabuf_mr(3)</i></p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@nvidia.com">yishaih@nvidia.com</a></p>
