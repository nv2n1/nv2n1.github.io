---
title: "efadv_wr_set_processing_hints(3)"
name: "efadv_wr_set_processing_hints"
section: "3"
letter: "e"
url: "/docs/linux/man/3-efadv_wr_set_processing_hints/"
description: "efadv_wr_set_processing_hints – Set processing hints on the current work request"
---

<p>efadv_wr_set_processing_hints – Set processing hints on the current work request</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/efadv.h&gt;</b>
static <b>inline</b> void efadv_wr_set_processing_hints(
    <b>struct</b> efadv_qp *efadv_qp,
    uint32_t hints);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>efadv_wr_set_processing_hints()</b> sets processing hints on the current work request being built. Hints allow the application to communicate intended usage patterns to the device, which may use them to optimize processing.</p>
<p>This function is a work request setter and must be called after the work request opcode function (e.g. <b>ibv_wr_send()</b>) and before <b>ibv_wr_complete()</b> or the next work request opcode call.</p>
<p>Use <b>efadv_qp_from_ibv_qp_ex()</b> to get the efadv_qp for accessing this interface.</p>
<p>The QP must be created with <b>EFADV_WR_EX_WITH_PROCESSING_HINTS</b> set in <i>efadv_qp_init_attr.wr_flags</i> to use this function.</p>
<p>The <i>hints</i> argument is a bitmask of <b>efadv_wr_processing_hint</b> values:</p>
<dl> 
 
<dd> <pre><b>enum</b> efadv_wr_processing_hint {
    EFADV_WR_PROCESSING_HINT_BURST_PPS_SENSITIVE = 1 &lt;&lt; 0,
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>EFADV_WR_PROCESSING_HINT_BURST_PPS_SENSITIVE</i></dt> 
<dd>Optimize for throughput in bursty, packet-rate sensitive workloads.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-efadv/">efadv</a></b>(7), <b>efadv_create_qp_ex</b>(3), <b><a href="/docs/linux/man/3-ibv_wr_start/">ibv_wr_start</a></b>(3)</p> <h2>AUTHORS</h2>
<p>Michael Margolin <a href="mailto:mrgolin@amazon.com">mrgolin@amazon.com</a></p>
