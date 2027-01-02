---
title: "rte_hash_crc_set_alg(3)"
name: "rte_hash_crc_set_alg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_hash_crc_set_alg/"
description: "rte_hash_crc.h"
---

<p>rte_hash_crc.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_config.h&gt;
#include 'rte_crc_sw.h'
#include 'rte_crc_generic.h'</code></pre><h3>Functions</h3><pre><code>void rte_hash_crc_set_alg (uint8_t alg)
static uint32_t rte_hash_crc_1byte (uint8_t data, uint32_t init_val)
static uint32_t rte_hash_crc_2byte (uint16_t data, uint32_t init_val)
static uint32_t rte_hash_crc_4byte (uint32_t data, uint32_t init_val)
static uint32_t rte_hash_crc_8byte (uint64_t data, uint32_t init_val)
static uint32_t rte_hash_crc (const void *data, uint32_t data_len, uint32_t init_val)</code></pre><h2>Detailed Description</h2>
<p>RTE CRC Hash</p>
<p>Definition in file <b>rte_hash_crc.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_hash_crc_set_alg (uint8_t alg)</h3>
<p>Allow or disallow use of SSE4.2/ARMv8 intrinsics for CRC32 hash calculation.</p>

<p><b>Parameters</b></p>
<p><i>alg</i> An OR of following flags:</p><ul> <li>(CRC32_SW) Don't use SSE4.2/ARMv8 intrinsics (default non-[x86/ARMv8])</li> <li>(CRC32_SSE42) Use SSE4.2 intrinsics if available</li> <li>(CRC32_SSE42_x64) Use 64-bit SSE4.2 intrinsic if available (default x86)</li> <li>(CRC32_ARM64) Use ARMv8 CRC intrinsic if available (default ARMv8)</li>
</ul> <h3>uint32_t rte_hash_crc_1byte (uint8_t data, uint32_t init_val) [inline], [static]</h3>
<p>Use single CRC32 instruction to perform a hash on a byte value.</p>

<p><b>Parameters</b></p>
<p><i>data</i> Data to perform hash on.
<br/>
<i>init_val</i> Value to initialise hash generator.</p>
<p><b>Returns</b></p>
<p>32bit calculated hash value.</p> <h3>uint32_t rte_hash_crc_2byte (uint16_t data, uint32_t init_val) [inline], [static]</h3>
<p>Use single CRC32 instruction to perform a hash on a 2 bytes value.</p>

<p><b>Parameters</b></p>
<p><i>data</i> Data to perform hash on.
<br/>
<i>init_val</i> Value to initialise hash generator.</p>
<p><b>Returns</b></p>
<p>32bit calculated hash value.</p> <h3>uint32_t rte_hash_crc_4byte (uint32_t data, uint32_t init_val) [inline], [static]</h3>
<p>Use single CRC32 instruction to perform a hash on a 4 bytes value.</p>

<p><b>Parameters</b></p>
<p><i>data</i> Data to perform hash on.
<br/>
<i>init_val</i> Value to initialise hash generator.</p>
<p><b>Returns</b></p>
<p>32bit calculated hash value.</p> <h3>uint32_t rte_hash_crc_8byte (uint64_t data, uint32_t init_val) [inline], [static]</h3>
<p>Use single CRC32 instruction to perform a hash on a 8 bytes value.</p>

<p><b>Parameters</b></p>
<p><i>data</i> Data to perform hash on.
<br/>
<i>init_val</i> Value to initialise hash generator.</p>
<p><b>Returns</b></p>
<p>32bit calculated hash value.</p> <h3>uint32_t rte_hash_crc (const void * data, uint32_t data_len, uint32_t init_val) [inline], [static]</h3>
<p>Calculate CRC32 hash on user-supplied byte array.</p>

<p><b>Parameters</b></p>
<p><i>data</i> Data to perform hash on.
<br/>
<i>data_len</i> How many bytes to use to calculate hash value.
<br/>
<i>init_val</i> Value to initialise hash generator.</p>
<p><b>Returns</b></p>
<p>32bit calculated hash value.</p>
<p>Definition at line <b>125</b> of file <b>rte_hash_crc.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
