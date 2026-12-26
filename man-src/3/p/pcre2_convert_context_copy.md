---
title: "pcre2_convert_context_copy(3)"
name: "pcre2_convert_context_copy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_convert_context_copy/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
pcre2_convert_context *pcre2_convert_context_copy(
  pcre2_convert_context *cvcontext);</code></pre><h2>DESCRIPTION</h2>
<p>This function is part of an experimental set of pattern conversion functions. It makes a new copy of a convert context, using the memory allocation function that was used for the original context. The result is NULL if the memory cannot be obtained.</p>
<p>The pattern conversion functions are described in the <b>pcre2convert</b> documentation.</p>
