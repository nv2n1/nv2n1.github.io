---
title: "rdma_get_remote_ece(3)"
name: "rdma_get_remote_ece"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_get_remote_ece/"
description: "rdma_get_remote_ece – Get remote ECE paraemters as received from the peer."
---

<p>rdma_get_remote_ece – Get remote ECE paraemters as received from the peer.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;rdma/rdma_cma.h&gt;</b>
int rdma_get_remote_ece(<b>struct</b> rdma_cm_id *id, <b>struct</b> ibv_ece *ece);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>rdma_get_remote_ece()</b> get ECE parameters as were received from the communication peer.</p>
<p>This function is suppose to be used by the users of external QPs. The call needs to be performed before replying to the peer and needed to allow for the passive side to know ECE options of other side.</p>
<p>Being used by external QP and RDMA_CM doesn’t manage that QP, the peer needs to call to libibverbs API by itself.</p>
<p>Usual flow for the passive side will be:</p>
<ul> <li>ibv_create_qp() &lt;- create data QP.</li> <li>ece = rdma_get_remote_ece() &lt;- get ECE options from remote peer</li> <li>ibv_set_ece(ece) &lt;- set local ECE options with data received from the peer.</li> <li>ibv_modify_qp() &lt;- enable data QP.</li> <li>rdma_set_local_ece(ece) &lt;- set desired ECE options after respective libibverbs provider masked unsupported options.</li> <li>rdma_accept()/rdma_establish()/rdma_reject_ece()</li>
</ul> <h2>ARGUMENTS</h2>
<dl> 
<dt>*id</dt> 
<dd>RDMA communication identifier.</dd> 
<dt>*ece</dt> 
<dd>ECE struct to be filled.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>rdma_get_remote_ece()</b> returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a></b>(7), rdma_set_local_ece(3)</p> <h2>AUTHOR</h2>
<p>Leon Romanovsky <a href="mailto:leonro@mellanox.com">leonro@mellanox.com</a></p>
