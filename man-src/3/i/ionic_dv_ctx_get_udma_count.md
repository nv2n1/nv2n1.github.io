---
title: "ionic_dv_ctx_get_udma_count(3)"
name: "ionic_dv_ctx_get_udma_count"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ionic_dv_ctx_get_udma_count/"
description: "ionic_dv_ctx_get_udma_count – Get number of UDMA pipelines"
---

<p>ionic_dv_ctx_get_udma_count – Get number of UDMA pipelines</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/ionic_dv.h&gt;</b>
uint8_t ionic_dv_ctx_get_udma_count(<b>struct</b> ibv_context *ibctx);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ionic_dv_ctx_get_udma_count()</b> returns the number of UDMA pipelines available on the ionic device associated with <i>ibctx</i>.</p>
<p>UDMA pipelines are independent data paths through the device. Queues can be assigned to specific pipelines using <b>ionic_dv_pd_set_udma_mask</b>(3) on a protection domain before creating the queues.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ibctx</i></dt> 
<dd>The device context to query. Must be an ionic device context.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of UDMA pipelines available on the device. Returns 0 if <i>ibctx</i> is not an ionic device context.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ionicdv/">ionicdv</a></b>(7), <b>ionic_dv_ctx_get_udma_mask</b>(3), <b>ionic_dv_pd_get_udma_mask</b>(3), <b>ionic_dv_pd_set_udma_mask</b>(3)</p> <h2>AUTHORS</h2>
<p>Advanced Micro Devices, Inc.</p>
