---
title: "rte_memcpy.h(3)"
name: "rte_memcpy-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_memcpy-h/"
description: "rte_memcpy.h"
---

<p>rte_memcpy.h</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>static void rte_mov16 (uint8_t *dst, const uint8_t *src)
static void rte_mov32 (uint8_t *dst, const uint8_t *src)
static void rte_mov48 (uint8_t *dst, const uint8_t *src)
static void rte_mov64 (uint8_t *dst, const uint8_t *src)
static void rte_mov128 (uint8_t *dst, const uint8_t *src)
static void rte_mov256 (uint8_t *dst, const uint8_t *src)
static void * rte_memcpy (void *dst, const void *src, size_t n)</code></pre><h2>Detailed Description</h2>
<p>Functions for vectorised implementation of memcpy().</p>
<p>Definition in file <b>rte_memcpy.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_mov16 (uint8_t * dst, const uint8_t * src) [inline], [static]</h3>
<p>Copy 16 bytes from one location to another using optimised instructions. The locations should not overlap.</p>

<p><b>Parameters</b></p>
<p><i>dst</i> Pointer to the destination of the data.
<br/>
<i>src</i> Pointer to the source data.</p> <h3>void rte_mov32 (uint8_t * dst, const uint8_t * src) [inline], [static]</h3>
<p>Copy 32 bytes from one location to another using optimised instructions. The locations should not overlap.</p>

<p><b>Parameters</b></p>
<p><i>dst</i> Pointer to the destination of the data.
<br/>
<i>src</i> Pointer to the source data.</p> <h3>void rte_mov48 (uint8_t * dst, const uint8_t * src) [inline], [static]</h3>
<p>Copy 48 bytes from one location to another using optimised instructions. The locations should not overlap.</p>

<p><b>Parameters</b></p>
<p><i>dst</i> Pointer to the destination of the data.
<br/>
<i>src</i> Pointer to the source data.</p> <h3>void rte_mov64 (uint8_t * dst, const uint8_t * src) [inline], [static]</h3>
<p>Copy 64 bytes from one location to another using optimised instructions. The locations should not overlap.</p>

<p><b>Parameters</b></p>
<p><i>dst</i> Pointer to the destination of the data.
<br/>
<i>src</i> Pointer to the source data.</p> <h3>void rte_mov128 (uint8_t * dst, const uint8_t * src) [inline], [static]</h3>
<p>Copy 128 bytes from one location to another using optimised instructions. The locations should not overlap.</p>

<p><b>Parameters</b></p>
<p><i>dst</i> Pointer to the destination of the data.
<br/>
<i>src</i> Pointer to the source data.</p> <h3>void rte_mov256 (uint8_t * dst, const uint8_t * src) [inline], [static]</h3>
<p>Copy 256 bytes from one location to another using optimised instructions. The locations should not overlap.</p>

<p><b>Parameters</b></p>
<p><i>dst</i> Pointer to the destination of the data.
<br/>
<i>src</i> Pointer to the source data.</p> <h3>void * rte_memcpy (void * dst, const void * src, size_t n) [static]</h3>
<p>Copy bytes from one location to another. The locations must not overlap.</p>

<p><b>Note</b></p>
<p>This is implemented as a macro, so it's address should not be taken and care is needed as parameter expressions may be evaluated multiple times.</p>
<p>For x86 platforms to enable the AVX-512 memcpy implementation, set -DRTE_MEMCPY_AVX512 macro in CFLAGS, or define the RTE_MEMCPY_AVX512 macro explicitly in the source file before including the rte_memcpy header file.</p> <p><b>Parameters</b></p>
<p><i>dst</i> Pointer to the destination of the data.
<br/>
<i>src</i> Pointer to the source data.
<br/>
<i>n</i> Number of bytes to copy.</p>
<p><b>Returns</b></p>
<p>Pointer to the destination data.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
