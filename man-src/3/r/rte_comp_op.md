---
title: "rte_comp_op(3)"
name: "rte_comp_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_comp_op/"
description: "rte_comp_op"
---

<p>rte_comp_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_comp.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_mempool * mempool rte_iova_t iova_addr struct rte_mbuf * m_src struct rte_mbuf * m_dst enum rte_comp_flush_flag flush_flag uint64_t input_chksum uint64_t output_chksum uint32_t consumed uint32_t produced uint64_t debug_status uint8_t status</p><h2>Detailed Description</h2>
<p>Compression Operation.</p>

<p>This structure contains data relating to performing a compression operation on the referenced mbuf data buffers.</p>

<p>Comp operations are enqueued and dequeued in comp PMDs using the <b>rte_compressdev_enqueue_burst()</b> / <b>rte_compressdev_dequeue_burst()</b> APIs</p>
<p>Definition at line <b>382</b> of file <b>rte_comp.h</b>.</p> <h2>Field Documentation</h2> <h3>void* private_xform</h3>
<p>Stateless private PMD data derived from an <b>rte_comp_xform</b>. A handle returned by <b>rte_compressdev_private_xform_create()</b> must be attached to operations of op_type RTE_COMP_STATELESS.</p>
<p>Definition at line <b>385</b> of file <b>rte_comp.h</b>.</p> <h3>void* stream</h3>
<p>Private PMD data derived initially from an <b>rte_comp_xform</b>, which holds state and history data and evolves as operations are processed. <b>rte_compressdev_stream_create()</b> must be called on a device for all STATEFUL data streams and the resulting stream attached to the one or more operations associated with the data stream. All operations in a stream must be sent to the same device.</p>
<p>Definition at line <b>390</b> of file <b>rte_comp.h</b>.</p> <h3>struct <b>rte_mempool</b>* mempool</h3>
<p>Pool from which operation is allocated</p>
<p>Definition at line <b>401</b> of file <b>rte_comp.h</b>.</p> <h3><b>rte_iova_t</b> iova_addr</h3>
<p>IOVA address of this operation</p>

<p>IO address of the buffer</p>
<p>Definition at line <b>403</b> of file <b>rte_comp.h</b>.</p> <h3>struct <b>rte_mbuf</b>* m_src</h3>
<p>source mbuf The total size of the input buffer(s) can be retrieved using <b>rte_pktmbuf_pkt_len(m_src)</b>. The max data size which can fit in a single mbuf is limited by the uint16_t <b>rte_mbuf.data_len</b> to 64k-1. If the input data is bigger than this it can be passed to the PMD in a chain of mbufs if the PMD's capabilities indicate it supports this.</p>
<p>Definition at line <b>405</b> of file <b>rte_comp.h</b>.</p> <h3>struct <b>rte_mbuf</b>* m_dst</h3>
<p>destination mbuf The total size of the output buffer(s) can be retrieved using <b>rte_pktmbuf_pkt_len(m_dst)</b>. The max data size which can fit in a single mbuf is limited by the uint16_t <b>rte_mbuf.data_len</b> to 64k-1. If the output data is expected to be bigger than this a chain of mbufs can be passed to the PMD if the PMD's capabilities indicate it supports this.</p>

<p><b>Note</b></p>
<p>, if incompressible data is passed to an engine for compression using RTE_COMP_ALGO_DEFLATE, it's possible for the output data to be larger than the uncompressed data, due to the inclusion of the DEFLATE header blocks. The size of m_dst should accommodate this, else OUT_OF_SPACE errors can be expected in this case.</p>
<p>Definition at line <b>413</b> of file <b>rte_comp.h</b>.</p> <h3>uint32_t offset</h3>
<p>Starting point for compression or decompression, specified as number of bytes from start of packet in source buffer. This offset starts from the first segment of the buffer, in case the m_src is a chain of mbufs. Starting point for checksum generation in compress direction.</p>

<p>Starting point for writing output data, specified as number of bytes from start of packet in dest buffer. This offset starts from the first segment of the buffer, in case the m_dst is a chain of mbufs. Starting point for checksum generation in decompress direction.</p>
<p>Definition at line <b>430</b> of file <b>rte_comp.h</b>.</p> <h3>uint32_t length</h3>
<p>The length, in bytes, of the data in source buffer to be compressed or decompressed. Also the length of the data over which the checksum should be generated in compress direction</p>
<p>Definition at line <b>438</b> of file <b>rte_comp.h</b>.</p> <h3>uint8_t* digest</h3>
<p>Output buffer to store hash output, if enabled in xform. Buffer would contain valid value only after an op with flush flag = RTE_COMP_FLUSH_FULL/FLUSH_FINAL is processed successfully.</p>

<p>Length of buffer should be contiguous and large enough to accommodate digest produced by specific hash algo.</p>
<p>Definition at line <b>457</b> of file <b>rte_comp.h</b>.</p> <h3>enum <b>rte_comp_flush_flag</b> flush_flag</h3>
<p>Defines flush characteristics for the output data. Only applicable in compress direction</p>
<p>Definition at line <b>469</b> of file <b>rte_comp.h</b>.</p> <h3>uint64_t input_chksum</h3>
<p>An input checksum can be provided to generate a cumulative checksum across sequential blocks in a STATELESS stream. Checksum type is as specified in xform chksum_type</p>
<p>Definition at line <b>473</b> of file <b>rte_comp.h</b>.</p> <h3>uint64_t output_chksum</h3>
<p>If a checksum is generated it will be written in here. Checksum type is as specified in xform chksum_type.</p>
<p>Definition at line <b>478</b> of file <b>rte_comp.h</b>.</p> <h3>uint32_t consumed</h3>
<p>The number of bytes from the source buffer which were compressed/decompressed.</p>
<p>Definition at line <b>482</b> of file <b>rte_comp.h</b>.</p> <h3>uint32_t produced</h3>
<p>The number of bytes written to the destination buffer which were compressed/decompressed.</p>
<p>Definition at line <b>486</b> of file <b>rte_comp.h</b>.</p> <h3>uint64_t debug_status</h3>
<p>Status of the operation is returned in the status param. This field allows the PMD to pass back extra pmd-specific debug information. Value is not defined on the API.</p>
<p>Definition at line <b>490</b> of file <b>rte_comp.h</b>.</p> <h3>uint8_t status</h3>
<p>Operation status - use values from enum rte_comp_status. This is reset to RTE_COMP_OP_STATUS_NOT_PROCESSED on allocation from mempool and will be set to RTE_COMP_OP_STATUS_SUCCESS after operation is successfully processed by a PMD</p>
<p>Definition at line <b>496</b> of file <b>rte_comp.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
