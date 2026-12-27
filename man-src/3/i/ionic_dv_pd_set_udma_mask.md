---
title: "ionic_dv_pd_set_udma_mask(3)"
name: "ionic_dv_pd_set_udma_mask"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ionic_dv_pd_set_udma_mask/"
description: "ionic_dv_pd_set_udma_mask – Restrict UDMA pipeline IDs of a protection domain"
---

<p>ionic_dv_pd_set_udma_mask – Restrict UDMA pipeline IDs of a protection domain</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/ionic_dv.h&gt;</b>
int ionic_dv_pd_set_udma_mask(<b>struct</b> ibv_pd *ibpd, uint8_t udma_mask);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ionic_dv_pd_set_udma_mask()</b> restricts the UDMA pipelines available for queues created under the protection domain or parent domain <i>ibpd</i>. Queues created after this call will be assigned to one of the pipelines enabled by <i>udma_mask</i>.</p>
<p>The <i>udma_mask</i> must be a subset of the device’s available UDMA pipelines, as returned by <b>ionic_dv_ctx_get_udma_mask</b>(3).</p>
<p>Changing the UDMA mask of a protection domain has no effect on previously created queues.</p>
<p>The recommended usage pattern is:</p>
<dl> 
<dt>1.</dt> 
<dd>Create a protection domain with <b><a href="/docs/linux/man/3-ibv_alloc_pd/">ibv_alloc_pd</a></b>(3).</dd> 
<dt>2.</dt> 
<dd>Create parent domains of that PD for each desired UDMA mask using <b><a href="/docs/linux/man/3-ibv_alloc_parent_domain/">ibv_alloc_parent_domain</a></b>(3).</dd> 
<dt>3.</dt> 
<dd>Set the desired UDMA mask on each parent domain with this function.</dd> 
<dt>4.</dt> 
<dd>Create queues associated with the parent domain that has the desired UDMA mask.</dd>
</dl>
<p>An alternative usage is to create a single PD and change its UDMA mask before creating each queue.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ibpd</i></dt> 
<dd>The protection domain or parent domain to modify. Must be an ionic protection domain.</dd> 
<dt><i>udma_mask</i></dt> 
<dd>A bitmask of UDMA pipeline IDs to enable. Must be a subset of the mask returned by <b>ionic_dv_ctx_get_udma_mask</b>(3).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or a positive errno value on failure:</p>
<dl> 
<dt><i>EPERM</i></dt> 
<dd><i>ibpd</i> is not an ionic protection domain.</dd> 
<dt><i>EINVAL</i></dt> 
<dd><i>udma_mask</i> contains bits not present in the device’s UDMA mask.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ionicdv/">ionicdv</a></b>(7), <b>ionic_dv_pd_get_udma_mask</b>(3), <b>ionic_dv_ctx_get_udma_mask</b>(3), <b>ionic_dv_ctx_get_udma_count</b>(3), <b><a href="/docs/linux/man/3-ibv_alloc_pd/">ibv_alloc_pd</a></b>(3), <b><a href="/docs/linux/man/3-ibv_alloc_parent_domain/">ibv_alloc_parent_domain</a></b>(3)</p> <h2>AUTHORS</h2>
<p>Advanced Micro Devices, Inc.</p>
