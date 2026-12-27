---
title: "ionic_dv_ctx_get_udma_mask(3)"
name: "ionic_dv_ctx_get_udma_mask"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ionic_dv_ctx_get_udma_mask/"
description: "ionic_dv_ctx_get_udma_mask – Get mask of UDMA pipeline IDs"
---

<p>ionic_dv_ctx_get_udma_mask – Get mask of UDMA pipeline IDs</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/ionic_dv.h&gt;</b>
uint8_t ionic_dv_ctx_get_udma_mask(<b>struct</b> ibv_context *ibctx);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ionic_dv_ctx_get_udma_mask()</b> returns a bitmask of all UDMA pipeline IDs available on the ionic device associated with <i>ibctx</i>. Each set bit represents an available pipeline.</p>
<p>The returned mask represents the full set of pipelines supported by the device. A protection domain’s UDMA mask (set via <b>ionic_dv_pd_set_udma_mask</b>(3)) must be a subset of this device mask.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ibctx</i></dt> 
<dd>The device context to query. Must be an ionic device context.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a bitmask of available UDMA pipeline IDs. Returns 0 if <i>ibctx</i> is not an ionic device context.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ionicdv/">ionicdv</a></b>(7), <b>ionic_dv_ctx_get_udma_count</b>(3), <b>ionic_dv_pd_get_udma_mask</b>(3), <b>ionic_dv_pd_set_udma_mask</b>(3)</p> <h2>AUTHORS</h2>
<p>Advanced Micro Devices, Inc.</p>
