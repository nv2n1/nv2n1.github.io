---
title: "rte_bpf_xsym(3)"
name: "rte_bpf_xsym"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bpf_xsym/"
description: "rte_bpf_xsym"
---

<p>rte_bpf_xsym</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bpf.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name enum rte_bpf_xtype type</p><h2>Detailed Description</h2>
<p>Definition for external symbols available in the BPF program.</p>
<p>Definition at line <b>69</b> of file <b>rte_bpf.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>name</p>
<p>Definition at line <b>70</b> of file <b>rte_bpf.h</b>.</p> <h3>enum <b>rte_bpf_xtype</b> type</h3>
<p>type</p>
<p>Definition at line <b>71</b> of file <b>rte_bpf.h</b>.</p> <h3>struct <b>rte_bpf_arg</b> args[EBPF_FUNC_MAX_ARGS]</h3>
<p>Function arguments descriptions.</p>
<p>Definition at line <b>77</b> of file <b>rte_bpf.h</b>.</p> <h3>struct <b>rte_bpf_arg</b> ret</h3>
<p>function return value.</p>
<p>Definition at line <b>79</b> of file <b>rte_bpf.h</b>.</p> <h3>void* val</h3>
<p>actual memory location</p>
<p>Definition at line <b>82</b> of file <b>rte_bpf.h</b>.</p> <h3>struct <b>rte_bpf_arg</b> desc</h3>
<p>type, size, etc.</p>
<p>Definition at line <b>83</b> of file <b>rte_bpf.h</b>.</p> <h3>struct { ... } var</h3>
<p>external variable</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
