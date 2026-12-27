---
title: "efadv_query_device(3)"
name: "efadv_query_device"
section: "3"
letter: "e"
url: "/docs/linux/man/3-efadv_query_device/"
description: "efadv_query_device – Query device capabilities"
---

<p>efadv_query_device – Query device capabilities</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/efadv.h&gt;</b>
int efadv_query_device(<b>struct</b> ibv_context *ibvctx,
               <b>struct</b> efadv_device_attr *attr,
               uint32_t inlen);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>efadv_query_device()</b> Queries EFA device specific attributes.</p>
<p>Compatibility is handled using the comp_mask and inlen fields.</p>
<dl> 
 
<dd> <pre><b>struct</b> efadv_device_attr {
    uint64_t comp_mask;
    uint32_t max_sq_wr;
    uint32_t max_rq_wr;
    uint16_t max_sq_sge;
    uint16_t max_rq_sge;
    uint16_t inline_buf_size;
    uint16_t inline_buf_size_ex;
    uint32_t device_caps;
    uint32_t max_rdma_size;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>inlen</i></dt> 
<dd>In: Size of struct efadv_device_attr.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Compatibility mask.</dd> 
<dt><i>max_sq_wr</i></dt> 
<dd>Maximum Send Queue (SQ) Work Requests (WRs).</dd> 
<dt><i>max_rq_wr</i></dt> 
<dd>Maximum Receive Queue (RQ) Work Requests (WRs).</dd> 
<dt><i>max_sq_sge</i></dt> 
<dd>Maximum Send Queue (SQ) Scatter Gather Elements (SGEs).</dd> 
<dt><i>max_rq_sge</i></dt> 
<dd>Maximum Receive Queue (RQ) Scatter Gather Elements (SGEs).</dd> 
<dt><i>inline_buf_size</i></dt> 
<dd>Maximum inline buffer size (deprecated by inline_buf_size_ex).</dd> 
<dt><i>inline_buf_size_ex</i></dt> 
<dd>Maximum inline buffer size.</dd> 
<dt><i>device_caps</i></dt> 
<dd>Bitmask of device capabilities:</dd>
</dl>
<p>EFADV_DEVICE_ATTR_CAPS_RDMA_READ: RDMA read is supported. EFADV_DEVICE_ATTR_CAPS_RNR_RETRY: RNR retry is supported for SRD QPs. EFADV_DEVICE_ATTR_CAPS_CQ_WITH_SGID: Reading source address (SGID) from receive completion descriptors is supported. Valid only for unknown AH. EFADV_DEVICE_ATTR_CAPS_RDMA_WRITE: RDMA write is supported EFADV_DEVICE_ATTR_CAPS_UNSOLICITED_WRITE_RECV: Indicates the device has support for creating QPs that can receive unsolicited RDMA write with immediate. RQ with this feature enabled will not consume any work requests in order to receive RDMA write with immediate and a WC generated for such receive will be marked as unsolicited. EFADV_DEVICE_ATTR_CAPS_CQ_WITH_EXT_MEM_DMABUF: Indicates that creating CQs with external memory buffers by passing dmabuf is supported.</p>
<dl> 
<dt><i>max_rdma_size</i></dt> 
<dd>Maximum RDMA transfer size in bytes.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>efadv_query_device()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-efadv/">efadv</a></b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt>•</dt> 
<dd>Compatibility mask (comp_mask) is an out field and currently has no values.</dd>
</dl> <h2>AUTHORS</h2>
<p>Gal Pressman <a href="mailto:galpress@amazon.com">galpress@amazon.com</a></p>
