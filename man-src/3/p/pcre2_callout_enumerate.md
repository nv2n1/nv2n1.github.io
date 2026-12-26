---
title: "pcre2_callout_enumerate(3)"
name: "pcre2_callout_enumerate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_callout_enumerate/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_callout_enumerate(const pcre2_code *code,
  int (*callback)(pcre2_callout_enumerate_block *, void *),
  void *callout_data);</code></pre><h2>DESCRIPTION</h2>
<p>This function scans a compiled regular expression and calls the <i>callback()</i> function for each callout within the pattern. The yield of the function is zero for success and non-zero otherwise. The arguments are:</p>
<p> <br/> <i>code</i> Points to the compiled pattern <br/> <i>callback</i> The callback function <br/> <i>callout_data</i> User data that is passed to the callback</p>
<p>The <i>callback()</i> function is passed a pointer to a data block containing the following fields (not necessarily in this order):</p>
<p> <br/> uint32_t <i>version</i> Block version number <br/> uint32_t <i>callout_number</i> Number for numbered callouts <br/> PCRE2_SIZE <i>pattern_position</i> Offset to next item in pattern <br/> PCRE2_SIZE <i>next_item_length</i> Length of next item in pattern <br/> PCRE2_SIZE <i>callout_string_offset</i> Offset to string within pattern <br/> PCRE2_SIZE <i>callout_string_length</i> Length of callout string <br/> PCRE2_SPTR <i>callout_string</i> Points to callout string or is NULL</p>
<p>The second argument passed to the <b>callback()</b> function is the callout data that was passed to <b>pcre2_callout_enumerate()</b>. The <b>callback()</b> function must return zero for success. Any other value causes the pattern scan to stop, with the value being passed back as the result of <b>pcre2_callout_enumerate()</b>.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
