---
title: "mtp_LIBMTP_allowed_values_struct(3)"
name: "mtp_libmtp_allowed_values_struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_libmtp_allowed_values_struct/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmtp.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t u8max uint8_t u8min uint8_t u8step uint8_t * u8vals int8_t i8max int8_t i8min int8_t i8step int8_t * i8vals uint16_t u16max uint16_t u16min uint16_t u16step uint16_t * u16vals int16_t i16max int16_t i16min int16_t i16step int16_t * i16vals uint32_t u32max uint32_t u32min uint32_t u32step uint32_t * u32vals int32_t i32max int32_t i32min int32_t i32step int32_t * i32vals uint64_t u64max uint64_t u64min uint64_t u64step uint64_t * u64vals int64_t i64max int64_t i64min int64_t i64step int64_t * i64vals uint16_t num_entries LIBMTP_datatype_t datatype int is_range</p><h2>Detailed Description</h2>
<p>A data structure to hold allowed ranges of values</p> <h2>Field Documentation</h2> <h3><b>LIBMTP_datatype_t</b> LIBMTP_allowed_values_struct::datatype</h3>
<p>The datatype specifying which of the above is used</p>
<p>Referenced by <b>LIBMTP_destroy_allowed_values_t()</b>, and <b>LIBMTP_Get_Allowed_Property_Values()</b>.</p> <h3>int LIBMTP_allowed_values_struct::is_range</h3>
<p>Non zero for range, 0 for enum</p>
<p>Referenced by <b>LIBMTP_destroy_allowed_values_t()</b>, and <b>LIBMTP_Get_Allowed_Property_Values()</b>.</p> <h3>uint16_t LIBMTP_allowed_values_struct::num_entries</h3>
<p>Number of entries in the vals array</p>
<p>Referenced by <b>LIBMTP_Get_Allowed_Property_Values()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
