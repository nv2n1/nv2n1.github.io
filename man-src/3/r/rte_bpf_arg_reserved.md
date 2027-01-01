---
title: "RTE_BPF_ARG_RESERVED(3)"
name: "rte_bpf_arg_reserved"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bpf_arg_reserved/"
description: "rte_bpf.h"
---

<p>rte_bpf.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_mbuf.h&gt;
#include &lt;rte_malloc.h&gt;
#include &lt;bpf_def.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_bpf_arg struct rte_bpf_xsym struct rte_bpf_prm struct rte_bpf_jit</p><h3>Macros</h3><pre><code>#define RTE_BPF_ARG_PTR_TYPE(x)</code></pre><h3>Enumerations</h3><p>enum rte_bpf_arg_type { RTE_BPF_ARG_UNDEF, RTE_BPF_ARG_RAW, RTE_BPF_ARG_PTR = 0x10, RTE_BPF_ARG_PTR_MBUF, RTE_BPF_ARG_RESERVED } enum rte_bpf_xtype { RTE_BPF_XTYPE_FUNC, RTE_BPF_XTYPE_VAR }</p><h3>Functions</h3><p>void rte_bpf_destroy (struct rte_bpf *bpf) struct rte_bpf * rte_bpf_load (const struct rte_bpf_prm *prm) __rte_malloc __rte_dealloc(rte_bpf_destroy struct rte_bpf struct rte_bpf * rte_bpf_elf_load (const struct rte_bpf_prm *prm, const char *fname, const char *sname) __rte_malloc __rte_dealloc(rte_bpf_destroy struct rte_bpf struct rte_bpf uint64_t rte_bpf_exec (const struct rte_bpf *bpf, void *ctx) uint32_t rte_bpf_exec_burst (const struct rte_bpf *bpf, void *ctx[], uint64_t rc[], uint32_t num) int rte_bpf_get_jit (const struct rte_bpf *bpf, struct rte_bpf_jit *jit) void rte_bpf_dump (FILE *f, const struct ebpf_insn *buf, uint32_t len) struct rte_bpf_prm * rte_bpf_convert (const struct bpf_program *prog) __rte_malloc __rte_dealloc_free</p><h2>Detailed Description</h2>
<p>RTE BPF support.</p>

<p>librte_bpf provides a framework to load and execute eBPF bytecode inside user-space dpdk based applications. It supports basic set of features from eBPF spec (https://www.kernel.org/doc/Documentation/networking/filter.txt).</p>
<p>Definition in file <b>rte_bpf.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_BPF_ARG_PTR_TYPE( x)</h3>
<p><b>Value:</b></p>
<pre>((x) &amp; RTE_BPF_ARG_PTR)</pre>

<p>determine is argument a pointer</p>
<p>Definition at line <b>56</b> of file <b>rte_bpf.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_bpf_arg_type</b></h3>
<p>Possible types for function/BPF program arguments.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BPF_ARG_UNDEF </i></b></dt> 
<dd>undefined</dd> 
<dt><b><i>RTE_BPF_ARG_RAW </i></b></dt> 
<dd>scalar value</dd> 
<dt><b><i>RTE_BPF_ARG_PTR </i></b></dt> 
<dd>pointer to data buffer</dd> 
<dt><b><i>RTE_BPF_ARG_PTR_MBUF </i></b></dt> 
<dd>pointer to <b>rte_mbuf</b></dd> 
<dt><b><i>RTE_BPF_ARG_RESERVED </i></b></dt> 
<dd>reserved for internal use</dd>
</dl>
<p>Definition at line <b>31</b> of file <b>rte_bpf.h</b>.</p> <h3>enum <b>rte_bpf_xtype</b></h3>
<p>Possible types for external symbols.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BPF_XTYPE_FUNC </i></b></dt> 
<dd>function</dd> 
<dt><b><i>RTE_BPF_XTYPE_VAR </i></b></dt> 
<dd>variable</dd>
</dl>
<p>Definition at line <b>61</b> of file <b>rte_bpf.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_bpf_destroy (struct rte_bpf * bpf)</h3>
<p>De-allocate all memory used by this eBPF execution context.</p>

<p><b>Parameters</b></p>
<p><i>bpf</i> BPF handle to destroy.</p> <h3>struct rte_bpf * rte_bpf_load (const struct <b>rte_bpf_prm</b> * prm)</h3>
<p>Create a new eBPF execution context and load given BPF code into it.</p>

<p><b>Parameters</b></p>
<p><i>prm</i> Parameters used to create and initialise the BPF execution context.</p>
<p><b>Returns</b></p>
<p>BPF handle that is used in future BPF operations, or NULL on error, with error code set in rte_errno. Possible rte_errno errors include:</p><ul> <li>EINVAL - invalid parameter passed to function</li> <li>ENOMEM - can't reserve enough memory</li>
</ul> <h3>struct rte_bpf struct rte_bpf * rte_bpf_elf_load (const struct <b>rte_bpf_prm</b> * prm, const char * fname, const char * sname)</h3>
<p>Create a new eBPF execution context and load BPF code from given ELF file into it. Note that if the function will encounter EBPF_PSEUDO_CALL instruction that references external symbol, it will treat is as standard BPF_CALL to the external helper function.</p>

<p><b>Parameters</b></p>
<p><i>prm</i> Parameters used to create and initialise the BPF execution context.
<br/>
<i>fname</i> Pathname for a ELF file.
<br/>
<i>sname</i> Name of the executable section within the file to load.</p>
<p><b>Returns</b></p>
<p>BPF handle that is used in future BPF operations, or NULL on error, with error code set in rte_errno. Possible rte_errno errors include:</p><ul> <li>EINVAL - invalid parameter passed to function</li> <li>ENOMEM - can't reserve enough memory</li>
</ul> <h3>struct rte_bpf struct rte_bpf uint64_t rte_bpf_exec (const struct rte_bpf * bpf, void * ctx)</h3>
<p>Execute given BPF bytecode.</p>

<p><b>Parameters</b></p>
<p><i>bpf</i> handle for the BPF code to execute.
<br/>
<i>ctx</i> pointer to input context.</p>
<p><b>Returns</b></p>
<p>BPF execution return value.</p> <h3>uint32_t rte_bpf_exec_burst (const struct rte_bpf * bpf, void * ctx[], uint64_t rc[], uint32_t num)</h3>
<p>Execute given BPF bytecode over a set of input contexts.</p>

<p><b>Parameters</b></p>
<p><i>bpf</i> handle for the BPF code to execute.
<br/>
<i>ctx</i> array of pointers to the input contexts.
<br/>
<i>rc</i> array of return values (one per input).
<br/>
<i>num</i> number of elements in ctx[] (and rc[]).</p>
<p><b>Returns</b></p>
<p>number of successfully processed inputs.</p> <h3>int rte_bpf_get_jit (const struct rte_bpf * bpf, struct <b>rte_bpf_jit</b> * jit)</h3>
<p>Provide information about natively compiled code for given BPF handle.</p>

<p><b>Parameters</b></p>
<p><i>bpf</i> handle for the BPF code.
<br/>
<i>jit</i> pointer to the <b>rte_bpf_jit</b> structure to be filled with related data.</p>
<p><b>Returns</b></p> <ul> <li>-EINVAL if the parameters are invalid.</li> <li>Zero if operation completed successfully.</li>
</ul> <h3>void rte_bpf_dump (FILE * f, const struct ebpf_insn * buf, uint32_t len)</h3>
<p>Dump epf instructions to a file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output
<br/>
<i>buf</i> A pointer to BPF instructions
<br/>
<i>len</i> Number of BPF instructions to dump.</p> <h3>struct <b>rte_bpf_prm</b> * rte_bpf_convert (const struct bpf_program * prog)</h3>
<p>Convert a Classic BPF program from libpcap into a DPDK BPF code.</p>

<p><b>Parameters</b></p>
<p><i>prog</i> Classic BPF program from pcap_compile().</p>
<p><b>Returns</b></p>
<p>Pointer to BPF program (allocated with <i>rte_malloc</i>) that is used in future BPF operations, or NULL on error, with error code set in rte_errno. Possible rte_errno errors include:</p><ul> <li>EINVAL - invalid parameter passed to function</li> <li>ENOMEM - can't reserve enough memory</li> <li>ENOTSUP - operation not supported</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
