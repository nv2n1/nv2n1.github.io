---
title: "pcre2_set_max_varlookbehind(3)"
name: "pcre2_set_max_varlookbehind"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_set_max_varlookbehind/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_set_max_varlookbehind(pcre2_compile_context *ccontext,
  uint32_t value);</code></pre><h2>DESCRIPTION</h2>
<p>This sets a maximum length for the number of characters matched by a variable-length lookbehind assertion. The default is set when PCRE2 is built, with the ultimate default being 255, the same as Perl. Lookbehind assertions without a bounding length are not supported. The result is always zero.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
