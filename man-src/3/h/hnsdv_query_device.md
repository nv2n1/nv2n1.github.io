---
title: "hnsdv_query_device(3)"
name: "hnsdv_query_device"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hnsdv_query_device/"
description: "hnsdv_query_device – Query hns device specific attributes"
---

<p>hnsdv_query_device – Query hns device specific attributes</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/hnsdv.h&gt;</b>
int hnsdv_query_device(<b>struct</b> ibv_context *context,
                       <b>struct</b> hnsdv_context *attrs_out);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>hnsdv_query_device()</b> Queries hns device specific attributes.</p> <h2>ARGUMENTS</h2>
<p>Please see <i><a href="/docs/linux/man/3-ibv_query_device/">ibv_query_device</a>(3)</i> man page for <i>context</i>.</p> <h3>attrs_out</h3>
<dl> 
 
<dd> <pre><b>struct</b> hnsdv_context {
        uint64_t comp_mask;
        uint64_t flags;
        uint8_t congest_type;
        uint8_t reserved[7];
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>comp_mask</i></dt> 
<dd>Bitmask specifying what fields in the structure are valid:</dd>
</dl>
<p>HNSDV_CONTEXT_MASK_CONGEST_TYPE: Congestion control algorithm is supported.</p>
<dl> 
<dt><i>congest_type</i></dt> 
<dd>Bitmask of supported congestion control algorithms.</dd>
</dl>
<p>HNSDV_QP_CREATE_ENABLE_DCQCN: Data Center Quantized Congestion Notification HNSDV_QP_CREATE_ENABLE_LDCP: Low Delay Control Protocol HNSDV_QP_CREATE_ENABLE_HC3: Huawei Converged Congestion Control HNSDV_QP_CREATE_ENABLE_DIP: Destination IP based Quantized Congestion Notification</p> <h2>RETURN VALUE</h2>
<p><b>hnsdv_query_device()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_query_device/">ibv_query_device</a></b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt>•</dt> 
<dd><i>flags</i> is an out field and currently has no values.</dd>
</dl> <h2>AUTHORS</h2>
<p>Junxian Huang <a href="mailto:huangjunxian6@hisilicon.com">huangjunxian6@hisilicon.com</a></p>
