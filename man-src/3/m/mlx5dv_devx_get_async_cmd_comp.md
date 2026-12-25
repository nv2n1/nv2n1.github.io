---

title: "mlx5dv_devx_get_async_cmd_comp(3)"
name: "mlx5dv_devx_get_async_cmd_comp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_get_async_cmd_comp/"
description: "mlx5dv_devx_create_cmd_comp – Create a command completion to be used for DEVX asynchronous commands."
---

<p>mlx5dv_devx_create_cmd_comp – Create a command completion to be used for DEVX asynchronous commands.</p>
<p>mlx5dv_devx_destroy_cmd_comp - Destroy a devx command completion.</p>
<p>mlx5dv_devx_get_async_cmd_comp - Get an asynchronous command completion. # SYNOPSIS</p>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
<b>struct</b> mlx5dv_devx_cmd_comp {
    int fd;
};
<b>struct</b> mlx5dv_devx_cmd_comp *
mlx5dv_devx_create_cmd_comp(<b>struct</b> ibv_context *context)
void mlx5dv_devx_destroy_cmd_comp(<b>struct</b> mlx5dv_devx_cmd_comp *cmd_comp)
<b>struct</b> mlx5dv_devx_async_cmd_hdr {
    uint64_t    wr_id;
    uint8_t     out_data[];
};
int mlx5dv_devx_get_async_cmd_comp(<b>struct</b> mlx5dv_devx_cmd_comp *cmd_comp,
                   <b>struct</b> mlx5dv_devx_async_cmd_hdr *cmd_resp,
                   size_t cmd_resp_len)
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Create or destroy a command completion to be used for DEVX asynchronous commands.</p>
<p>The create verb exposes an mlx5dv_devx_cmd_comp object that can be used as part of asynchronous DEVX commands. This lets an application run asynchronously without blocking and once the response is ready read it from this object.</p>
<p>The response can be read by the mlx5dv_devx_get_async_cmd_comp() API, upon response the <i>wr_id</i> that was supplied upon the asynchronous command is returned and the <i>out_data</i> includes the data itself. The application must supply a large enough buffer to match any command that was issued on the <i>cmd_comp</i>, its size is given by the input <i>cmd_resp_len</i> parameter.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 

<dd> <pre>  RDMA device context to create the action on.
    </pre> </dd></dl>
<dl> 
<dt><i>cmd_comp</i></dt> 
<dd>The command completion object.</dd> 
<dt><i>cmd_resp</i></dt> 
<dd>The output data from the asynchronous command.</dd> 
<dt><i>cmd_resp_len</i></dt> 
<dd>The output buffer size to hold the response.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon success <i>mlx5dv_devx_create_cmd_comp</i> will return a new <i>struct mlx5dv_devx_cmd_comp</i> object, on error NULL will be returned and errno will be set.</p>
<p>Upon success <i>mlx5dv_devx_get_async_cmd_comp</i> will return 0, otherwise errno will be returned.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-mlx5dv_open_device/">mlx5dv_open_device</a>(3)</i>, <i><a href="/docs/linux/man/3-mlx5dv_devx_obj_create/">mlx5dv_devx_obj_create</a>(3)</i></p>
<p>#AUTHOR</p>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
