---
title: "hnsdv_create_qp(3)"
name: "hnsdv_create_qp"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hnsdv_create_qp/"
description: "hnsdv_create_qp – creates a HNS specific queue pair (QP)"
---

<p>hnsdv_create_qp – creates a HNS specific queue pair (QP)</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/hnsdv.h&gt;</b>
<b>struct</b> ibv_qp *hnsdv_create_qp(<b>struct</b> ibv_context *context,
                               <b>struct</b> ibv_qp_init_attr_ex *qp_attr,
                               <b>struct</b> hnsdv_qp_init_attr *hns_attr);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>hnsdv_create_qp()</b> creates a HNS specific queue pair (QP) with specific driver properties.</p> <h2>ARGUMENTS</h2>
<p>Please see <i><a href="/docs/linux/man/3-ibv_create_qp_ex/">ibv_create_qp_ex</a>(3)</i> man page for <i>context</i> and <i>qp_attr</i>.</p> <h3>hns_attr</h3>
<dl> 
 
<dd> <pre><b>struct</b> hnsdv_qp_init_attr {
        uint64_t comp_mask;
        uint32_t create_flags;
        uint8_t congest_type;
        uint8_t reserved[3];
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>comp_mask</i></dt> 
<dd>Bitmask specifying what fields in the structure are valid:</dd>
<dd> <pre>HNSDV_QP_INIT_ATTR_MASK_QP_CONGEST_TYPE:
    Valid values in congest_type. Allow setting a congestion control algorithm for QP.
    </pre> </dd></dl>
<dl> 
<dt><i>create_flags</i></dt> 
<dd>Enable the QP of a feature.</dd> 
<dt><i>congest_type</i></dt> 
<dd>Type of congestion control algorithm:</dd>
</dl>
<p>HNSDV_QP_CREATE_ENABLE_DCQCN: Data Center Quantized Congestion Notification HNSDV_QP_CREATE_ENABLE_LDCP: Low Delay Control Protocol HNSDV_QP_CREATE_ENABLE_HC3: Huawei Converged Congestion Control HNSDV_QP_CREATE_ENABLE_DIP: Destination IP based Quantized Congestion Notification</p> <h2>RETURN VALUE</h2>
<p><b>hnsdv_create_qp()</b> returns a pointer to the created QP, on error NULL will be returned and errno will be set.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_create_qp_ex/">ibv_create_qp_ex</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Junxian Huang <a href="mailto:huangjunxian6@hisilicon.com">huangjunxian6@hisilicon.com</a></p>
