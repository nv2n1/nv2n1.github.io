---
title: "pcre2_serialize_encode(3)"
name: "pcre2_serialize_encode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_serialize_encode/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int32_t pcre2_serialize_encode(const pcre2_code **codes,
  int32_t number_of_codes, uint8_t **serialized_bytes,
  PCRE2_SIZE *serialized_size, pcre2_general_context *gcontext);</code></pre><h2>DESCRIPTION</h2>
<p>This function encodes a list of compiled patterns into a byte stream that can be saved on disc or elsewhere. Note that this is not an abstract format like Java or .NET. Conversion of the byte stream back into usable compiled patterns can only happen on a host that is running the same version of PCRE2, with the same code unit width, and the host must also have the same endianness, pointer width and PCRE2_SIZE type. The arguments for <b>pcre2_serialize_encode()</b> are:</p>
<p> <br/> <i>codes</i> pointer to a vector containing the list <br/> <i>number_of_codes</i> number of slots in the vector <br/> <i>serialized_bytes</i> set to point to the serialized byte stream <br/> <i>serialized_size</i> set to the number of bytes in the byte stream <br/> <i>gcontext</i> pointer to a general context or NULL</p>
<p>The context argument is used to obtain memory for the byte stream. When the serialized data is no longer needed, it must be freed by calling <b>pcre2_serialize_free()</b>. The yield of the function is the number of serialized patterns, or one of the following negative error codes:</p>
<p> <br/> PCRE2_ERROR_BADDATA <i>number_of_codes</i> is zero or less <br/> PCRE2_ERROR_BADMAGIC mismatch of id bytes in one of the patterns <br/> PCRE2_ERROR_MEMORY memory allocation failed <br/> PCRE2_ERROR_MIXEDTABLES the patterns do not all use the same tables <br/> PCRE2_ERROR_NULL an argument other than <i>gcontext</i> is NULL</p>
<p>PCRE2_ERROR_BADMAGIC means either that a pattern's code has been corrupted, or that a slot in the vector does not point to a compiled pattern.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the serialization functions in the <b>pcre2serialize</b> page.</p>
