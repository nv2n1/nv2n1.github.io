---
title: "pcre2_set_recursion_limit(3)"
name: "pcre2_set_recursion_limit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_set_recursion_limit/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_set_recursion_limit(pcre2_match_context *mcontext,
  uint32_t value);</code></pre><h2>DESCRIPTION</h2>
<p>This function is obsolete and should not be used in new code. Use <b>pcre2_set_depth_limit()</b> instead.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
