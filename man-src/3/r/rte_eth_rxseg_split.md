---
title: "rte_eth_rxseg_split(3)"
name: "rte_eth_rxseg_split"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_rxseg_split/"
description: "rte_eth_rxseg_split"
---

<p>rte_eth_rxseg_split</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_mempool * mp uint16_t length uint16_t offset uint32_t proto_hdr</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice.</p>
<p>A structure used to configure an Rx packet segment to split.</p>

<p>If RTE_ETH_RX_OFFLOAD_BUFFER_SPLIT flag is set in offloads field, the PMD will split the received packets into multiple segments according to the specification in the description array:</p>

<ul> <li>The first network buffer will be allocated from the memory pool, specified in the first array element, the second buffer, from the pool in the second element, and so on.</li> <li>The proto_hdrs in the elements define the split position of received packets.</li> <li>The offsets from the segment description elements specify the data offset from the buffer beginning except the first mbuf. The first segment offset is added with RTE_PKTMBUF_HEADROOM.</li> <li>The lengths in the elements define the maximal data amount being received to each segment. The receiving starts with filling up the first mbuf data buffer up to specified length. If the there are data remaining (packet is longer than buffer in the first mbuf) the following data will be pushed to the next segment up to its own length, and so on.</li> <li>If the length in the segment description element is zero the actual buffer size will be deduced from the appropriate memory pool properties.</li> <li>If there is not enough elements to describe the buffer for entire packet of maximal length the following parameters will be used for the all remaining segments:</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>pool from the last valid element</dd> 
<dt> •</dt> 
<dd>the buffer size from this pool</dd> 
<dt> •</dt> 
<dd>zero offset</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Length based buffer split:</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>mp, length, offset should be configured.</dd> 
<dt> •</dt> 
<dd>The proto_hdr field must be 0.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Protocol header based buffer split:</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>mp, offset, proto_hdr should be configured.</dd> 
<dt> •</dt> 
<dd>The length field must be 0.</dd> 
<dt> •</dt> 
<dd>The proto_hdr field in the last segment should be 0.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>When protocol header split is enabled, NIC may receive packets which do not match all the protocol headers within the Rx segments. At this point, NIC will have two possible split behaviors according to matching results, one is exact match, another is longest match. The split result of NIC must belong to one of them. The exact match means NIC only do split when the packets exactly match all the protocol headers in the segments. Otherwise, the whole packet will be put into the last valid mempool. The longest match means NIC will do split until packets mismatch the protocol header in the segments. The rest will be put into the last valid pool.</dd>
</dl>
<p>Definition at line <b>1123</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_mempool</b>* mp</h3>
<p>Memory pool to allocate segment from.</p>
<p>Definition at line <b>1124</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t length</h3>
<p>Segment data length, configures split point.</p>
<p>Definition at line <b>1125</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint16_t offset</h3>
<p>Data offset from beginning of mbuf data buffer.</p>
<p>Definition at line <b>1126</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint32_t proto_hdr</h3>
<p>proto_hdr defines a bit mask of the protocol sequence as RTE_PTYPE_*. The last RTE_PTYPE* in the mask indicates the split position.</p>

<p>If one protocol header is defined to split packets into two segments, for non-tunneling packets, the complete protocol sequence should be defined. For tunneling packets, for simplicity, only the tunnel and inner part of complete protocol sequence is required. If several protocol headers are defined to split packets into multi-segments, the repeated parts of adjacent segments should be omitted.</p>
<p>Definition at line <b>1138</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
