---
title: "rte_bbdev_op_dec_turbo_cb_params(3)"
name: "rte_bbdev_op_dec_turbo_cb_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_op_dec_turbo_cb_params/"
description: "rte_bbdev_op_dec_turbo_cb_params"
---

<p>rte_bbdev_op_dec_turbo_cb_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bbdev_op.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t k uint32_t e</p><h2>Detailed Description</h2>
<p>Turbo decode code block parameters</p>
<p>Definition at line <b>329</b> of file <b>rte_bbdev_op.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t k</h3>
<p>The K size of the input CB, in bits [40:6144], as specified in 3GPP TS 36.212. This size is inclusive of CRC bits, regardless whether it was pre-calculated by the application or not.</p>
<p>Definition at line <b>335</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint32_t e</h3>
<p>The E length of the CB rate matched LLR output, in bytes, as in 3GPP TS 36.212.</p>
<p>Definition at line <b>339</b> of file <b>rte_bbdev_op.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
