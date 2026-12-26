---
title: "pcre2_get_ovector_pointer(3)"
name: "pcre2_get_ovector_pointer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_get_ovector_pointer/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
PCRE2_SIZE *pcre2_get_ovector_pointer(pcre2_match_data *match_data);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a pointer to the vector of offsets that forms part of the given match data block. The number of pairs can be found by calling <b>pcre2_get_ovector_count()</b>.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
