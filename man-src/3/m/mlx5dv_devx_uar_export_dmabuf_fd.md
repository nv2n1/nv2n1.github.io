---
title: "mlx5dv_devx_uar_export_dmabuf_fd(3)"
name: "mlx5dv_devx_uar_export_dmabuf_fd"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_uar_export_dmabuf_fd/"
description: "mlx5dv_devx_uar_export_dmabuf_fd – export dmabuf fd for a given mlx5dv_devx_uar."
---

<p>mlx5dv_devx_uar_export_dmabuf_fd – export dmabuf fd for a given mlx5dv_devx_uar.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_devx_uar_export_dmabuf_fd(<b>struct</b> mlx5dv_devx_uar *devx_uar);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>mlx5dv_devx_uar_export_dmabuf_fd()</b> exports a dmabuf fd that is associated with the given <i>devx_uar</i>.</p>
<p>The returned fd can be later used for DMA and RDMA operations associated with it.</p>
<p>Once the usage has been ended, close() should be called while supplying the fd.</p>
<p>This call will release resources that were earlier allocated using the <b>mlx5dv_devx_uar_export_dmabuf_fd()</b> API.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>devx_uar</i></dt> 
<dd>An mlx5dv_devx_uar pointer to export the dmabuf fd for its memory.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>mlx5dv_devx_uar_export_dmabuf_fd()</b> returns an fd number &gt;= 0 upon success, or -1 if the request fails and errno set to the error.</p> <h2>SEE ALSO</h2>
<p><b>ibv_reg_mr_ex</b>(3) <b>ibv_dm_export_dmabuf_fd</b>(3)</p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@nvidia.com">yishaih@nvidia.com</a></p>
