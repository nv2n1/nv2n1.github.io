---
title: "mlx5dv_devx_umem_unimport(3)"
name: "mlx5dv_devx_umem_unimport"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_umem_unimport/"
description: "mlx5dv_devx_umem_export – Export DEVX UMEM attributes for cross-process sharing"
---

<p>mlx5dv_devx_umem_export – Export DEVX UMEM attributes for cross-process sharing</p>
<p>mlx5dv_devx_umem_import - Import a DEVX UMEM from exported attributes</p>
<p>mlx5dv_devx_umem_unimport - Unimport a DEVX UMEM</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_devx_umem_export(<b>struct</b> mlx5dv_devx_umem *umem, void *data);
<b>struct</b> mlx5dv_devx_umem *
mlx5dv_devx_umem_import(<b>struct</b> ibv_context *context, void *data);
void mlx5dv_devx_umem_unimport(<b>struct</b> mlx5dv_devx_umem *umem);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>These functions enable cross-process sharing of DEVX UMEM objects.</p>
<p><i>mlx5dv_devx_umem_export()</i> exports DEVX UMEM attributes into a data buffer. The buffer must be allocated by the caller with at least the size returned by <i>mlx5dv_get_export_sizes()</i> in the <i>devx_umem_attrs_size</i> field.</p>
<p><i>mlx5dv_devx_umem_import()</i> returns a DEVX UMEM that is associated with the exported attributes in the given <i>context</i>. The <i>data</i> buffer must have been previously filled by <i>mlx5dv_devx_umem_export()</i>.</p>
<p>The <i>context</i> can be the original UMEM registering context or any context sharing the same kernel resources (e.g., via <i>ibv_import_device()</i>).</p>
<p><i>mlx5dv_devx_umem_unimport()</i> unimports a DEVX UMEM that was imported via <i>mlx5dv_devx_umem_import()</i>. Once the UMEM usage has ended, either <i>mlx5dv_devx_umem_dereg()</i> or <i>mlx5dv_devx_umem_unimport()</i> should be called. <i>mlx5dv_devx_umem_dereg()</i> deregisters the kernel object, while <i>mlx5dv_devx_umem_unimport()</i> only cleans up local resources without affecting the kernel object.</p>
<p>It is the responsibility of the application to coordinate between all contexts that use this UMEM. Once deregistration is done, no other process can use the object except for unimport. All users must collaborate to ensure this.</p> <h2>ARGUMENTS</h2> <h3>mlx5dv_devx_umem_export</h3>
<dl> 
<dt><i>umem</i></dt> 
<dd>The DEVX UMEM to export.</dd> 
<dt><i>data</i></dt> 
<dd>Pointer to a buffer to be filled with the exported attributes. The buffer must be at least <i>devx_umem_attrs_size</i> bytes as returned by <i>mlx5dv_get_export_sizes()</i>.</dd>
</dl> <h3>mlx5dv_devx_umem_import</h3>
<dl> 
<dt><i>context</i></dt> 
<dd>RDMA device context to import the DEVX UMEM into.</dd> 
<dt><i>data</i></dt> 
<dd>Pointer to a buffer previously filled by <i>mlx5dv_devx_umem_export()</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><i>mlx5dv_devx_umem_export()</i> returns 0 on success, or the value of errno on error.</p>
<p><i>mlx5dv_devx_umem_import()</i> returns a pointer to a <i>struct</i> <i>mlx5dv_devx_umem</i> on success, or NULL on error with errno set.</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_devx_umem_reg</b>, <b>mlx5dv_get_export_sizes</b>, <b>mlx5dv_open_device</b></p> <h2>AUTHOR</h2>
<p>Maher Sanalla <a href="mailto:msanalla@nvidia.com">msanalla@nvidia.com</a></p>
