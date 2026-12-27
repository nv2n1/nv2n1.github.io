---
title: "efadv_query_cq(3)"
name: "efadv_query_cq"
section: "3"
letter: "e"
url: "/docs/linux/man/3-efadv_query_cq/"
description: "efadv_query_cq – Query EFA specific Completion Queue attributes"
---

<p>efadv_query_cq – Query EFA specific Completion Queue attributes</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/efadv.h&gt;</b>
int efadv_query_cq(<b>struct</b> ibv_cq *ibvcq, <b>struct</b> efadv_cq_attr *attr,
                   uint32_t inlen);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>efadv_query_cq()</b> queries device-specific Completion Queue attributes.</p>
<p>Compatibility is handled using the comp_mask and inlen fields.</p>
<dl> 
 
<dd> <pre><b>struct</b> efadv_cq_attr {
    uint64_t comp_mask;
    uint8_t *buffer;
    uint32_t entry_size;
    uint32_t num_entries;
    uint32_t *doorbell;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>inlen</i></dt> 
<dd>In: Size of struct efadv_cq_attr.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Compatibility mask.</dd> 
<dt><i>buffer</i></dt> 
<dd>Completion queue buffer.</dd> 
<dt><i>entry_size</i></dt> 
<dd>Size of each completion queue entry.</dd> 
<dt><i>num_entries</i></dt> 
<dd>Maximal number of entries in the completion queue.</dd> 
<dt><i>doorbell</i></dt> 
<dd>Reverse doorbell used to update the device of polled entries and to request notifications. NULL when not in use for this Completion Queue.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>efadv_query_cq()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-efadv/">efadv</a></b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt>•</dt> 
<dd>Compatibility mask (comp_mask) is an out field and currently has no values.</dd>
</dl> <h2>AUTHORS</h2>
<p>Michael Margolin <a href="mailto:mrgolin@amazon.com">mrgolin@amazon.com</a></p>
