---
title: "rte_vect_get_max_simd_bitwidth(3)"
name: "rte_vect_get_max_simd_bitwidth"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vect_get_max_simd_bitwidth/"
description: "rte_vect.h"
---

<p>rte_vect.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;</code></pre><h3>Typedefs</h3><pre><code>typedef uint8_t rte_v64u8_t
typedef uint16_t rte_v64u16_t
typedef uint32_t rte_v64u32_t
typedef uint8_t rte_v128u8_t
typedef uint16_t rte_v128u16_t
typedef uint32_t rte_v128u32_t
typedef uint64_t rte_v128u64_t
typedef uint8_t rte_v256u8_t
typedef uint16_t rte_v256u16_t
typedef uint32_t rte_v256u32_t
typedef uint64_t rte_v256u64_t
typedef int8_t rte_v64s8_t
typedef int16_t rte_v64s16_t
typedef int32_t rte_v64s32_t
typedef int8_t rte_v128s8_t
typedef int16_t rte_v128s16_t
typedef int32_t rte_v128s32_t
typedef int64_t rte_v128s64_t
typedef int8_t rte_v256s8_t
typedef int16_t rte_v256s16_t
typedef int32_t rte_v256s32_t
typedef int64_t rte_v256s64_t</code></pre><h3>Enumerations</h3><p>enum rte_vect_max_simd { RTE_VECT_SIMD_DISABLED = 64, RTE_VECT_SIMD_128 = 128, RTE_VECT_SIMD_256 = 256, RTE_VECT_SIMD_512 = 512, RTE_VECT_SIMD_MAX = INT16_MAX + 1 }</p><h3>Functions</h3><pre><code>uint16_t rte_vect_get_max_simd_bitwidth (void)
int rte_vect_set_max_simd_bitwidth (uint16_t bitwidth)</code></pre><h2>Detailed Description</h2>
<p>SIMD vector types and control</p>

<p>This file defines types to use vector instructions with generic C code and APIs to enable the code using them.</p>
<p>Definition in file <b>rte_vect.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> uint8_t <b>rte_v64u8_t</b></h3>
<p>64 bits vector size to use with unsigned 8 bits elements.</p>

<p>a = (<b>rte_v64u8_t</b>){ a0, a1, a2, a3, a4, a5, a6, a7 }</p>
<p>Definition at line <b>31</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> uint16_t <b>rte_v64u16_t</b></h3>
<p>64 bits vector size to use with unsigned 16 bits elements.</p>

<p>a = (<b>rte_v64u16_t</b>){ a0, a1, a2, a3 }</p>
<p>Definition at line <b>38</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> uint32_t <b>rte_v64u32_t</b></h3>
<p>64 bits vector size to use with unsigned 32 bits elements.</p>

<p>a = (<b>rte_v64u32_t</b>){ a0, a1 }</p>
<p>Definition at line <b>45</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> uint8_t <b>rte_v128u8_t</b></h3>
<p>128 bits vector size to use with unsigned 8 bits elements.</p>

<p>a = (<b>rte_v128u8_t</b>){ a00, a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13, a14, a15 }</p>
<p>Definition at line <b>53</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> uint16_t <b>rte_v128u16_t</b></h3>
<p>128 bits vector size to use with unsigned 16 bits elements.</p>

<p>a = (<b>rte_v128u16_t</b>){ a0, a1, a2, a3, a4, a5, a6, a7 }</p>
<p>Definition at line <b>60</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> uint32_t <b>rte_v128u32_t</b></h3>
<p>128 bits vector size to use with unsigned 32 bits elements.</p>

<p>a = (<b>rte_v128u32_t</b>){ a0, a1, a2, a3 }</p>
<p>Definition at line <b>67</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> uint64_t <b>rte_v128u64_t</b></h3>
<p>128 bits vector size to use with unsigned 64 bits elements.</p>

<p>a = (<b>rte_v128u64_t</b>){ a0, a1 }</p>
<p>Definition at line <b>74</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> uint8_t <b>rte_v256u8_t</b></h3>
<p>256 bits vector size to use with unsigned 8 bits elements.</p>

<p>a = (<b>rte_v256u8_t</b>){ a00, a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20, a21, a22, a23, a24, a25, a26, a27, a28, a29, a30, a31 }</p>
<p>Definition at line <b>84</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> uint16_t <b>rte_v256u16_t</b></h3>
<p>256 bits vector size to use with unsigned 16 bits elements.</p>

<p>a = (<b>rte_v256u16_t</b>){ a00, a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13, a14, a15 }</p>
<p>Definition at line <b>92</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> uint32_t <b>rte_v256u32_t</b></h3>
<p>256 bits vector size to use with unsigned 32 bits elements.</p>

<p>a = (<b>rte_v256u32_t</b>){ a0, a1, a2, a3, a4, a5, a6, a7 }</p>
<p>Definition at line <b>99</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> uint64_t <b>rte_v256u64_t</b></h3>
<p>256 bits vector size to use with unsigned 64 bits elements.</p>

<p>a = (<b>rte_v256u64_t</b>){ a0, a1, a2, a3 }</p>
<p>Definition at line <b>106</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> int8_t <b>rte_v64s8_t</b></h3>
<p>64 bits vector size to use with 8 bits elements.</p>

<p>a = (<b>rte_v64s8_t</b>){ a0, a1, a2, a3, a4, a5, a6, a7 }</p>
<p>Definition at line <b>116</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> int16_t <b>rte_v64s16_t</b></h3>
<p>64 bits vector size to use with 16 bits elements.</p>

<p>a = (<b>rte_v64s16_t</b>){ a0, a1, a2, a3 }</p>
<p>Definition at line <b>123</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> int32_t <b>rte_v64s32_t</b></h3>
<p>64 bits vector size to use with 32 bits elements.</p>

<p>a = (<b>rte_v64s32_t</b>){ a0, a1 }</p>
<p>Definition at line <b>130</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> int8_t <b>rte_v128s8_t</b></h3>
<p>128 bits vector size to use with 8 bits elements.</p>

<p>a = (<b>rte_v128s8_t</b>){ a00, a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13, a14, a15 }</p>
<p>Definition at line <b>138</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> int16_t <b>rte_v128s16_t</b></h3>
<p>128 bits vector size to use with 16 bits elements.</p>

<p>a = (<b>rte_v128s16_t</b>){ a0, a1, a2, a3, a4, a5, a6, a7 }</p>
<p>Definition at line <b>145</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> int32_t <b>rte_v128s32_t</b></h3>
<p>128 bits vector size to use with 32 bits elements.</p>

<p>a = (<b>rte_v128s32_t</b>){ a0, a1, a2, a3 }</p>
<p>Definition at line <b>152</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> int64_t <b>rte_v128s64_t</b></h3>
<p>128 bits vector size to use with 64 bits elements.</p>

<p>a = (<b>rte_v128s64_t</b>){ a1, a2 }</p>
<p>Definition at line <b>159</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> int8_t <b>rte_v256s8_t</b></h3>
<p>256 bits vector size to use with 8 bits elements.</p>

<p>a = (<b>rte_v256s8_t</b>){ a00, a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20, a21, a22, a23, a24, a25, a26, a27, a28, a29, a30, a31 }</p>
<p>Definition at line <b>169</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> int16_t <b>rte_v256s16_t</b></h3>
<p>256 bits vector size to use with 16 bits elements.</p>

<p>a = (<b>rte_v256s16_t</b>){ a00, a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13, a14, a15 }</p>
<p>Definition at line <b>177</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> int32_t <b>rte_v256s32_t</b></h3>
<p>256 bits vector size to use with 32 bits elements.</p>

<p>a = (<b>rte_v256s32_t</b>){ a0, a1, a2, a3, a4, a5, a6, a7 }</p>
<p>Definition at line <b>184</b> of file <b>rte_vect.h</b>.</p> <h3><b>typedef</b> int64_t <b>rte_v256s64_t</b></h3>
<p>256 bits vector size to use with 64 bits elements.</p>

<p>a = (<b>rte_v256s64_t</b>){ a0, a1, a2, a3 }</p>
<p>Definition at line <b>191</b> of file <b>rte_vect.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_vect_max_simd</b></h3>
<p>The max SIMD bitwidth value to limit vector path selection.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_VECT_SIMD_DISABLED </i></b></dt> 
<dd>Limits path selection to scalar, disables all vector paths.</dd> 
<dt><b><i>RTE_VECT_SIMD_128 </i></b></dt> 
<dd>Limits path selection to SSE/NEON/Altivec or below.</dd> 
<dt><b><i>RTE_VECT_SIMD_256 </i></b></dt> 
<dd>Limits path selection to AVX2 or below.</dd> 
<dt><b><i>RTE_VECT_SIMD_512 </i></b></dt> 
<dd>Limits path selection to AVX512 or below.</dd> 
<dt><b><i>RTE_VECT_SIMD_MAX </i></b></dt> 
<dd>Disables limiting by max SIMD bitwidth, allows all suitable paths. This value is used as it is a large number and a power of 2.</dd>
</dl>
<p>Definition at line <b>198</b> of file <b>rte_vect.h</b>.</p> <h2>Function Documentation</h2> <h3>uint16_t rte_vect_get_max_simd_bitwidth (void )</h3>
<p>Get the supported SIMD bitwidth.</p>

<p><b>Returns</b></p>
<p>uint16_t bitwidth.</p> <h3>int rte_vect_set_max_simd_bitwidth (uint16_t bitwidth)</h3>
<p>Set the supported SIMD bitwidth. This API should only be called once at initialization, before EAL init.</p>

<p><b>Parameters</b></p>
<p><i>bitwidth</i> uint16_t bitwidth.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>-EINVAL on invalid bitwidth parameter.</li> <li>-EPERM if bitwidth is forced.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
