---
title: "pcre2_serialize_decode(3)"
name: "pcre2_serialize_decode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_serialize_decode/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int32_t pcre2_serialize_decode(pcre2_code **codes,
  int32_t number_of_codes, const uint8_t *bytes,
  pcre2_general_context *gcontext);</code></pre><h2>DESCRIPTION</h2>
<p>This function decodes a serialized set of compiled patterns back into a list of individual patterns. This is possible only on a host that is running the same version of PCRE2, with the same code unit width, and the host must also have the same endianness, pointer width and PCRE2_SIZE type. The arguments for <b>pcre2_serialize_decode()</b> are:</p>
<p> <br/> <i>codes</i> pointer to a vector in which to build the list <br/> <i>number_of_codes</i> number of slots in the vector <br/> <i>bytes</i> the serialized byte stream <br/> <i>gcontext</i> pointer to a general context or NULL</p>
<p>The <i>bytes</i> argument must point to a block of data that was originally created by <b>pcre2_serialize_encode()</b>, though it may have been saved on disc or elsewhere in the meantime. If there are more codes in the serialized data than slots in the list, only those compiled patterns that will fit are decoded. The yield of the function is the number of decoded patterns, or one of the following negative error codes:</p>
<p> <br/> PCRE2_ERROR_BADDATA <i>number_of_codes</i> is zero or less <br/> PCRE2_ERROR_BADMAGIC mismatch of id bytes in <i>bytes</i> <br/> PCRE2_ERROR_BADMODE mismatch of variable unit size or PCRE version <br/> PCRE2_ERROR_NOMEMORY memory allocation failed <br/> PCRE2_ERROR_NULL <i>codes</i> or <i>bytes</i> is NULL</p>
<p>PCRE2_ERROR_BADMAGIC may mean that the data is corrupt, or that it was compiled on a system with different endianness.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the serialization functions in the <b>pcre2serialize</b> page.</p>
