---
title: "mlx5dv_get_export_sizes(3)"
name: "mlx5dv_get_export_sizes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_get_export_sizes/"
description: "mlx5dv_get_export_sizes – Query export buffer sizes for mlx5 objects"
---

<p>mlx5dv_get_export_sizes – Query export buffer sizes for mlx5 objects</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_export_sizes {
    uint32_t var_attrs_size;
    uint32_t devx_umem_attrs_size;
    uint32_t devx_obj_attrs_size;
};
void mlx5dv_get_export_sizes(<b>struct</b> mlx5dv_export_sizes *sizes);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><i>mlx5dv_get_export_sizes()</i> returns the buffer sizes required by the export/import APIs for each supported object type. The caller should use these sizes to allocate data buffers before calling the corresponding export/import functions.</p>
<p>The returned sizes reflect the library’s internal data layout and may change between library versions.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>sizes</i></dt> 
<dd>Pointer to a <i>struct mlx5dv_export_sizes</i> to be filled.</dd>
</dl> <h3>mlx5dv_export_sizes</h3>
<dl> 
<dt><i>var_attrs_size</i></dt> 
<dd>Buffer size required for <i>mlx5dv_var_export()</i> / <i>mlx5dv_var_import()</i>.</dd> 
<dt><i>devx_umem_attrs_size</i></dt> 
<dd>Buffer size required for <i>mlx5dv_devx_umem_export()</i> / <i>mlx5dv_devx_umem_import()</i>.</dd> 
<dt><i>devx_obj_attrs_size</i></dt> 
<dd>Buffer size required for <i>mlx5dv_devx_obj_export()</i> / <i>mlx5dv_devx_obj_import()</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mlx5dv_var_export</b>, <b>mlx5dv_devx_umem_export</b>, <b>mlx5dv_devx_obj_export</b></p> <h2>AUTHOR</h2>
<p>Maher Sanalla <a href="mailto:msanalla@nvidia.com">msanalla@nvidia.com</a></p>
