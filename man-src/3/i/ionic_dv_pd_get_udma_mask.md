---
title: "ionic_dv_pd_get_udma_mask(3)"
name: "ionic_dv_pd_get_udma_mask"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ionic_dv_pd_get_udma_mask/"
description: "ionic_dv_pd_get_udma_mask – Get UDMA pipeline mask of a protection domain"
---

<p>ionic_dv_pd_get_udma_mask – Get UDMA pipeline mask of a protection domain</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/ionic_dv.h&gt;</b>
uint8_t ionic_dv_pd_get_udma_mask(<b>struct</b> ibv_pd *ibpd);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ionic_dv_pd_get_udma_mask()</b> returns the current UDMA pipeline mask associated with the protection domain or parent domain <i>ibpd</i>.</p>
<p>The returned mask indicates which UDMA pipelines are enabled for queues created under this protection domain. It may have been set by a prior call to <b>ionic_dv_pd_set_udma_mask</b>(3), or it may be the default mask inherited from the device context.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ibpd</i></dt> 
<dd>The protection domain or parent domain to query. Must be an ionic protection domain.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the UDMA pipeline mask of the protection domain. Returns 0 if <i>ibpd</i> is not an ionic protection domain.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ionicdv/">ionicdv</a></b>(7), <b>ionic_dv_pd_set_udma_mask</b>(3), <b>ionic_dv_ctx_get_udma_mask</b>(3), <b>ionic_dv_ctx_get_udma_count</b>(3)</p> <h2>AUTHORS</h2>
<p>Advanced Micro Devices, Inc.</p>
