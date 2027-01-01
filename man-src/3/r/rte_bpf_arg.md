---
title: "rte_bpf_arg(3)"
name: "rte_bpf_arg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bpf_arg/"
description: "rte_bpf_arg"
---

<p>rte_bpf_arg</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bpf.h&gt;</code></pre><h3>Data Fields</h3><p>size_t size size_t buf_size</p><h2>Detailed Description</h2>
<p>function argument information</p>
<p>Definition at line <b>42</b> of file <b>rte_bpf.h</b>.</p> <h2>Field Documentation</h2> <h3>size_t size</h3>
<p>for ptr type - max size of data buffer it points to for raw type - the size (in bytes) of the value</p>
<p>Definition at line <b>48</b> of file <b>rte_bpf.h</b>.</p> <h3>size_t buf_size</h3>
<p>for mbuf ptr type, max size of <b>rte_mbuf</b> data buffer</p>
<p>Definition at line <b>49</b> of file <b>rte_bpf.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
