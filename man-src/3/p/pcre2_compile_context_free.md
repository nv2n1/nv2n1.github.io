---
title: "pcre2_compile_context_free(3)"
name: "pcre2_compile_context_free"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_compile_context_free/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
void pcre2_compile_context_free(pcre2_compile_context *ccontext);</code></pre><h2>DESCRIPTION</h2>
<p>This function frees the memory occupied by a compile context, using the memory freeing function from the general context with which it was created, or <b>free()</b> if that was not set. If the argument is NULL, the function returns immediately without doing anything.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
