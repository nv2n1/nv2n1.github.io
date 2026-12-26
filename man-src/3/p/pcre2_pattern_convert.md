---
title: "pcre2_pattern_convert(3)"
name: "pcre2_pattern_convert"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_pattern_convert/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_pattern_convert(PCRE2_SPTR pattern, PCRE2_SIZE length,
  uint32_t options, PCRE2_UCHAR **buffer,
  PCRE2_SIZE *blength, pcre2_convert_context *cvcontext);</code></pre><h2>DESCRIPTION</h2>
<p>This function is part of an experimental set of pattern conversion functions. It converts a foreign pattern (for example, a glob) into a PCRE2 regular expression pattern. Its arguments are:</p>
<p> <br/> <i>pattern</i> The foreign pattern <br/> <i>length</i> The length of the input pattern or PCRE2_ZERO_TERMINATED <br/> <i>options</i> Option bits <br/> <i>buffer</i> Pointer to pointer to output buffer, or NULL <br/> <i>blength</i> Pointer to output length field <br/> <i>cvcontext</i> Pointer to a convert context or NULL</p>
<p>The length of the converted pattern (excluding the terminating zero) is returned via <i>blength</i>. If <i>buffer</i> is NULL, the function just returns the output length. If <i>buffer</i> points to a NULL pointer, heap memory is obtained for the converted pattern, using the allocator in the context if present (or else <b>malloc()</b>), and the field pointed to by <i>buffer</i> is updated. If <i>buffer</i> points to a non-NULL field, that must point to a buffer whose size is in the variable pointed to by <i>blength</i>. This value is updated.</p>
<p>The option bits are:</p>
<p> <br/> PCRE2_CONVERT_UTF Input is UTF <br/> PCRE2_CONVERT_NO_UTF_CHECK Do not check UTF validity <br/> PCRE2_CONVERT_POSIX_BASIC Convert POSIX basic pattern <br/> PCRE2_CONVERT_POSIX_EXTENDED Convert POSIX extended pattern <br/> PCRE2_CONVERT_GLOB ) Convert <br/> PCRE2_CONVERT_GLOB_NO_WILD_SEPARATOR ) various types <br/> PCRE2_CONVERT_GLOB_NO_STARSTAR ) of glob</p>
<p>The return value from <b>pcre2_pattern_convert()</b> is zero on success or a non-zero PCRE2 error code.</p>
<p>The pattern conversion functions are described in the <b>pcre2convert</b> documentation.</p>
