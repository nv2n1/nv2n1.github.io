---
title: "rte_bpf_eth_rx_elf_load(3)"
name: "rte_bpf_eth_rx_elf_load"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bpf_eth_rx_elf_load/"
description: "rte_bpf_ethdev.h"
---

<p>rte_bpf_ethdev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bpf.h&gt;</code></pre><h3>Enumerations</h3><p>enum { }</p><h3>Functions</h3><pre><code>void rte_bpf_eth_rx_unload (uint16_t port, uint16_t queue)
void rte_bpf_eth_tx_unload (uint16_t port, uint16_t queue)
int rte_bpf_eth_rx_elf_load (uint16_t port, uint16_t queue, const struct rte_bpf_prm *prm, const char *fname, const char *sname, uint32_t flags)
int rte_bpf_eth_tx_elf_load (uint16_t port, uint16_t queue, const struct rte_bpf_prm *prm, const char *fname, const char *sname, uint32_t flags)</code></pre><h2>Detailed Description</h2>
<p>API to install BPF filter as RX/TX callbacks for eth devices. Note that right now:</p>
<ul> <li>it is not MT safe, i.e. it is not allowed to do load/unload for the same port/queue from different threads in parallel.</li> <li>though it allows to do load/unload at runtime (while RX/TX is ongoing on given port/queue).</li> <li>allows only one BPF program per port/queue, i.e. new load will replace previously loaded for that port/queue BPF program. Filter behaviour - if BPF program returns zero value for a given packet, then it will be dropped inside callback and no further processing on RX - it will be dropped inside callback and no further processing for that packet will happen. on TX - packet will remain unsent, and it is responsibility of the user to handle such situation (drop, try to send again, etc.).</li>
</ul>
<p>Definition in file <b>rte_bpf_ethdev.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>anonymous enum</h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_BPF_ETH_F_JIT </i></b></dt> 
<dd>use compiled into native ISA code</dd>
</dl>
<p>Definition at line <b>33</b> of file <b>rte_bpf_ethdev.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_bpf_eth_rx_unload (uint16_t port, uint16_t queue)</h3>
<p>Unload previously loaded BPF program (if any) from given RX port/queue and remove appropriate RX port/queue callback.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The identifier of the ethernet port
<br/>
<i>queue</i> The identifier of the RX queue on the given port</p> <h3>void rte_bpf_eth_tx_unload (uint16_t port, uint16_t queue)</h3>
<p>Unload previously loaded BPF program (if any) from given TX port/queue and remove appropriate TX port/queue callback.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The identifier of the ethernet port
<br/>
<i>queue</i> The identifier of the TX queue on the given port</p> <h3>int rte_bpf_eth_rx_elf_load (uint16_t port, uint16_t queue, const struct <b>rte_bpf_prm</b> * prm, const char * fname, const char * sname, uint32_t flags)</h3>
<p>Load BPF program from the ELF file and install callback to execute it on given RX port/queue.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The identifier of the ethernet port
<br/>
<i>queue</i> The identifier of the RX queue on the given port
<br/>
<i>fname</i> Pathname for a ELF file.
<br/>
<i>sname</i> Name of the executable section within the file to load.
<br/>
<i>prm</i> Parameters used to create and initialise the BPF execution context.
<br/>
<i>flags</i> Flags that define expected behavior of the loaded filter (i.e. jited/non-jited version to use).</p>
<p><b>Returns</b></p>
<p>Zero on successful completion or negative error code otherwise.</p> <h3>int rte_bpf_eth_tx_elf_load (uint16_t port, uint16_t queue, const struct <b>rte_bpf_prm</b> * prm, const char * fname, const char * sname, uint32_t flags)</h3>
<p>Load BPF program from the ELF file and install callback to execute it on given TX port/queue.</p>

<p><b>Parameters</b></p>
<p><i>port</i> The identifier of the ethernet port
<br/>
<i>queue</i> The identifier of the TX queue on the given port
<br/>
<i>fname</i> Pathname for a ELF file.
<br/>
<i>sname</i> Name of the executable section within the file to load.
<br/>
<i>prm</i> Parameters used to create and initialise the BPF execution context.
<br/>
<i>flags</i> Flags that define expected behavior of the loaded filter (i.e. jited/non-jited version to use).</p>
<p><b>Returns</b></p>
<p>Zero on successful completion or negative error code otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
