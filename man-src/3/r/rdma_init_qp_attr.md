---
title: "rdma_init_qp_attr(3)"
name: "rdma_init_qp_attr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_init_qp_attr/"
description: "rdma_init_qp_attr – Returns qp attributes of an rdma_cm_id."
---

<p>rdma_init_qp_attr – Returns qp attributes of an rdma_cm_id.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;rdma/rdma_cma.h&gt;</b>
int rdma_init_qp_attr(<b>struct</b> rdma_cm_id *id,
               <b>struct</b> ibv_qp_attr *qp_attr,
               int *qp_attr_mask);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>rdma_init_qp_attr()</b> returns qp attributes of an rdma_cm_id.</p>
<p>Information about qp attributes and qp attributes mask is returned through the <i>qp_attr</i> and <i>qp_attr_mask</i> parameters.</p>
<p>For details on the qp_attr structure, see ibv_modify_qp.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>id</i></dt> 
<dd>RDMA identifier.</dd> 
<dt><i>qp_attr</i></dt> 
<dd>A reference to a qp attributes struct containing response information.</dd> 
<dt><i>qp_attr_mask</i></dt> 
<dd>A reference to a qp attributes mask containing response information.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>rdma_init_qp_attr()</b> returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a></b>(7), <b><a href="/docs/linux/man/3-ibv_modify_qp/">ibv_modify_qp</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Danit Goldberg <a href="mailto:danitg@mellanox.com">danitg@mellanox.com</a></p>
