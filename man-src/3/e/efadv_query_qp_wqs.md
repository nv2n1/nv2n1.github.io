---
title: "efadv_query_qp_wqs(3)"
name: "efadv_query_qp_wqs"
section: "3"
letter: "e"
url: "/docs/linux/man/3-efadv_query_qp_wqs/"
description: "efadv_query_qp_wqs – Query EFA specific Queue Pair work queue attributes"
---

<p>efadv_query_qp_wqs – Query EFA specific Queue Pair work queue attributes</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/efadv.h&gt;</b>
int efadv_query_qp_wqs(<b>struct</b> ibv_qp *ibvqp, <b>struct</b> efadv_wq_attr *sq_attr,
                       <b>struct</b> efadv_wq_attr *rq_attr, uint32_t inlen);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>efadv_query_qp_wqs()</b> queries device-specific Queue Pair work queue attributes.</p>
<p>Compatibility is handled using the comp_mask and inlen fields.</p>
<dl> 
 
<dd> <pre><b>struct</b> efadv_wq_attr {
    uint64_t comp_mask;
    uint8_t *buffer;
    uint32_t entry_size;
    uint32_t num_entries;
    uint32_t *doorbell;
    uint32_t max_batch;
    uint8_t reserved[4];
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>inlen</i></dt> 
<dd>In: Size of struct efadv_wq_attr.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Compatibility mask.</dd> 
<dt><i>buffer</i></dt> 
<dd>Queue buffer.</dd> 
<dt><i>entry_size</i></dt> 
<dd>Size of each entry in the queue.</dd> 
<dt><i>num_entries</i></dt> 
<dd>Maximal number of entries in the queue.</dd> 
<dt><i>doorbell</i></dt> 
<dd>Queue doorbell.</dd> 
<dt><i>max_batch</i></dt> 
<dd>Maximum batch size for queue submissions.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>efadv_query_qp_wqs()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-efadv/">efadv</a></b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt>•</dt> 
<dd>Compatibility mask (comp_mask) is an out field and currently has no values.</dd>
</dl> <h2>AUTHORS</h2>
<p>Michael Margolin <a href="mailto:mrgolin@amazon.com">mrgolin@amazon.com</a></p>
