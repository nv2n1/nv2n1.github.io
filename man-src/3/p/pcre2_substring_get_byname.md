---
title: "pcre2_substring_get_byname(3)"
name: "pcre2_substring_get_byname"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_substring_get_byname/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_substring_get_byname(pcre2_match_data *match_data,
  PCRE2_SPTR name, PCRE2_UCHAR **bufferptr, PCRE2_SIZE *bufflen);</code></pre><h2>DESCRIPTION</h2>
<p>This is a convenience function for extracting a captured substring by name into newly acquired memory. The arguments are:</p>
<p> <br/> <i>match_data</i> The match data for the match <br/> <i>name</i> Name of the required substring <br/> <i>bufferptr</i> Where to put the string pointer <br/> <i>bufflen</i> Where to put the string length</p>
<p>The memory in which the substring is placed is obtained by calling the same memory allocation function that was used for the match data block. The convenience function <b>pcre2_substring_free()</b> can be used to free it when it is no longer needed. The yield of the function is zero for success or one of the following error numbers:</p>
<p> <br/> PCRE2_ERROR_NOSUBSTRING there are no groups of that name <br/> PCRE2_ERROR_UNAVAILBLE the ovector was too small for that group <br/> PCRE2_ERROR_UNSET the group did not participate in the match <br/> PCRE2_ERROR_NOMEMORY memory could not be obtained</p>
<p>If there is more than one group with the given name, the first one that is set is returned. In this situation PCRE2_ERROR_UNSET means that no group with the given name was set.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
