---
title: "ibv_unimport_mr(3)"
name: "ibv_unimport_mr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_unimport_mr/"
description: "ibv_import_mr – import an MR from a given ibv_pd"
---

<p>ibv_import_mr – import an MR from a given ibv_pd</p>
<p>ibv_unimport_mr - unimport an MR</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
<b>struct</b> ibv_mr *ibv_import_mr(<b>struct</b> ibv_pd *pd, uint32_t mr_handle);
void ibv_unimport_mr(<b>struct</b> ibv_mr *mr)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_import_mr()</b> returns a Memory region (MR) that is associated with the given <i>mr_handle</i> in the RDMA context that assosicated with the given <i>pd</i>.</p>
<p>The input <i>mr_handle</i> value must be a valid kernel handle for an MR object in the assosicated RDMA context. It can be achieved from the original MR by getting its ibv_mr-&gt;handle member value.</p>
<p><b>ibv_unimport_mr()</b> un import the MR. Once the MR usage has been ended ibv_dereg_mr() or ibv_unimport_mr() should be called. The first one will go to the kernel to destroy the object once the second one way cleanup what ever is needed/opposite of the import without calling the kernel.</p>
<p>This is the responsibility of the application to coordinate between all ibv_context(s) that use this MR. Once destroy is done no other process can touch the object except for unimport. All users of the context must collaborate to ensure this.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_import_mr()</b> returns a pointer to the allocated MR, or NULL if the request fails.</p> <h2>NOTES</h2>
<p>The <i>addr</i> field in the imported MR is not applicable, NULL value is expected.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_reg_mr/">ibv_reg_mr</a></b>(3), <b><a href="/docs/linux/man/3-ibv_reg_dm_mr/">ibv_reg_dm_mr</a></b>(3), <b>ibv_reg_mr_iova</b>(3), <b>ibv_reg_mr_iova2</b>(3), <b><a href="/docs/linux/man/3-ibv_dereg_mr/">ibv_dereg_mr</a></b>(3),</p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
