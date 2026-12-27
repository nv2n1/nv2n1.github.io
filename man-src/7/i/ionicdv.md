---
title: "ionicdv(7)"
name: "ionicdv"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ionicdv/"
description: "ionicdv – Direct verbs for ionic devices"
---

<p>ionicdv – Direct verbs for ionic devices</p>
<p>This provides low level access to ionic devices to perform direct operations, without general branching performed by libibverbs.</p> <h2>DESCRIPTION</h2>
<p>The libibverbs API is an abstract one. It is agnostic to any underlying provider specific implementation. While this abstraction has the advantage of user applications portability, it has a performance penalty. For some applications optimizing performance is more important than portability.</p>
<p>The ionic direct verbs API is intended for such applications. It exposes ionic specific low level operations, allowing the application to bypass the libibverbs API.</p>
<p>The direct include of ionic_dv.h together with linkage to the ionic library will allow usage of this new interface.</p> <h3>UDMA Pipelines</h3>
<p>Ionic devices expose multiple UDMA pipelines. Queues can be assigned to specific pipelines by setting a UDMA mask on the protection domain before creating queues. Use <b>ionic_dv_ctx_get_udma_count</b>(3) and <b>ionic_dv_ctx_get_udma_mask</b>(3) to query the available pipelines, and <b>ionic_dv_pd_set_udma_mask</b>(3) to restrict queue placement.</p> <h3>Controller Memory Bar (CMB)</h3>
<p>Send and receive queues can optionally be placed in the controller memory bar for lower latency doorbell operations. Express doorbell optimizations may also be enabled. Use <b>ionic_dv_pd_set_sqcmb</b>(3) and <b>ionic_dv_pd_set_rqcmb</b>(3) to configure CMB preferences on a protection domain before creating queues.</p> <h2>SEE ALSO</h2>
<p><b>ionic_dv_ctx_get_udma_count</b>(3), <b>ionic_dv_ctx_get_udma_mask</b>(3), <b>ionic_dv_pd_get_udma_mask</b>(3), <b>ionic_dv_pd_set_udma_mask</b>(3), <b>ionic_dv_pd_set_sqcmb</b>(3), <b>ionic_dv_pd_set_rqcmb</b>(3), <b>verbs</b>(7)</p> <h2>AUTHORS</h2>
<p>Advanced Micro Devices, Inc.</p>
