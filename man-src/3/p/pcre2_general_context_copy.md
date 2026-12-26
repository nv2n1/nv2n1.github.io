---
title: "pcre2_general_context_copy(3)"
name: "pcre2_general_context_copy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_general_context_copy/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
pcre2_general_context *pcre2_general_context_copy(
  pcre2_general_context *gcontext);</code></pre><h2>DESCRIPTION</h2>
<p>This function makes a new copy of a general context, using the memory allocation functions in the context, if set, to get the necessary memory. Otherwise <b>malloc()</b> is used. The result is NULL if the memory cannot be obtained.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
