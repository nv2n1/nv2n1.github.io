---
title: "rte_bbdev_op_data(3)"
name: "rte_bbdev_op_data"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_op_data/"
description: "rte_bbdev_op_data"
---

<p>rte_bbdev_op_data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bbdev_op.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_mbuf * data uint32_t offset uint32_t length</p><h2>Detailed Description</h2>
<p>Data input and output buffer for BBDEV operations</p>
<p>Definition at line <b>274</b> of file <b>rte_bbdev_op.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_mbuf</b>* data</h3>
<p>The mbuf data structure representing the data for BBDEV operation.</p>

<p>This mbuf pointer can point to one Code Block (CB) data buffer or multiple CBs contiguously located next to each other. A Transport Block (TB) represents a whole piece of data that is divided into one or more CBs. Maximum number of CBs can be contained in one TB is defined by RTE_BBDEV_(TURBO/LDPC)_MAX_CODE_BLOCKS.</p>

<p>An mbuf data structure cannot represent more than one TB. The smallest piece of data that can be contained in one mbuf is one CB. An mbuf can include one contiguous CB, subset of contiguous CBs that are belonging to one TB, or all contiguous CBs that are belonging to one TB.</p>

<p>If a BBDEV PMD supports the extended capability &quot;Scatter-Gather&quot;, then it is capable of collecting (gathering) non-contiguous (scattered) data from multiple locations in the memory. This capability is reported by the capability flags:</p>
<ul> <li>RTE_BBDEV_(TURBO/LDPC)_ENC_SCATTER_GATHER and</li> <li>RTE_BBDEV_(TURBO/LDPC)_DEC_SCATTER_GATHER. Only if a BBDEV PMD supports this feature, chained mbuf data structures are accepted. A chained mbuf can represent one non-contiguous CB or multiple non-contiguous CBs. If BBDEV PMD does not support this feature, it will assume inbound mbuf data contains one segment.</li>
</ul>
<p>The output mbuf data though is always one segment, even if the input was a chained mbuf.</p>
<p>Definition at line <b>304</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint32_t offset</h3>
<p>The starting point of the BBDEV (encode/decode) operation, in bytes.</p>

<p>BBDEV starts to read data past this offset. In case of chained mbuf, this offset applies only to the first mbuf segment.</p>
<p>Definition at line <b>312</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint32_t length</h3>
<p>The total data length to be processed in one operation, in bytes.</p>

<p>In case the mbuf data is representing one CB, this is the length of the CB undergoing the operation. If it's for multiple CBs, this is the total length of those CBs undergoing the operation. If it is for one TB, this is the total length of the TB under operation.</p>

<p>In case of chained mbuf, this data length includes the lengths of the &quot;scattered&quot; data segments undergoing the operation.</p>
<p>Definition at line <b>325</b> of file <b>rte_bbdev_op.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
