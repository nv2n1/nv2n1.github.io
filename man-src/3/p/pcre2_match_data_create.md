---
title: "pcre2_match_data_create(3)"
name: "pcre2_match_data_create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_match_data_create/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
pcre2_match_data *pcre2_match_data_create(uint32_t ovecsize,
  pcre2_general_context *gcontext);</code></pre><h2>DESCRIPTION</h2>
<p>This function creates a new match data block, which is used for holding the result of a match. The first argument specifies the number of pairs of offsets that are required. These form the &quot;output vector&quot; (ovector) within the match data block, and are used to identify the matched string and any captured substrings when matching with <b>pcre2_match()</b>, or a number of different matches at the same point when used with <b>pcre2_dfa_match()</b>. There is always one pair of offsets; if <b>ovecsize</b> is zero, it is treated as one.</p>
<p>The second argument points to a general context, for custom memory management, or is NULL for system memory management. The result of the function is NULL if the memory for the block could not be obtained.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
