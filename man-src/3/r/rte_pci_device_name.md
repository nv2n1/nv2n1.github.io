---
title: "rte_pci_device_name(3)"
name: "rte_pci_device_name"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pci_device_name/"
description: "rte_pci.h"
---

<p>rte_pci.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;inttypes.h&gt;
#include &lt;sys/types.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pci_id struct rte_pci_addr</p><h3>Macros</h3><pre><code>#define PCI_PRI_FMT '%.4' PRIx32 ':%.2' PRIx8 ':%.2' PRIx8 '.%' PRIx8
#define PCI_SHORT_PRI_FMT '%.2' PRIx8 ':%.2' PRIx8 '.%' PRIx8
#define PCI_FMT_NVAL 4
#define PCI_RESOURCE_FMT_NVAL 3
#define PCI_MAX_RESOURCE 6
#define RTE_PCI_ANY_ID (0xffff)
#define PCI_ANY_ID RTE_DEPRECATED(PCI_ANY_ID) RTE_PCI_ANY_ID</code></pre><h3>Functions</h3><pre><code>void rte_pci_device_name (const struct rte_pci_addr *addr, char *output, size_t size)
int rte_pci_addr_cmp (const struct rte_pci_addr *addr, const struct rte_pci_addr *addr2)
int rte_pci_addr_parse (const char *str, struct rte_pci_addr *addr)</code></pre><h2>Detailed Description</h2>
<p>RTE PCI Library</p>
<p>Definition in file <b>rte_pci.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define PCI_PRI_FMT '%.4' PRIx32 ':%.2' PRIx8 ':%.2' PRIx8 '.%' PRIx8</h3>
<p>Formatting string for PCI device identifier: Ex: 0000:00:01.0</p>
<p>Definition at line <b>151</b> of file <b>rte_pci.h</b>.</p> <h3>#define PCI_SHORT_PRI_FMT '%.2' PRIx8 ':%.2' PRIx8 '.%' PRIx8</h3>
<p>Short formatting string, without domain, for PCI device: Ex: 00:01.0</p>
<p>Definition at line <b>155</b> of file <b>rte_pci.h</b>.</p> <h3>#define PCI_FMT_NVAL 4</h3>
<p>Nb. of values in PCI device identifier format string.</p>
<p>Definition at line <b>158</b> of file <b>rte_pci.h</b>.</p> <h3>#define PCI_RESOURCE_FMT_NVAL 3</h3>
<p>Nb. of values in PCI resource format.</p>
<p>Definition at line <b>161</b> of file <b>rte_pci.h</b>.</p> <h3>#define PCI_MAX_RESOURCE 6</h3>
<p>Maximum number of PCI resources.</p>
<p>Definition at line <b>164</b> of file <b>rte_pci.h</b>.</p> <h3>#define RTE_PCI_ANY_ID (0xffff)</h3>
<p>Any PCI device identifier (vendor, device, ...)</p>
<p>Definition at line <b>189</b> of file <b>rte_pci.h</b>.</p> <h3>#define PCI_ANY_ID <b>RTE_DEPRECATED</b>(PCI_ANY_ID) <b>RTE_PCI_ANY_ID</b></h3>
<p><b>Deprecated</b></p>
<p>Replaced with RTE_PCI_ANY_ID</p>
<p>Definition at line <b>191</b> of file <b>rte_pci.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_pci_device_name (const struct <b>rte_pci_addr</b> * addr, char * output, size_t size)</h3>
<p>Utility function to write a pci device name, this device name can later be used to retrieve the corresponding <b>rte_pci_addr</b> using <b>rte_pci_addr_parse()</b>.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> The PCI Bus-Device-Function address
<br/>
<i>output</i> The output buffer string
<br/>
<i>size</i> The output buffer size</p> <h3>int rte_pci_addr_cmp (const struct <b>rte_pci_addr</b> * addr, const struct <b>rte_pci_addr</b> * addr2)</h3>
<p>Utility function to compare two PCI device addresses.</p>

<p><b>Parameters</b></p>
<p><i>addr</i> The PCI Bus-Device-Function address to compare
<br/>
<i>addr2</i> The PCI Bus-Device-Function address to compare</p>
<p><b>Returns</b></p>
<p>0 on equal PCI address. Positive on addr is greater than addr2. Negative on addr is less than addr2, or error.</p> <h3>int rte_pci_addr_parse (const char * str, struct <b>rte_pci_addr</b> * addr)</h3>
<p>Utility function to parse a string into a PCI location.</p>

<p><b>Parameters</b></p>
<p><i>str</i> The string to parse
<br/>
<i>addr</i> The reference to the structure where the location is stored.</p>
<p><b>Returns</b></p>
<p>0 on success &lt;0 otherwise</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
