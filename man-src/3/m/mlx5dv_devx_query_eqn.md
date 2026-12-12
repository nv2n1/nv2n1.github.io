---

title: "mlx5dv_devx_query_eqn(3)"
name: "mlx5dv_devx_query_eqn"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_query_eqn/"
description: "mlx5dv_devx_query_eqn - Query EQN for a given vector id."
---

mlx5dv_devx_query_eqn - Query EQN for a given vector id. 

<h2>SYNOPSIS</h2>

<dl>
<dd> <pre><code>
#include &lt;infiniband/mlx5dv.h&gt;
int mlx5dv_devx_query_eqn(struct ibv_context *context, uint32_t vector,
                          uint32_t *eqn);
</code></pre></dd></dl>

<h2>DESCRIPTION</h2>

 

 Query EQN for a given input vector, the EQN is needed for other device commands over the DEVX interface. 

 The DEVX API enables direct access from the user space area to the mlx5 device driver, the EQN information is needed for few commands such as CQ creation.

<h2>ARGUMENTS</h2>

<dl>
<dt>context
</dt><dd> RDMA device context to work on.
</dd><dt>vector
</dt><dd> Completion vector number.
</dd><dt>eqn
</dt><dd> The device EQ number which relates to the given input vector.</dd></dl>

<h2>RETURN VALUE</h2>

 

 returns 0 on success, or the value of errno on failure (which indicates the failure reason).

<h2>SEE ALSO</h2>

 

 mlx5dv_open_device, mlx5dv_devx_obj_create 

 #AUTHOR 

 Yishai Hadas &lt;yishaih [at] mellanox.com&gt;
