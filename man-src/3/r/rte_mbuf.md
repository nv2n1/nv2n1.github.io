---
title: "rte_mbuf(3)"
name: "rte_mbuf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mbuf/"
description: "rte_mbuf"
---

<p>rte_mbuf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mbuf_core.h&gt;</code></pre><h3>Data Fields</h3><p>void * buf_addr struct rte_mbuf * next uint64_t ol_flags struct rte_mempool * pool uint64_t dynfield2 struct rte_mbuf_ext_shared_info * shinfo uint16_t priv_size uint16_t timesync uint32_t dynfield1 [9]</p><h2>Detailed Description</h2>
<p>The generic <b>rte_mbuf</b>, containing a packet mbuf.</p>
<p>Definition at line <b>475</b> of file <b>rte_mbuf_core.h</b>.</p> <h2>Field Documentation</h2> <h3>void* buf_addr</h3>
<p>Virtual address of segment buffer.</p>
<p>Definition at line <b>476</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>struct <b>rte_mbuf</b>* next</h3>
<p>Next segment of scattered packet. This field is valid when physical address field is undefined. Otherwise next pointer in the second cache line will be used.</p>
<p>Definition at line <b>493</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint16_t refcnt</h3>
<p>Reference counter. Its size should at least equal to the size of port field (16 bits), to support zero-copy broadcast. It should only be accessed using the following functions: <b>rte_mbuf_refcnt_update()</b>, <b>rte_mbuf_refcnt_read()</b>, and <b>rte_mbuf_refcnt_set()</b>. The functionality of these functions (atomic, or non-atomic) is controlled by the RTE_MBUF_REFCNT_ATOMIC flag.</p>
<p>Definition at line <b>514</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint16_t nb_segs</h3>
<p>Number of segments. Only valid for the first segment of an mbuf chain.</p>
<p>Definition at line <b>520</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint16_t port</h3>
<p>Input port (16 bits to support more than 256 virtual ports). The event eth Tx adapter uses this field to specify the output port.</p>
<p>Definition at line <b>525</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint64_t ol_flags</h3>
<p>Offload features.</p>
<p>Definition at line <b>529</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint32_t packet_type</h3>
<p>L2/L3/L4 and tunnel information.</p>
<p>Definition at line <b>545</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint8_t l2_type</h3>
<p>(Outer) L2 type.</p>
<p>Definition at line <b>548</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint8_t l3_type</h3>
<p>(Outer) L3 type.</p>
<p>Definition at line <b>549</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint8_t l4_type</h3>
<p>(Outer) L4 type.</p>
<p>Definition at line <b>550</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint8_t tun_type</h3>
<p>Tunnel type.</p>
<p>Definition at line <b>551</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint8_t inner_esp_next_proto</h3>
<p>ESP next protocol type, valid if RTE_PTYPE_TUNNEL_ESP tunnel type is set on both Tx and Rx.</p>
<p>Definition at line <b>553</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint8_t inner_l2_type</h3>
<p>Inner L2 type.</p>
<p>Definition at line <b>560</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint8_t inner_l3_type</h3>
<p>Inner L3 type.</p>
<p>Definition at line <b>562</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint8_t inner_l4_type</h3>
<p>Inner L4 type.</p>
<p>Definition at line <b>566</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint32_t pkt_len</h3>
<p>Total pkt len: sum of all segments.</p>
<p>Definition at line <b>570</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint16_t data_len</h3>
<p>Amount of data in segment buffer.</p>
<p>Definition at line <b>571</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint16_t vlan_tci</h3>
<p>VLAN TCI (CPU order), valid if RTE_MBUF_F_RX_VLAN is set.</p>
<p>Definition at line <b>573</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint32_t rss</h3>
<p>RSS hash result if RSS enabled</p>
<p>Definition at line <b>577</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint32_t lo</h3>
<p>Second 4 flexible bytes</p>
<p>Definition at line <b>584</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint32_t hi</h3>
<p>First 4 flexible bytes or FD ID, dependent on RTE_MBUF_F_RX_FDIR_* flag in ol_flags.</p>
<p>Definition at line <b>587</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>struct { ... } fdir</h3>
<p>Filter identifier if FDIR enabled</p> <h3>struct <b>rte_mbuf_sched</b> sched</h3>
<p>Hierarchical scheduler : 8 bytes</p>
<p>Definition at line <b>592</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint16_t txq</h3>
<p>The event eth Tx adapter uses this field to store Tx queue id.</p>
<p><b>See also</b></p>
<p><b>rte_event_eth_tx_adapter_txq_set()</b></p>
<p>Definition at line <b>597</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>struct { ... } txadapter</h3>
<p>Eventdev ethdev Tx adapter</p> <h3>uint32_t usr</h3>
<p>User defined tags. See <b>rte_distributor_process()</b></p>
<p>Definition at line <b>603</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>union { ... } hash</h3>
<p>hash information</p> <h3>uint16_t vlan_tci_outer</h3>
<p>Outer VLAN TCI (CPU order), valid if RTE_MBUF_F_RX_QINQ is set.</p>
<p>Definition at line <b>609</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint16_t buf_len</h3>
<p>Length of segment buffer.</p>
<p>Definition at line <b>611</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>struct <b>rte_mempool</b>* pool</h3>
<p>Pool from which mbuf was allocated.</p>
<p>Definition at line <b>615</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint64_t dynfield2</h3>
<p>Reserved for dynamic fields when the next pointer is in first cache line (i.e. RTE_IOVA_IN_MBUF is 0).</p>
<p>Definition at line <b>635</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint64_t tx_offload</h3>
<p>combined for easy fetch</p>
<p>Definition at line <b>640</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint64_t l2_len</h3>
<p>L2 (MAC) Header Length for non-tunneling pkt. Outer_L4_len + ... + Inner_L2_len for tunneling pkt.</p>
<p>Definition at line <b>643</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint64_t l3_len</h3>
<p>L3 (IP) Header Length.</p>
<p>Definition at line <b>647</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint64_t l4_len</h3>
<p>L4 (TCP/UDP) Header Length.</p>
<p>Definition at line <b>649</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint64_t tso_segsz</h3>
<p>TCP TSO segment size</p>
<p>Definition at line <b>651</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint64_t outer_l3_len</h3>
<p>Outer L3 (IP) Hdr Length.</p>
<p>Definition at line <b>666</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint64_t outer_l2_len</h3>
<p>Outer L2 (MAC) Hdr Length.</p>
<p>Definition at line <b>668</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>struct <b>rte_mbuf_ext_shared_info</b>* shinfo</h3>
<p>Shared data for external buffer attached to mbuf. See <b>rte_pktmbuf_attach_extbuf()</b>.</p>
<p>Definition at line <b>678</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint16_t priv_size</h3>
<p>Size of the application private data. In case of an indirect mbuf, it stores the direct mbuf private data size.</p>
<p>Definition at line <b>683</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint16_t timesync</h3>
<p>Timesync flags for use with IEEE1588.</p>
<p>Definition at line <b>686</b> of file <b>rte_mbuf_core.h</b>.</p> <h3>uint32_t dynfield1[9]</h3>
<p>Reserved for dynamic fields.</p>
<p>Definition at line <b>688</b> of file <b>rte_mbuf_core.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
