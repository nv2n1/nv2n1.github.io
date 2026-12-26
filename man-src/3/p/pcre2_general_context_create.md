---
title: "pcre2_general_context_create(3)"
name: "pcre2_general_context_create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_general_context_create/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
pcre2_general_context *pcre2_general_context_create(
  void *(*private_malloc)(size_t, void *),
  void (*private_free)(void *, void *), void *memory_data);</code></pre><h2>DESCRIPTION</h2>
<p>This function creates and initializes a general context. The arguments define custom memory management functions and a data value that is passed to them when they are called. The <b>private_malloc()</b> function is used to get memory for the context. If either of the first two arguments is NULL, the system memory management function is used. The result is NULL if no memory could be obtained.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
