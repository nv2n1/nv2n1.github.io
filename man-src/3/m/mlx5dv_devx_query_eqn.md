---

title: "mlx5dv_devx_query_eqn(3)"
name: "mlx5dv_devx_query_eqn"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_query_eqn/"
description: "mlx5dv_devx_query_eqn – Query EQN for a given vector id."
---

<p>mlx5dv_devx_query_eqn – Query EQN for a given vector id.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_devx_query_eqn(<b>struct</b> ibv_context *context, uint32_t vector,
                          uint32_t *eqn);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Query EQN for a given input vector, the EQN is needed for other device commands over the DEVX interface.</p>
<p>The DEVX API enables direct access from the user space area to the mlx5 device driver, the EQN information is needed for few commands such as CQ creation.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>RDMA device context to work on.</dd> 
<dt><i>vector</i></dt> 
<dd>Completion vector number.</dd> 
<dt><i>eqn</i></dt> 
<dd>The device EQ number which relates to the given input vector.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_open_device</b>, <b>mlx5dv_devx_obj_create</b></p>
<p>#AUTHOR</p>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
