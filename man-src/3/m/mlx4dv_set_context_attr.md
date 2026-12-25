---

title: "mlx4dv_set_context_attr(3)"
name: "mlx4dv_set_context_attr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx4dv_set_context_attr/"
description: "mlx4dv_set_context_attr – Set context attributes"
---

<p>mlx4dv_set_context_attr – Set context attributes</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx4dv.h&gt;</b>
int mlx4dv_set_context_attr(<b>struct</b> ibv_context *context,
                            <b>enum</b> mlx4dv_set_ctx_attr_type attr_type,
                            void *attr);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>mlx4dv_set_context_attr gives the ability to set vendor specific attributes on the RDMA context.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>RDMA device context to work on.</dd> 
<dt><i>attr_type</i></dt> 
<dd>The type of the provided attribute.</dd> 
<dt><i>attr</i></dt> 
<dd>Pointer to the attribute to be set. ## attr_type</dd>
<dd> <pre><b>enum</b> mlx4dv_set_ctx_attr_type {
    <i>/* Attribute type uint8_t */</i>
    MLX4DV_SET_CTX_ATTR_LOG_WQS_RANGE_SZ    = 0,
    MLX4DV_SET_CTX_ATTR_BUF_ALLOCATORS  = 1,
};
    </pre> </dd></dl>
<dl> 
<dt><i>MLX4DV_SET_CTX_ATTR_LOG_WQS_RANGE_SZ</i></dt> 
<dd>Change the LOG WQs Range size for RSS</dd> 
<dt><i>MLX4DV_SET_CTX_ATTR_BUF_ALLOCATORS</i></dt> 
<dd>Provide an external buffer allocator</dd>
<dd> <pre><b>struct</b> mlx4dv_ctx_allocators {
    void *(*alloc)(size_t size, void *priv_data);
    void (*free)(void *ptr, void *priv_data);
    void *data;
};
    </pre> </dd></dl>
<dl> 
<dt><i>alloc</i></dt> 
<dd>Function used for buffer allocation instead of libmlx4 internal method</dd> 
<dt><i>free</i></dt> 
<dd>Function used to free buffers allocated by alloc function</dd> 
<dt><i>data</i></dt> 
<dd>Metadata that can be used by alloc and free functions</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p>
<p>#AUTHOR</p>
<p>Majd Dibbiny <a href="mailto:majd@mellanox.com">majd@mellanox.com</a></p>
