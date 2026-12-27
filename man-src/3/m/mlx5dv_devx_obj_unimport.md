---
title: "mlx5dv_devx_obj_unimport(3)"
name: "mlx5dv_devx_obj_unimport"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_obj_unimport/"
description: "mlx5dv_devx_obj_export – Export DEVX object attributes for cross-process sharing"
---

<p>mlx5dv_devx_obj_export – Export DEVX object attributes for cross-process sharing</p>
<p>mlx5dv_devx_obj_import - Import a DEVX object from exported attributes</p>
<p>mlx5dv_devx_obj_unimport - Unimport a DEVX object</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_devx_obj_export(<b>struct</b> mlx5dv_devx_obj *obj, void *data);
<b>struct</b> mlx5dv_devx_obj *mlx5dv_devx_obj_import(<b>struct</b> ibv_context *context,
                                               void *data);
void mlx5dv_devx_obj_unimport(<b>struct</b> mlx5dv_devx_obj *obj);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>These functions enable cross-process sharing of DEVX objects.</p>
<p><i>mlx5dv_devx_obj_export()</i> exports DEVX object attributes into a buffer. The buffer must be allocated by the caller with at least the size returned by <i>mlx5dv_get_export_sizes()</i> in the <i>devx_obj_attrs_size</i> field.</p>
<p><i>mlx5dv_devx_obj_import()</i> returns a DEVX object that is associated with the exported attributes in the given <i>context</i>. The <i>data</i> buffer must have been previously filled by <i>mlx5dv_devx_obj_export()</i>.</p>
<p>The <i>context</i> can be the original object creating context or any context sharing the same kernel resources (e.g., via <i>ibv_import_device()</i>).</p>
<p><i>mlx5dv_devx_obj_unimport()</i> unimports a DEVX object that was imported via <i>mlx5dv_devx_obj_import()</i>. Once the object usage has ended, either <i>mlx5dv_devx_obj_destroy()</i> or <i>mlx5dv_devx_obj_unimport()</i> should be called. <i>mlx5dv_devx_obj_destroy()</i> destroys the kernel object, while <i>mlx5dv_devx_obj_unimport()</i> only cleans up local resources without affecting the kernel object.</p>
<p>It is the responsibility of the application to coordinate between all contexts that use this object. Once destroy is done, no other process can use the object except for unimport. All users must collaborate to ensure this.</p> <h2>ARGUMENTS</h2> <h3>mlx5dv_devx_obj_export</h3>
<dl> 
<dt><i>obj</i></dt> 
<dd>The DEVX object to export.</dd> 
<dt><i>data</i></dt> 
<dd>Pointer to a buffer to be filled with the exported attributes. The buffer must be at least <i>devx_obj_attrs_size</i> bytes as returned by <i>mlx5dv_get_export_sizes()</i>.</dd>
</dl> <h3>mlx5dv_devx_obj_import</h3>
<dl> 
<dt><i>context</i></dt> 
<dd>RDMA device context to import the DEVX object into.</dd> 
<dt><i>data</i></dt> 
<dd>Pointer to a buffer previously filled by <i>mlx5dv_devx_obj_export()</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><i>mlx5dv_devx_obj_export()</i> returns 0 on success, or the value of errno on error.</p>
<p><i>mlx5dv_devx_obj_import()</i> returns a pointer to a <i>struct</i> <i>mlx5dv_devx_obj</i> on success, or NULL on error with errno set.</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_devx_obj_create</b>, <b>mlx5dv_get_export_sizes</b>, <b>mlx5dv_open_device</b></p> <h2>AUTHOR</h2>
<p>Maher Sanalla <a href="mailto:msanalla@nvidia.com">msanalla@nvidia.com</a></p>
