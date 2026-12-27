---
title: "ibv_unimport_dm(3)"
name: "ibv_unimport_dm"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_unimport_dm/"
description: "ibv_import_dm – import an DM from a given ibv_context"
---

<p>ibv_import_dm – import an DM from a given ibv_context</p>
<p>ibv_unimport_dm - unimport an DM</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
<b>struct</b> ibv_dm *ibv_import_dm(<b>struct</b> ibv_context *context, uint32_t dm_handle);
void ibv_unimport_dm(<b>struct</b> ibv_dm *dm)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_import_dm()</b> returns a Device memory (DM) that is associated with the given <i>dm_handle</i> in the RDMA context.</p>
<p>The input <i>dm_handle</i> value must be a valid kernel handle for an DM object in the assosicated RDMA context. It can be achieved from the original DM by getting its ibv_dm-&gt;handle member value.</p>
<p><b>ibv_unimport_dm()</b> un import the DM. Once the DM usage has been ended ibv_free_dm() or ibv_unimport_dm() should be called. The first one will go to the kernel to destroy the object once the second one way cleanup what ever is needed/opposite of the import without calling the kernel.</p>
<p>This is the responsibility of the application to coordinate between all ibv_context(s) that use this DM. Once destroy is done no other process can touch the object except for unimport. All users of the context must collaborate to ensure this.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_import_dm()</b> returns a pointer to the allocated DM, or NULL if the request fails and errno is set.</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_alloc_dm/">ibv_alloc_dm</a></b>(3), <b><a href="/docs/linux/man/3-ibv_free_dm/">ibv_free_dm</a></b>(3),</p> <h2>AUTHOR</h2>
<p>Maor Gottlieb <a href="mailto:maorg@nvidia.com">maorg@nvidia.com</a></p>
