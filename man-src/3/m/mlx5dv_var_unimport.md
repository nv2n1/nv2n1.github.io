---
title: "mlx5dv_var_unimport(3)"
name: "mlx5dv_var_unimport"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_var_unimport/"
description: "mlx5dv_var_export – Export VAR attributes for cross-process sharing"
---

<p>mlx5dv_var_export – Export VAR attributes for cross-process sharing</p>
<p>mlx5dv_var_import - Import a VAR from exported attributes</p>
<p>mlx5dv_var_unimport - Unimport a VAR</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_var_export(<b>struct</b> mlx5dv_var *dv_var, void *data);
<b>struct</b> mlx5dv_var *mlx5dv_var_import(<b>struct</b> ibv_context *context,
                                     void *data);
void mlx5dv_var_unimport(<b>struct</b> mlx5dv_var *dv_var);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>These functions enable cross-process sharing of VAR objects.</p>
<p><i>mlx5dv_var_export()</i> exports a VAR attributes into a data buffer. The buffer must be allocated by the caller with at least the size returned by <i>mlx5dv_get_export_sizes()</i> in the <i>var_attrs_size</i> field.</p>
<p><i>mlx5dv_var_import()</i> returns a VAR that is associated with the exported attributes in the given <i>context</i>.</p>
<p>The <i>context</i> can be the original VAR allocating context or any context sharing the same kernel resources (e.g., via <i>ibv_import_device()</i>).</p>
<p><i>mlx5dv_var_unimport()</i> unimports a VAR that was imported via <i>mlx5dv_var_import()</i>. Once the VAR usage has ended, either <i>mlx5dv_free_var()</i> or <i>mlx5dv_var_unimport()</i> should be called. <i>mlx5dv_free_var()</i> destroys the kernel object, while <i>mlx5dv_var_unimport()</i> only cleans up local resources without affecting the kernel object.</p>
<p>It is the responsibility of the application to coordinate between all contexts that use this VAR. Once destroy/free is done, no other process can use the object except for unimport. All users must collaborate to ensure this.</p> <h2>ARGUMENTS</h2> <h3>mlx5dv_var_export</h3>
<dl> 
<dt><i>dv_var</i></dt> 
<dd>The VAR object to export.</dd> 
<dt><i>data</i></dt> 
<dd>Pointer to a buffer to be filled with the exported attributes. The buffer must be at least <i>var_attrs_size</i> bytes as returned by <i>mlx5dv_get_export_sizes()</i>.</dd>
</dl> <h3>mlx5dv_var_import</h3>
<dl> 
<dt><i>context</i></dt> 
<dd>RDMA device context to import the VAR into.</dd> 
<dt><i>data</i></dt> 
<dd>Pointer to a buffer previously filled by <i>mlx5dv_var_export()</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><i>mlx5dv_var_export()</i> returns 0 on success, or the value of errno on error.</p>
<p><i>mlx5dv_var_import()</i> returns a pointer to a <i>struct</i> <i>mlx5dv_var</i> on success, or NULL on error with errno set.</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_alloc_var</b>, <b>mlx5dv_get_export_sizes</b>, <b>mlx5dv_open_device</b></p> <h2>AUTHOR</h2>
<p>Maher Sanalla <a href="mailto:msanalla@nvidia.com">msanalla@nvidia.com</a></p>
