---
title: "pcre2_get_match_data_heapframes_size(3)"
name: "pcre2_get_match_data_heapframes_size"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_get_match_data_heapframes_size/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
PCRE2_SIZE pcre2_get_match_data_heapframes_size(
  pcre2_match_data *match_data);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the size, in bytes, of the heapframes data block that is owned by its argument.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
