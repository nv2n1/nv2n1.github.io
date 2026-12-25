---
title: "mlx5dv_init_obj(3)"
name: "mlx5dv_init_obj"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_init_obj/"
description: "mlx5dv_init_obj – Initialize mlx5 direct verbs object from ibv_xxx or mlx5dv_xxx structures"
---

<p>mlx5dv_init_obj – Initialize mlx5 direct verbs object from ibv_xxx or mlx5dv_xxx structures</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/mlx5dv.h&gt;
int mlx5dv_init_obj(struct mlx5dv_obj *obj, uint64_t obj_type);</code></pre><h2>DESCRIPTION</h2>
<p><b>mlx5dv_init_obj()</b> This function will initialize mlx5dv_xxx structs based on supplied type. The information for initialization is taken from ibv_xx or mlx5dv_xxx structs supplied as part of input.</p>
<p>Request information of CQ marks its owned by direct verbs for all consumer index related actions. The initialization type can be combination of several types together.</p>

<pre>struct mlx5dv_qp {
uint32_t                *dbrec;
struct {
void            *buf;
uint32_t        wqe_cnt;
uint32_t        stride;
} sq;
struct {
void            *buf;
uint32_t        wqe_cnt;
uint32_t        stride;
} rq;
struct {
void            *reg;
uint32_t        size;
} bf;
uint64_t                comp_mask;
off_t			uar_mmap_offset;
uint32_t		tirn;
uint32_t		tisn;
uint32_t		rqn;
uint32_t		sqn;
uint64_t 		tir_icm_address;
};
struct mlx5dv_cq {
void                    *buf;
uint32_t                *dbrec;
uint32_t                cqe_cnt;
uint32_t                cqe_size;
void                    *cq_uar;
uint32_t                cqn;
uint64_t                comp_mask;
};
struct mlx5dv_srq {
void                    *buf;
uint32_t                *dbrec;
uint32_t                stride;
uint32_t                head;
uint32_t                tail;
uint64_t                comp_mask;
uint32_t                srqn;
};
struct mlx5dv_rwq {
void            *buf;
uint32_t        *dbrec;
uint32_t        wqe_cnt;
uint32_t        stride;
uint64_t        comp_mask;
};
struct mlx5dv_dm {
void		*buf;
uint64_t	length;
uint64_t	comp_mask;
uint64_t	remote_va;
};
struct mlx5dv_ah {
struct mlx5_wqe_av    *av;
uint64_t              comp_mask;
};
struct mlx5dv_pd {
uint32_t              pdn;
uint64_t              comp_mask;
};
struct mlx5dv_devx {
uint32_t              handle; /* The kernel handle, can be used upon direct ioctl destroy */
};
struct mlx5dv_obj {
struct {
struct ibv_qp           *in;
struct mlx5dv_qp        *out;
} qp;
struct {
struct ibv_cq           *in;
struct mlx5dv_cq        *out;
} cq;
struct {
struct ibv_srq          *in;
struct mlx5dv_srq       *out;
} srq;
struct {
struct ibv_wq           *in;
struct mlx5dv_rwq       *out;
} rwq;
struct {
struct ibv_dm		*in;
struct mlx5dv_dm	*out;
} dm;
struct {
struct ibv_ah		*in;
struct mlx5dv_ah	*out;
} ah;
struct {
struct ibv_pd           *in;
struct mlx5dv_pd        *out;
} pd;
struct {
struct mlx5dv_devx_obj  *in;
struct mlx5dv_devx      *out;
} devx;
};
enum mlx5dv_obj_type {
MLX5DV_OBJ_QP   = 1 &lt;&lt; 0,
MLX5DV_OBJ_CQ   = 1 &lt;&lt; 1,
MLX5DV_OBJ_SRQ  = 1 &lt;&lt; 2,
MLX5DV_OBJ_RWQ  = 1 &lt;&lt; 3,
MLX5DV_OBJ_DM   = 1 &lt;&lt; 4,
MLX5DV_OBJ_AH   = 1 &lt;&lt; 5,
MLX5DV_OBJ_PD   = 1 &lt;&lt; 6,
MLX5DV_OBJ_DEVX = 1 &lt;&lt; 7,
};</pre> <h2>RETURN VALUE</h2>
<p>0 on success or the value of errno on failure (which indicates the failure reason).</p> <h2>NOTES</h2><p> * The information if doorbell is blueflame is based on mlx5dv_qp-&gt;bf-&gt;size, in case of 0 it's not a BF. <br/> * Compatibility masks (comp_mask) are in/out fields.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-mlx5dv/">mlx5dv</a></b>(7)</p> <h2>AUTHORS</h2>
<dl> 
<dt>Leon Romanovsky &lt;leonro@mellanox.com&gt;</dt> 

</dl>
