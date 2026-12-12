---
title: "pcre2_pattern_convert(3)"
name: "pcre2_pattern_convert"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_pattern_convert/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 &#8211; Perl-compatible regular expressions (revised API)</p>
<h2>Synopsis</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_pattern_convert(PCRE2_SPTR pattern, PCRE2_SIZE length,
                          uint32_t options, PCRE2_UCHAR **buffer,
                          PCRE2_SIZE *blength, pcre2_convert_context *cvcontext);</code></pre>
<h2>Description</h2>
<p>This function is part of an experimental set of pattern conversion functions. It converts a foreign pattern (for example, a glob) into a PCRE2 regular expression pattern. Its arguments are:<br/>
&nbsp;&nbsp;<i>pattern</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The foreign pattern<br/>
&nbsp;&nbsp;<i>length</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The length of the input pattern or PCRE2_ZERO_TERMINATED<br/>
&nbsp;&nbsp;<i>options</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Option bits<br/>
&nbsp;&nbsp;<i>buffer</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pointer to pointer to output buffer, or NULL<br/>
&nbsp;&nbsp;<i>blength</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pointer to output length field<br/>
&nbsp;&nbsp;<i>cvcontext</i>&nbsp;&nbsp;&nbsp;Pointer to a convert context or NULL The length of the converted pattern (excluding the terminating zero) is returned via <i>blength</i>. If <i>buffer</i> is NULL, the function just returns the output length. If <i>buffer</i> points to a NULL pointer, heap memory is obtained for the converted pattern, using the allocator in the context if present (or else <code>malloc()</code>), and the field pointed to by <i>buffer</i> is updated. If <i>buffer</i> points to a non-NULL field, that must point to a buffer whose size is in the variable pointed to by <i>blength</i>. This value is updated. The option bits are:<br/>
&nbsp;&nbsp;PCRE2_CONVERT_UTF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Input is UTF<br/>
&nbsp;&nbsp;PCRE2_CONVERT_NO_UTF_CHECK&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not check UTF validity<br/>
&nbsp;&nbsp;PCRE2_CONVERT_POSIX_BASIC&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Convert POSIX basic pattern<br/>
&nbsp;&nbsp;PCRE2_CONVERT_POSIX_EXTENDED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Convert POSIX extended pattern<br/>
&nbsp;&nbsp;PCRE2_CONVERT_GLOB&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)&nbsp;Convert<br/>
&nbsp;&nbsp;PCRE2_CONVERT_GLOB_NO_WILD_SEPARATOR&nbsp;&nbsp;)&nbsp;&nbsp;&nbsp;various types<br/>
&nbsp;&nbsp;PCRE2_CONVERT_GLOB_NO_STARSTAR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;of glob The return value from <code>pcre2_pattern_convert()</code> is zero on success or a non-zero PCRE2 error code. The pattern conversion functions are described in the <code>pcre2convert</code> documentation. </p>
