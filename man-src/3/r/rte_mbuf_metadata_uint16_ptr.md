---
title: "RTE_MBUF_METADATA_UINT16_PTR(3)"
name: "rte_mbuf_metadata_uint16_ptr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mbuf_metadata_uint16_ptr/"
description: "rte_port.h"
---

<p>rte_port.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_mbuf.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_port_in_stats struct rte_port_in_ops struct rte_port_out_stats struct rte_port_out_ops</p><h3>Macros</h3><pre><code>#define RTE_PORT_IN_BURST_SIZE_MAX 64
#define RTE_MBUF_METADATA_UINT8_PTR(mbuf, offset)
#define RTE_MBUF_METADATA_UINT16_PTR(mbuf, offset)
#define RTE_MBUF_METADATA_UINT32_PTR(mbuf, offset)
#define RTE_MBUF_METADATA_UINT64_PTR(mbuf, offset)
#define RTE_MBUF_METADATA_UINT8(mbuf, offset)
#define RTE_MBUF_METADATA_UINT16(mbuf, offset)
#define RTE_MBUF_METADATA_UINT32(mbuf, offset)
#define RTE_MBUF_METADATA_UINT64(mbuf, offset)</code></pre><h3>Typedefs</h3><pre><code>typedef void *(* rte_port_in_op_create) (void *params, int socket_id)
typedef int(* rte_port_in_op_free) (void *port)
typedef int(* rte_port_in_op_rx) (void *port, struct rte_mbuf **pkts, uint32_t n_pkts)
typedef int(* rte_port_in_op_stats_read) (void *port, struct rte_port_in_stats *stats, int clear)
typedef void *(* rte_port_out_op_create) (void *params, int socket_id)
typedef int(* rte_port_out_op_free) (void *port)
typedef int(* rte_port_out_op_tx) (void *port, struct rte_mbuf *pkt)
typedef int(* rte_port_out_op_tx_bulk) (void *port, struct rte_mbuf **pkts, uint64_t pkts_mask)
typedef int(* rte_port_out_op_flush) (void *port)
typedef int(* rte_port_out_op_stats_read) (void *port, struct rte_port_out_stats *stats, int clear)</code></pre><h2>Detailed Description</h2>
<p>RTE Port</p>

<p>This tool is part of the DPDK Packet Framework tool suite and provides a standard interface to implement different types of packet ports.</p>
<p>Definition in file <b>rte_port.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_MBUF_METADATA_UINT8_PTR( mbuf, offset)</h3>
<p><b>Value:</b></p>
<pre>    (&amp;((uint8_t *)(mbuf))[offset])</pre>

<p>Macros to allow accessing metadata stored in the mbuf headroom just beyond the end of the mbuf data structure returned by a port</p>
<p>Definition at line <b>23</b> of file <b>rte_port.h</b>.</p> <h3>#define RTE_MBUF_METADATA_UINT16_PTR( mbuf, offset)</h3>
<p><b>Value:</b></p>
<pre>    ((uint16_t *) RTE_MBUF_METADATA_UINT8_PTR(mbuf, offset))</pre>

<p>Macros to allow accessing metadata stored in the mbuf headroom just beyond the end of the mbuf data structure returned by a port</p>
<p>Definition at line <b>25</b> of file <b>rte_port.h</b>.</p> <h3>#define RTE_MBUF_METADATA_UINT32_PTR( mbuf, offset)</h3>
<p><b>Value:</b></p>
<pre>    ((uint32_t *) RTE_MBUF_METADATA_UINT8_PTR(mbuf, offset))</pre>

<p>Macros to allow accessing metadata stored in the mbuf headroom just beyond the end of the mbuf data structure returned by a port</p>
<p>Definition at line <b>27</b> of file <b>rte_port.h</b>.</p> <h3>#define RTE_MBUF_METADATA_UINT64_PTR( mbuf, offset)</h3>
<p><b>Value:</b></p>
<pre>    ((uint64_t *) RTE_MBUF_METADATA_UINT8_PTR(mbuf, offset))</pre>

<p>Macros to allow accessing metadata stored in the mbuf headroom just beyond the end of the mbuf data structure returned by a port</p>
<p>Definition at line <b>29</b> of file <b>rte_port.h</b>.</p> <h3>#define RTE_MBUF_METADATA_UINT8( mbuf, offset)</h3>
<p><b>Value:</b></p>
<pre>    (*RTE_MBUF_METADATA_UINT8_PTR(mbuf, offset))</pre>

<p>Macros to allow accessing metadata stored in the mbuf headroom just beyond the end of the mbuf data structure returned by a port</p>
<p>Definition at line <b>32</b> of file <b>rte_port.h</b>.</p> <h3>#define RTE_MBUF_METADATA_UINT16( mbuf, offset)</h3>
<p><b>Value:</b></p>
<pre>    (*RTE_MBUF_METADATA_UINT16_PTR(mbuf, offset))</pre>

<p>Macros to allow accessing metadata stored in the mbuf headroom just beyond the end of the mbuf data structure returned by a port</p>
<p>Definition at line <b>34</b> of file <b>rte_port.h</b>.</p> <h3>#define RTE_MBUF_METADATA_UINT32( mbuf, offset)</h3>
<p><b>Value:</b></p>
<pre>    (*RTE_MBUF_METADATA_UINT32_PTR(mbuf, offset))</pre>

<p>Macros to allow accessing metadata stored in the mbuf headroom just beyond the end of the mbuf data structure returned by a port</p>
<p>Definition at line <b>36</b> of file <b>rte_port.h</b>.</p> <h3>#define RTE_MBUF_METADATA_UINT64( mbuf, offset)</h3>
<p><b>Value:</b></p>
<pre>    (*RTE_MBUF_METADATA_UINT64_PTR(mbuf, offset))</pre>

<p>Macros to allow accessing metadata stored in the mbuf headroom just beyond the end of the mbuf data structure returned by a port</p>
<p>Definition at line <b>38</b> of file <b>rte_port.h</b>.</p> <h3>#define RTE_PORT_IN_BURST_SIZE_MAX 64</h3>
<p>Maximum number of packets read from any input port in a single burst. Cannot be changed.</p>
<p>Definition at line <b>47</b> of file <b>rte_port.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void *(* rte_port_in_op_create) (void *params, int socket_id)</h3>
<p>Input port create</p>

<p><b>Parameters</b></p>
<p><i>params</i> Parameters for input port creation
<br/>
<i>socket_id</i> CPU socket ID (e.g. for memory allocation purpose)</p>
<p><b>Returns</b></p>
<p>Handle to input port instance</p>
<p>Definition at line <b>65</b> of file <b>rte_port.h</b>.</p> <h3><b>typedef</b> int(* rte_port_in_op_free) (void *port)</h3>
<p>Input port free</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to input port instance</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>75</b> of file <b>rte_port.h</b>.</p> <h3><b>typedef</b> int(* rte_port_in_op_rx) (void *port, struct <b>rte_mbuf</b> **pkts, uint32_t n_pkts)</h3>
<p>Input port packet burst RX</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to input port instance
<br/>
<i>pkts</i> Burst of input packets
<br/>
<i>n_pkts</i> Number of packets in the input burst</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>89</b> of file <b>rte_port.h</b>.</p> <h3><b>typedef</b> int(* rte_port_in_op_stats_read) (void *port, struct <b>rte_port_in_stats</b> *stats, int clear)</h3>
<p>Input port stats get</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to output port instance
<br/>
<i>stats</i> Handle to port_in stats struct to copy data
<br/>
<i>clear</i> Flag indicating that stats should be cleared after read</p>
<p><b>Returns</b></p>
<p>Error code or 0 on success.</p>
<p>Definition at line <b>107</b> of file <b>rte_port.h</b>.</p> <h3><b>typedef</b> void *(* rte_port_out_op_create) (void *params, int socket_id)</h3>
<p>Output port create</p>

<p><b>Parameters</b></p>
<p><i>params</i> Parameters for output port creation
<br/>
<i>socket_id</i> CPU socket ID (e.g. for memory allocation purpose)</p>
<p><b>Returns</b></p>
<p>Handle to output port instance</p>
<p>Definition at line <b>139</b> of file <b>rte_port.h</b>.</p> <h3><b>typedef</b> int(* rte_port_out_op_free) (void *port)</h3>
<p>Output port free</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to output port instance</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>149</b> of file <b>rte_port.h</b>.</p> <h3><b>typedef</b> int(* rte_port_out_op_tx) (void *port, struct <b>rte_mbuf</b> *pkt)</h3>
<p>Output port single packet TX</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to output port instance
<br/>
<i>pkt</i> Input packet</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>161</b> of file <b>rte_port.h</b>.</p> <h3><b>typedef</b> int(* rte_port_out_op_tx_bulk) (void *port, struct <b>rte_mbuf</b> **pkts, uint64_t pkts_mask)</h3>
<p>Output port packet burst TX</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to output port instance
<br/>
<i>pkts</i> Burst of input packets specified as array of up to 64 pointers to struct <b>rte_mbuf</b>
<br/>
<i>pkts_mask</i> 64-bit bitmask specifying which packets in the input burst are valid. When pkts_mask bit n is set, then element n of pkts array is pointing to a valid packet. Otherwise, element n of pkts array will not be accessed.</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>180</b> of file <b>rte_port.h</b>.</p> <h3><b>typedef</b> int(* rte_port_out_op_flush) (void *port)</h3>
<p>Output port flush</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to output port instance</p>
<p><b>Returns</b></p>
<p>0 on success, error code otherwise</p>
<p>Definition at line <b>193</b> of file <b>rte_port.h</b>.</p> <h3><b>typedef</b> int(* rte_port_out_op_stats_read) (void *port, struct <b>rte_port_out_stats</b> *stats, int clear)</h3>
<p>Output port stats read</p>

<p><b>Parameters</b></p>
<p><i>port</i> Handle to output port instance
<br/>
<i>stats</i> Handle to port_out stats struct to copy data
<br/>
<i>clear</i> Flag indicating that stats should be cleared after read</p>
<p><b>Returns</b></p>
<p>Error code or 0 on success.</p>
<p>Definition at line <b>208</b> of file <b>rte_port.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
