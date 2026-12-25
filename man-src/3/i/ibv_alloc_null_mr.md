---

title: "ibv_alloc_null_mr(3)"
name: "ibv_alloc_null_mr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_alloc_null_mr/"
description: "ibv_alloc_null_mr – allocate a null memory region (MR)"
---

<p>ibv_alloc_null_mr – allocate a null memory region (MR)</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
<b>struct</b> ibv_mr *ibv_alloc_null_mr(<b>struct</b> ibv_pd *pd);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_alloc_null_mr()</b> allocates a null memory region (MR) that is associated with the protection domain <i>pd</i>.</p>
<p>A null MR discards all data written to it, and always returns 0 on read. It has the maximum length and only the lkey is valid, the MR is not exposed as an rkey.</p>
<p>A device should implement the null MR in a way that bypasses PCI transfers, internally discarding or sourcing 0 data. This provides a way to avoid PCI bus transfers by using a scatter/gather list in commands if applications do not intend to access the data, or need data to be 0 filled.</p>
<p>Specifically upon <b>ibv_post_send()</b> the device skips PCI read cycles and upon <b>ibv_post_recv()</b> the device skips PCI write cycles which finally improves performance.</p>
<p><b>ibv_dereg_mr()</b> deregisters the MR. The use of ibv_rereg_mr() or ibv_bind_mw() with this MR is invalid.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_alloc_null_mr()</b> returns a pointer to the allocated MR, or NULL if the request fails.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_reg_mr/">ibv_reg_mr</a></b>(3), <b><a href="/docs/linux/man/3-ibv_dereg_mr/">ibv_dereg_mr</a></b>(3),</p> <h2>AUTHOR</h2>
<p>Yonatan Cohen <a href="mailto:yonatanc@mellanox.com">yonatanc@mellanox.com</a></p>
