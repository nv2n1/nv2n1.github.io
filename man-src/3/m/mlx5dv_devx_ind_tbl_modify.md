---

title: "mlx5dv_devx_ind_tbl_modify(3)"
name: "mlx5dv_devx_ind_tbl_modify"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_devx_ind_tbl_modify/"
description: "mlx5dv_devx_qp_modify – Modifies a verbs QP via DEVX"
---

<p>mlx5dv_devx_qp_modify – Modifies a verbs QP via DEVX</p>
<p>mlx5dv_devx_qp_query - Queries a verbs QP via DEVX</p>
<p>mlx5dv_devx_cq_modify - Modifies a verbs CQ via DEVX</p>
<p>mlx5dv_devx_cq_query - Queries a verbs CQ via DEVX</p>
<p>mlx5dv_devx_srq_modify - Modifies a verbs SRQ via DEVX</p>
<p>mlx5dv_devx_srq_query - Queries a verbs SRQ via DEVX</p>
<p>mlx5dv_devx_wq_modify - Modifies a verbs WQ via DEVX</p>
<p>mlx5dv_devx_wq_query - Queries a verbs WQ via DEVX</p>
<p>mlx5dv_devx_ind_tbl_modify - Modifies a verbs indirection table via DEVX</p>
<p>mlx5dv_devx_ind_tbl_query - Queries a verbs indirection table via DEVX</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_devx_qp_modify(<b>struct</b> ibv_qp *qp, const void *in, size_t inlen,
                          void *out, size_t outlen);
int mlx5dv_devx_qp_query(<b>struct</b> ibv_qp *qp, const void *in, size_t inlen,
                         void *out, size_t outlen);
int mlx5dv_devx_cq_modify(<b>struct</b> ibv_cq *cq, const void *in, size_t inlen,
                          void *out, size_t outlen);
int mlx5dv_devx_cq_query(<b>struct</b> ibv_cq *cq, const void *in, size_t inlen,
                         void *out, size_t outlen);
int mlx5dv_devx_srq_modify(<b>struct</b> ibv_srq *srq, const void *in, size_t inlen,
                           void *out, size_t outlen);
int mlx5dv_devx_srq_query(<b>struct</b> ibv_srq *srq, const void *in, size_t inlen,
                          void *out, size_t outlen);
int mlx5dv_devx_wq_modify(<b>struct</b> ibv_wq *wq, const void *in, size_t inlen,
                          void *out, size_t outlen);
int mlx5dv_devx_wq_query(<b>struct</b> ibv_wq *wq, const void *in, size_t inlen,
                         void *out, size_t outlen);
int mlx5dv_devx_ind_tbl_modify(<b>struct</b> ibv_rwq_ind_table *ind_tbl,
                               const void *in, size_t inlen,
                               void *out, size_t outlen);
int mlx5dv_devx_ind_tbl_query(<b>struct</b> ibv_rwq_ind_table *ind_tbl,
                              const void *in, size_t inlen,
                              void *out, size_t outlen);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Modify / query a verb object over the DEVX interface.</p>
<p>The DEVX API enables direct access from the user space area to the mlx5 device driver by using the KABI mechanism. The main purpose is to make the user space driver as independent as possible from the kernel so that future device functionality and commands can be activated with minimal to none kernel changes.</p>
<p>The above APIs enables modifying/querying a verb object via the DEVX interface. This enables interoperability between verbs and DEVX. As such an application can use the create method from verbs (e.g. ibv_create_qp) and modify and query the created object via DEVX (e.g. mlx5dv_devx_qp_modify).</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>qp/cq/wq/srq/ind_tbl</i></dt> 
<dd>The ibv_xxx object to issue the action on.</dd> 
<dt><i>in</i></dt> 
<dd>A buffer which contains the command’s input data provided in a device specification format.</dd> 
<dt><i>inlen</i></dt> 
<dd>The size of <i>in</i> buffer in bytes.</dd> 
<dt><i>out</i></dt> 
<dd>A buffer which contains the command’s output data according to the device specification format.</dd> 
<dt><i>outlen</i></dt> 
<dd>The size of <i>out</i> buffer in bytes.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon success 0 is returned or the value of errno on a failure.</p>
<p>If the error value is EREMOTEIO, outbox.status outbox.syndrome will contain the command failure details.</p> <h2>SEE ALSO</h2>
<p><b>mlx5dv_open_device</b>, <b>mlx5dv_devx_obj_create</b></p>
<p>#AUTHOR</p>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
