---
title: "rte_bbdev_op_cap_fft(3)"
name: "rte_bbdev_op_cap_fft"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_op_cap_fft/"
description: "rte_bbdev_op_cap_fft"
---

<p>rte_bbdev_op_cap_fft</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bbdev_op.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t capability_flags uint16_t num_buffers_src uint16_t num_buffers_dst uint16_t fft_windows_num</p><h2>Detailed Description</h2>
<p>List of the capabilities for the FFT.</p>
<p>Definition at line <b>905</b> of file <b>rte_bbdev_op.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t capability_flags</h3>
<p>Flags from <i></i><b>rte_bbdev_op_fft_flag_bitmasks</b><i></i><b>.</b></p>
<p>Definition at line <b>907</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint16_t num_buffers_src</h3>
<p>Num input code block buffers.</p>
<p>Definition at line <b>909</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint16_t num_buffers_dst</h3>
<p>Num output code block buffers.</p>
<p>Definition at line <b>911</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint16_t fft_windows_num</h3>
<p>Number of FFT windows supported.</p>
<p>Definition at line <b>913</b> of file <b>rte_bbdev_op.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
