---
title: "mlx5dv_reserved_qpn_dealloc(3)"
name: "mlx5dv_reserved_qpn_dealloc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_reserved_qpn_dealloc/"
description: "mlx5dv_reserved_qpn_alloc – Allocate a reserved QP number from device"
---

<p>mlx5dv_reserved_qpn_alloc – Allocate a reserved QP number from device</p>
<p>mlx5dv_reserved_qpn_dealloc - Release the reserved QP number</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_reserved_qpn_alloc(<b>struct</b> ibv_context *ctx, uint32_t *qpn);
int mlx5dv_reserved_qpn_dealloc(<b>struct</b> ibv_context *ctx, uint32_t qpn);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>When work with RDMA_CM RDMA_TCP_PS + external QP support, a client node needs GUID level unique QP numbers to comply with the CM’s timewait logic.</p>
<p>If a real unique QP is not allocated, a device global QPN value is required and can be allocated via this interface.</p>
<p>The mlx5 DCI QP is such an example, which could connect to the remote DCT’s multiple times as long as the application provides unique QPN for each new RDMA_CM connection.</p>
<p>These 2 APIs provide the allocation/deallocation of a unique QP number from/to device. This qpn can be used with DC QPN in RDMA_CM connection establishment, which will comply with the CM timewait kernel logic.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ctx</i></dt> 
<dd>The device context to issue the action on.</dd> 
<dt><i>qpn</i></dt> 
<dd>The allocated QP number (for alloc API), or the QP number to be deallocated (for dealloc API).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>0 on success; EOPNOTSUPP if not supported, or other errno value on other failures.</p> <h2>AUTHOR</h2>
<p>Mark Zhang <a href="mailto:markzhang@nvidia.com">markzhang@nvidia.com</a></p>
<p>Alex Rosenbaum <a href="mailto:alexr@nvidia.com">alexr@nvidia.com</a></p>
