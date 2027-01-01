---
title: "rte_bpf_prm(3)"
name: "rte_bpf_prm"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bpf_prm/"
description: "rte_bpf_prm"
---

<p>rte_bpf_prm</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bpf.h&gt;</code></pre><h3>Data Fields</h3><p>const struct ebpf_insn * ins uint32_t nb_ins const struct rte_bpf_xsym * xsym uint32_t nb_xsym struct rte_bpf_arg prog_arg</p><h2>Detailed Description</h2>
<p>Input parameters for loading eBPF code.</p>
<p>Definition at line <b>91</b> of file <b>rte_bpf.h</b>.</p> <h2>Field Documentation</h2> <h3>const struct ebpf_insn* ins</h3>
<p>array of eBPF instructions</p>
<p>Definition at line <b>92</b> of file <b>rte_bpf.h</b>.</p> <h3>uint32_t nb_ins</h3>
<p>number of instructions in ins</p>
<p>Definition at line <b>93</b> of file <b>rte_bpf.h</b>.</p> <h3>const struct <b>rte_bpf_xsym</b>* xsym</h3>
<p>array of external symbols that eBPF code is allowed to reference</p>
<p>Definition at line <b>94</b> of file <b>rte_bpf.h</b>.</p> <h3>uint32_t nb_xsym</h3>
<p>number of elements in xsym</p>
<p>Definition at line <b>96</b> of file <b>rte_bpf.h</b>.</p> <h3>struct <b>rte_bpf_arg</b> prog_arg</h3>
<p>eBPF program input arg description</p>
<p>Definition at line <b>97</b> of file <b>rte_bpf.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
