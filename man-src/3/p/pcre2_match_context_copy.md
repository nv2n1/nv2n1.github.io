---
title: "pcre2_match_context_copy(3)"
name: "pcre2_match_context_copy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_match_context_copy/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
pcre2_match_context *pcre2_match_context_copy(
  pcre2_match_context *mcontext);</code></pre><h2>DESCRIPTION</h2>
<p>This function makes a new copy of a match context, using the memory allocation function that was used for the original context. The result is NULL if the memory cannot be obtained.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
