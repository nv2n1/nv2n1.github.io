---
title: "pcre2_substring_copy_bynumber(3)"
name: "pcre2_substring_copy_bynumber"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_substring_copy_bynumber/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_substring_copy_bynumber(pcre2_match_data *match_data,
  uint32_t number, PCRE2_UCHAR *buffer,
  PCRE2_SIZE *bufflen);</code></pre><h2>DESCRIPTION</h2>
<p>This is a convenience function for extracting a captured substring into a given buffer. The arguments are:</p>
<p> <br/> <i>match_data</i> The match data block for the match <br/> <i>number</i> Number of the required substring <br/> <i>buffer</i> Buffer to receive the string <br/> <i>bufflen</i> Length of buffer</p>
<p>The <i>bufflen</i> variable is updated with the length of the extracted string, excluding the terminating zero. The yield of the function is zero for success or one of the following error numbers:</p>
<p> <br/> PCRE2_ERROR_NOSUBSTRING there are no groups of that number <br/> PCRE2_ERROR_UNAVAILBLE the ovector was too small for that group <br/> PCRE2_ERROR_UNSET the group did not participate in the match <br/> PCRE2_ERROR_NOMEMORY the buffer is too small</p>

<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
