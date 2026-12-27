---
title: "ibv_unimport_pd(3)"
name: "ibv_unimport_pd"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_unimport_pd/"
description: "ibv_import_pd – import a PD from a given ibv_context"
---

<p>ibv_import_pd – import a PD from a given ibv_context</p>
<p>ibv_unimport_pd - unimport a PD</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
<b>struct</b> ibv_pd *ibv_import_pd(<b>struct</b> ibv_context *context, uint32_t pd_handle);
void ibv_unimport_pd(<b>struct</b> ibv_pd *pd)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_import_pd()</b> returns a protection domain (PD) that is associated with the given <i>pd_handle</i> in the given <i>context</i>.</p>
<p>The input <i>pd_handle</i> value must be a valid kernel handle for a PD object in the given <i>context</i>. It can be achieved from the original PD by getting its ibv_pd-&gt;handle member value.</p>
<p>The returned <i>ibv_pd</i> can be used in all verbs that get a protection domain.</p>
<p><b>ibv_unimport_pd()</b> unimport the PD. Once the PD usage has been ended ibv_dealloc_pd() or ibv_unimport_pd() should be called. The first one will go to the kernel to destroy the object once the second one way cleanup what ever is needed/opposite of the import without calling the kernel.</p>
<p>This is the responsibility of the application to coordinate between all ibv_context(s) that use this PD. Once destroy is done no other process can touch the object except for unimport. All users of the context must collaborate to ensure this.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_import_pd()</b> returns a pointer to the allocated PD, or NULL if the request fails.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_alloc_pd/">ibv_alloc_pd</a></b>(3), <b><a href="/docs/linux/man/3-ibv_dealloc_pd/">ibv_dealloc_pd</a></b>(3),</p> <h2>AUTHOR</h2>
<p>Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>
