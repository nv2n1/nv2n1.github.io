---
title: "rdma_set_local_ece(3)"
name: "rdma_set_local_ece"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_set_local_ece/"
description: "rdma_set_local_ece – Set local ECE paraemters to be used for REQ/REP communication."
---

<p>rdma_set_local_ece – Set local ECE paraemters to be used for REQ/REP communication.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;rdma/rdma_cma.h&gt;</b>
int rdma_set_local_ece(<b>struct</b> rdma_cm_id *id, <b>struct</b> ibv_ece *ece);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>rdma_set_local_ece()</b> set local ECE parameters.</p>
<p>This function is suppose to be used by the users of external QPs. The call needs to be performed before replying to the peer and needed to configure RDMA_CM with desired ECE options.</p>
<p>Being used by external QP and RDMA_CM doesn’t manage that QP, the peer needs to call to libibverbs API by itself.</p>
<p>Usual flow for the passive side will be:</p>
<ul> <li>ibv_create_qp() &lt;- create data QP.</li> <li>ece = ibv_query_ece() &lt;- get ECE from libibvers provider.</li> <li>rdma_set_local_ece(ece) &lt;- set desired ECE options.</li> <li>rdma_connect() &lt;- send connection request</li> <li>ece = rdma_get_remote_ece() &lt;- get ECE options from remote peer</li> <li>ibv_set_ece(ece) &lt;- set local ECE options with data received from the peer.</li> <li>ibv_modify_qp() &lt;- enable data QP.</li> <li>rdma_accept()/rdma_establish()/rdma_reject_ece()</li>
</ul> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>id</i></dt> 
<dd>RDMA communication identifier.</dd> 
<dt>*ece</dt> 
<dd>ECE parameters.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>rdma_set_local_ece()</b> returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a></b>(7), rdma_get_remote_ece(3)</p> <h2>AUTHOR</h2>
<p>Leon Romanovsky <a href="mailto:leonro@mellanox.com">leonro@mellanox.com</a></p>
