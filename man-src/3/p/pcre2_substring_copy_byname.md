---
title: "pcre2_substring_copy_byname(3)"
name: "pcre2_substring_copy_byname"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_substring_copy_byname/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_substring_copy_byname(pcre2_match_data *match_data,
  PCRE2_SPTR name, PCRE2_UCHAR *buffer, PCRE2_SIZE *bufflen);</code></pre><h2>DESCRIPTION</h2>
<p>This is a convenience function for extracting a captured substring, identified by name, into a given buffer. The arguments are:</p>
<p> <br/> <i>match_data</i> The match data block for the match <br/> <i>name</i> Name of the required substring <br/> <i>buffer</i> Buffer to receive the string <br/> <i>bufflen</i> Length of buffer (code units)</p>
<p>The <i>bufflen</i> variable is updated to contain the length of the extracted string, excluding the trailing zero. The yield of the function is zero for success or one of the following error numbers:</p>
<p> <br/> PCRE2_ERROR_NOSUBSTRING there are no groups of that name <br/> PCRE2_ERROR_UNAVAILBLE the ovector was too small for that group <br/> PCRE2_ERROR_UNSET the group did not participate in the match <br/> PCRE2_ERROR_NOMEMORY the buffer is not big enough</p>
<p>If there is more than one group with the given name, the first one that is set is returned. In this situation PCRE2_ERROR_UNSET means that no group with the given name was set.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
