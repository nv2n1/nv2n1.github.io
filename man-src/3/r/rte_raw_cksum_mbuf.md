---
title: "rte_raw_cksum_mbuf(3)"
name: "rte_raw_cksum_mbuf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_raw_cksum_mbuf/"
description: "rte_cksum.h"
---

<p>rte_cksum.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_byteorder.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_mbuf.h&gt;</code></pre><h3>Functions</h3><pre><code>static uint16_t rte_raw_cksum (const void *buf, size_t len)
static int rte_raw_cksum_mbuf (const struct rte_mbuf *m, uint32_t off, uint32_t len, uint16_t *cksum)</code></pre><h2>Detailed Description</h2>
<p>Protocol independent checksum utilities.</p>
<p>Definition in file <b>rte_cksum.h</b>.</p> <h2>Function Documentation</h2> <h3>uint16_t rte_raw_cksum (const void * buf, size_t len) [inline], [static]</h3>
<p>Process the non-complemented checksum of a buffer.</p>

<p><b>Parameters</b></p>
<p><i>buf</i> Pointer to the buffer.
<br/>
<i>len</i> Length of the buffer.</p>
<p><b>Returns</b></p>
<p>The non-complemented checksum.</p>
<p>Definition at line <b>94</b> of file <b>rte_cksum.h</b>.</p> <h3>int rte_raw_cksum_mbuf (const struct <b>rte_mbuf</b> * m, uint32_t off, uint32_t len, uint16_t * cksum) [inline], [static]</h3>
<p>Compute the raw (non complemented) checksum of a packet.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.
<br/>
<i>off</i> The offset in bytes to start the checksum.
<br/>
<i>len</i> The length in bytes of the data to checksum.
<br/>
<i>cksum</i> A pointer to the checksum, filled on success.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error (bad length or offset).</p>
<p>Definition at line <b>117</b> of file <b>rte_cksum.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
