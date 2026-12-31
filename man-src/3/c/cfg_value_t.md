---

title: "cfg_value_t(3)"
name: "cfg_value_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cfg_value_t/"
description: "cfg_value_t – Data structure holding the value of a fundamental option value."
---

<p>cfg_value_t – Data structure holding the value of a fundamental option value.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;confuse.h&gt;</code></pre><h3>Data Fields</h3><p>long int number integer value int8_t i8 8-bit signed integer value int16_t i16 16-bit signed integer value int32_t i32 32-bit signed integer value int64_t i64 64-bit signed integer value uint8_t u8 8-bit unsigned integer value uint16_t u16 16-bit unsigned integer value uint32_t u32 32-bit unsigned integer value uint64_t u64 64-bit unsigned integer value double fpnumber floating point value cfg_bool_t boolean boolean value char * string string value cfg_t * section section value void * ptr user-defined value</p><h2>Detailed Description</h2>
<p>Data structure holding the value of a fundamental option value.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libConfuse from the source code.</p>
