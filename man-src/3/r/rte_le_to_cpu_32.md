---
title: "rte_le_to_cpu_32(3)"
name: "rte_le_to_cpu_32"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_le_to_cpu_32/"
description: "rte_byteorder.h"
---

<p>rte_byteorder.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_config.h&gt;</code></pre><h3>Typedefs</h3><pre><code>typedef uint16_t rte_be16_t
typedef uint32_t rte_be32_t
typedef uint64_t rte_be64_t
typedef uint16_t rte_le16_t
typedef uint32_t rte_le32_t
typedef uint64_t rte_le64_t</code></pre><h3>Functions</h3><pre><code>static uint16_t rte_bswap16 (uint16_t _x)
static uint32_t rte_bswap32 (uint32_t x)
static uint64_t rte_bswap64 (uint64_t x)
static rte_le16_t rte_cpu_to_le_16 (uint16_t x)
static rte_le32_t rte_cpu_to_le_32 (uint32_t x)
static rte_le64_t rte_cpu_to_le_64 (uint64_t x)
static rte_be16_t rte_cpu_to_be_16 (uint16_t x)
static rte_be32_t rte_cpu_to_be_32 (uint32_t x)
static rte_be64_t rte_cpu_to_be_64 (uint64_t x)
static uint16_t rte_le_to_cpu_16 (rte_le16_t x)
static uint32_t rte_le_to_cpu_32 (rte_le32_t x)
static uint64_t rte_le_to_cpu_64 (rte_le64_t x)
static uint16_t rte_be_to_cpu_16 (rte_be16_t x)
static uint32_t rte_be_to_cpu_32 (rte_be32_t x)
static uint64_t rte_be_to_cpu_64 (rte_be64_t x)</code></pre><h2>Detailed Description</h2>
<p>Byte Swap Operations</p>

<p>This file defines a generic API for byte swap operations. Part of the implementation is architecture-specific.</p>
<p>Definition in file <b>rte_byteorder.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint16_t <b>rte_be16_t</b></h3>
<p>16-bit big-endian value.</p>
<p>Definition at line <b>116</b> of file <b>rte_byteorder.h</b>.</p> <h3><b>typedef</b> uint32_t <b>rte_be32_t</b></h3>
<p>32-bit big-endian value.</p>
<p>Definition at line <b>117</b> of file <b>rte_byteorder.h</b>.</p> <h3><b>typedef</b> uint64_t <b>rte_be64_t</b></h3>
<p>64-bit big-endian value.</p>
<p>Definition at line <b>118</b> of file <b>rte_byteorder.h</b>.</p> <h3><b>typedef</b> uint16_t <b>rte_le16_t</b></h3>
<p>16-bit little-endian value.</p>
<p>Definition at line <b>119</b> of file <b>rte_byteorder.h</b>.</p> <h3><b>typedef</b> uint32_t <b>rte_le32_t</b></h3>
<p>32-bit little-endian value.</p>
<p>Definition at line <b>120</b> of file <b>rte_byteorder.h</b>.</p> <h3><b>typedef</b> uint64_t <b>rte_le64_t</b></h3>
<p>64-bit little-endian value.</p>
<p>Definition at line <b>121</b> of file <b>rte_byteorder.h</b>.</p> <h2>Function Documentation</h2> <h3>uint16_t rte_bswap16 (uint16_t _x) [static]</h3>
<p>Swap bytes in a 16-bit value.</p> <h3>uint32_t rte_bswap32 (uint32_t x) [static]</h3>
<p>Swap bytes in a 32-bit value.</p> <h3>uint64_t rte_bswap64 (uint64_t x) [static]</h3>
<p>Swap bytes in a 64-bit value.</p> <h3><b>rte_le16_t</b> rte_cpu_to_le_16 (uint16_t x) [static]</h3>
<p>Convert a 16-bit value from CPU order to little endian.</p> <h3><b>rte_le32_t</b> rte_cpu_to_le_32 (uint32_t x) [static]</h3>
<p>Convert a 32-bit value from CPU order to little endian.</p> <h3><b>rte_le64_t</b> rte_cpu_to_le_64 (uint64_t x) [static]</h3>
<p>Convert a 64-bit value from CPU order to little endian.</p> <h3><b>rte_be16_t</b> rte_cpu_to_be_16 (uint16_t x) [static]</h3>
<p>Convert a 16-bit value from CPU order to big endian.</p> <h3><b>rte_be32_t</b> rte_cpu_to_be_32 (uint32_t x) [static]</h3>
<p>Convert a 32-bit value from CPU order to big endian.</p> <h3><b>rte_be64_t</b> rte_cpu_to_be_64 (uint64_t x) [static]</h3>
<p>Convert a 64-bit value from CPU order to big endian.</p> <h3>uint16_t rte_le_to_cpu_16 (<b>rte_le16_t</b> x) [static]</h3>
<p>Convert a 16-bit value from little endian to CPU order.</p> <h3>uint32_t rte_le_to_cpu_32 (<b>rte_le32_t</b> x) [static]</h3>
<p>Convert a 32-bit value from little endian to CPU order.</p> <h3>uint64_t rte_le_to_cpu_64 (<b>rte_le64_t</b> x) [static]</h3>
<p>Convert a 64-bit value from little endian to CPU order.</p> <h3>uint16_t rte_be_to_cpu_16 (<b>rte_be16_t</b> x) [static]</h3>
<p>Convert a 16-bit value from big endian to CPU order.</p> <h3>uint32_t rte_be_to_cpu_32 (<b>rte_be32_t</b> x) [static]</h3>
<p>Convert a 32-bit value from big endian to CPU order.</p> <h3>uint64_t rte_be_to_cpu_64 (<b>rte_be64_t</b> x) [static]</h3>
<p>Convert a 64-bit value from big endian to CPU order.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
