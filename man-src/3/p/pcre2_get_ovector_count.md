---
title: "pcre2_get_ovector_count(3)"
name: "pcre2_get_ovector_count"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_get_ovector_count/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
uint32_t pcre2_get_ovector_count(pcre2_match_data *match_data);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the number of pairs of offsets in the ovector that forms part of the given match data block.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
