---

title: "mlx5dv_alloc_dm(3)"
name: "mlx5dv_alloc_dm"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_alloc_dm/"
description: "mlx5dv_alloc_dm – allocates device memory (DM)"
---

<p>mlx5dv_alloc_dm – allocates device memory (DM)</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> ibv_dm *mlx5dv_alloc_dm(<b>struct</b> ibv_context *context,
                   <b>struct</b> ibv_alloc_dm_attr *dm_attr,
                   <b>struct</b> mlx5dv_alloc_dm_attr *mlx5_dm_attr)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>mlx5dv_alloc_dm()</b> allocates device memory (DM) with specific driver properties.</p> <h2>ARGUMENTS</h2>
<p>Please see <i><a href="/docs/linux/man/3-ibv_alloc_dm/">ibv_alloc_dm</a>(3)</i> man page for <i>context</i> and <i>dm_attr</i>.</p> <h3>mlx5_dm_attr</h3>
<dl> 
 
<dd> <pre><b>struct</b> mlx5dv_alloc_dm_attr {
    <b>enum</b> mlx5dv_alloc_dm_type type;
    uint64_t comp_mask;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>type</i></dt> 
<dd>The device memory type user wishes to allocate:</dd>
</dl>
<p>MLX5DV_DM_TYPE_MEMIC Device memory of type MEMIC - On-Chip memory that can be allocated and used as memory region for transmitting/receiving packet directly from/to the memory on the chip. MLX5DV_DM_TYPE_STEERING_SW_ICM Device memory of type STEERING SW ICM - This memory is used by the device to store the packet steering tables and rules. Can be used for direct table and steering rules creation when allocated by a privileged user. MLX5DV_DM_TYPE_HEADER_MODIFY_SW_ICM Device memory of type HEADER MODIFY SW ICM - This memory is used by the device to store the packet header modification tables and rules. Can be used for direct table and header modification rules creation when allocated by a privileged user. MLX5DV_DM_TYPE_HEADER_MODIFY_PATTERN_SW_ICM Device memory of type HEADER MODIFY PATTERN SW ICM - This memory is used by the device to store packet header modification patterns/templates. Can be used for direct table and header modification rules creation when allocated by a privileged user. MLX5DV_DM_TYPE_ENCAP_SW_ICM Device memory of type PACKET ENCAP SW ICM - This memory is used by the device to store packet encap data. Can be used for packet encap reformat rules creation when allocated by a privileged user.</p>
<dl> 
<dt><i>comp_mask</i></dt> 
<dd>Bitmask specifying what fields in the structure are valid: Currently reserved and should be set to 0.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>mlx5dv_alloc_dm()</b> returns a pointer to the created DM, on error NULL will be returned and errno will be set.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_alloc_dm/">ibv_alloc_dm</a></b>(3),</p> <h2>AUTHOR</h2>
<p>Ariel Levkovich <a href="mailto:lariel@mellanox.com">lariel@mellanox.com</a></p>
