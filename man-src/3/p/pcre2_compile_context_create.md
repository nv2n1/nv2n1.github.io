---
title: "pcre2_compile_context_create(3)"
name: "pcre2_compile_context_create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_compile_context_create/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
pcre2_compile_context *pcre2_compile_context_create(
  pcre2_general_context *gcontext);</code></pre><h2>DESCRIPTION</h2>
<p>This function creates and initializes a new compile context. If its argument is NULL, <b>malloc()</b> is used to get the necessary memory; otherwise the memory allocation function within the general context is used. The result is NULL if the memory could not be obtained.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
