---
title: "efadv_query_mr(3)"
name: "efadv_query_mr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-efadv_query_mr/"
description: "efadv_query_mr – Query EFA specific Memory Region attributes"
---

<p>efadv_query_mr – Query EFA specific Memory Region attributes</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/efadv.h&gt;</b>
int efadv_query_mr(<b>struct</b> ibv_mr *ibvmr, <b>struct</b> efadv_mr_attr *attr, uint32_t inlen);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>efadv_query_mr()</b> queries device-specific Memory Region attributes.</p>
<p>Compatibility is handled using the comp_mask and inlen fields.</p>
<dl> 
 
<dd> <pre><b>struct</b> efadv_mr_attr {
    uint64_t comp_mask;
    uint16_t ic_id_validity;
    uint16_t recv_ic_id;
    uint16_t rdma_read_ic_id;
    uint16_t rdma_recv_ic_id;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>inlen</i></dt> 
<dd>In: Size of struct efadv_mr_attr.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Compatibility mask.</dd> 
<dt><i>ic_id_validity</i></dt> 
<dd>Validity mask of interconnect id fields:</dd>
</dl>
<p>EFADV_MR_ATTR_VALIDITY_RECV_IC_ID: recv_ic_id has a valid value. EFADV_MR_ATTR_VALIDITY_RDMA_READ_IC_ID: rdma_read_ic_id has a valid value. EFADV_MR_ATTR_VALIDITY_RDMA_RECV_IC_ID: rdma_recv_ic_id has a valid value.</p>
<dl> 
<dt><i>recv_ic_id</i></dt> 
<dd>Physical interconnect used by the device to reach the MR for receive operation.</dd> 
<dt><i>rdma_read_ic_id</i></dt> 
<dd>Physical interconnect used by the device to reach the MR for RDMA read operation.</dd> 
<dt><i>rdma_recv_ic_id</i></dt> 
<dd>Physical interconnect used by the device to reach the MR for RDMA write receive.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>efadv_query_mr()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-efadv/">efadv</a></b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt>•</dt> 
<dd>Compatibility mask (comp_mask) is an out field and currently has no values.</dd>
</dl> <h2>AUTHORS</h2>
<p>Michael Margolin <a href="mailto:mrgolin@amazon.com">mrgolin@amazon.com</a></p>
