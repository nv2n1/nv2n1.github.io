---
title: "efadv_create_qp_ex(3)"
name: "efadv_create_qp_ex"
section: "3"
letter: "e"
url: "/docs/linux/man/3-efadv_create_qp_ex/"
description: "efadv_create_qp_ex – Create EFA specific extended Queue Pair"
---

<p>efadv_create_qp_ex – Create EFA specific extended Queue Pair</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/efadv.h&gt;</b>
<b>struct</b> ibv_qp *efadv_create_qp_ex(<b>struct</b> ibv_context *ibvctx,
                  <b>struct</b> ibv_qp_init_attr_ex *attr_ex,
                  <b>struct</b> efadv_qp_init_attr *efa_attr,
                  uint32_t inlen);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>efadv_create_qp_ex()</b> creates device-specific extended Queue Pair.</p>
<p>The argument attr_ex is an ibv_qp_init_attr_ex struct, as defined in &lt;infiniband/verbs.h&gt;.</p>
<p>Use ibv_qp_to_qp_ex() to get the ibv_qp_ex for accessing the send ops iterator interface, when QP create attr IBV_QP_INIT_ATTR_SEND_OPS_FLAGS is used.</p>
<p>Scalable Reliable Datagram (SRD) transport provides reliable out-of-order delivery, transparently utilizing multiple network paths to reduce network tail latency. Its interface is similar to UD, in particular it supports message size up to MTU, with error handling extended to support reliable communication.</p>
<p>Compatibility is handled using the comp_mask and inlen fields.</p>
<dl> 
 
<dd> <pre><b>struct</b> efadv_qp_init_attr {
    uint64_t comp_mask;
    uint32_t driver_qp_type;
    uint16_t flags;
    uint8_t sl;
    uint8_t reserved;
    uint64_t wr_flags;
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>inlen</i></dt> 
<dd>In: Size of struct efadv_qp_init_attr.</dd> 
<dt><i>comp_mask</i></dt> 
<dd>Compatibility mask.</dd> 
<dt><i>driver_qp_type</i></dt> 
<dd>The type of QP to be created:</dd>
</dl>
<p>EFADV_QP_DRIVER_TYPE_SRD: Create an SRD QP.</p>
<dl> 
<dt><i>flags</i></dt> 

<dd> <pre>  A bitwise OR of the values described below.
    </pre> </dd></dl>
<p>EFADV_QP_FLAGS_UNSOLICITED_WRITE_RECV: Receive WRs will not be consumed for RDMA write with imm. EFADV_QP_FLAGS_INLINE_WRITE: QP supports RDMA write with inline operations.</p>
<dl> 
<dt><i>sl</i></dt> 
<dd>Service Level - 0 value implies default level.</dd> 
<dt><i>wr_flags</i></dt> 
<dd>A bitwise OR of the values described below. Controls which EFA-specific work request setter functions are available on the QP. Use <b>efadv_qp_from_ibv_qp_ex()</b> to get the efadv_qp for accessing the work request setter interface.</dd>
</dl>
<p>EFADV_WR_EX_WITH_PROCESSING_HINTS: Enable <b>efadv_wr_set_processing_hints()</b> on this QP.</p> <h2>RETURN VALUE</h2>
<p>efadv_create_qp_ex() returns a pointer to the created QP, or NULL if the request fails.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-efadv/">efadv</a></b>(7), <b><a href="/docs/linux/man/3-ibv_create_qp_ex/">ibv_create_qp_ex</a></b>(3)</p> <h2>AUTHORS</h2>
<p>Gal Pressman <a href="mailto:galpress@amazon.com">galpress@amazon.com</a> Daniel Kranzdorf <a href="mailto:dkkranzd@amazon.com">dkkranzd@amazon.com</a></p>
