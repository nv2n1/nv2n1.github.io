---
title: "rdma_establish(3)"
name: "rdma_establish"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_establish/"
description: "rdma_establish – Complete an active connection request."
---

<p>rdma_establish – Complete an active connection request.</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;rdma/rdma_cma.h&gt;</b>
int rdma_establish(<b>struct</b> rdma_cm_id *id);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>rdma_establish()</b> Acknowledge an incoming connection response event and complete the connection establishment.</p>
<p>Notes:</p>
<p>If a QP has not been created on the rdma_cm_id, this function should be called by the active side to complete the connection,</p>
<p>after getting connect response event.</p>
<p>This will trigger a connection established event on the passive side.</p>
<p>This function should not be used on an rdma_cm_id on which a QP has been created.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>id</i></dt> 
<dd>RDMA identifier.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>rdma_establish()</b> returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-rdma_connect/">rdma_connect</a></b>(3), <b><a href="/docs/linux/man/3-rdma_disconnect/">rdma_disconnect</a></b>(3) <b><a href="/docs/linux/man/3-rdma_get_cm_event/">rdma_get_cm_event</a></b>(3)</p> <h2>AUTHORS</h2>
<p>Danit Goldberg <a href="mailto:danitg@mellanox.com">danitg@mellanox.com</a></p>
<p>Yossi Itigin <a href="mailto:yosefe@mellanox.com">yosefe@mellanox.com</a></p>
