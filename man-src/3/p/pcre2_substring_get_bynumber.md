---
title: "pcre2_substring_get_bynumber(3)"
name: "pcre2_substring_get_bynumber"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_substring_get_bynumber/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 &#8211; Perl-compatible regular expressions (revised API)</p>
<h2>Synopsis</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_substring_get_bynumber(pcre2_match_data *match_data,
                                 uint32_t number, PCRE2_UCHAR **bufferptr, PCRE2_SIZE *bufflen);</code></pre>
<h2>Description</h2>
<p>This is a convenience function for extracting a captured substring by number into newly acquired memory. The arguments are:<br/>
&nbsp;&nbsp;<i>match_data</i>&nbsp;&nbsp;&nbsp;&nbsp;The match data for the match<br/>
&nbsp;&nbsp;<i>number</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Number of the required substring<br/>
&nbsp;&nbsp;<i>bufferptr</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Where to put the string pointer<br/>
&nbsp;&nbsp;<i>bufflen</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Where to put the string length The memory in which the substring is placed is obtained by calling the same memory allocation function that was used for the match data block. The convenience function <code>pcre2_substring_free()</code> can be used to free it when it is no longer needed. The yield of the function is zero for success or one of the following error numbers:<br/>
&nbsp;&nbsp;PCRE2_ERROR_NOSUBSTRING&nbsp;&nbsp;&nbsp;there are no groups of that number<br/>
&nbsp;&nbsp;PCRE2_ERROR_UNAVAILBLE&nbsp;&nbsp;&nbsp;&nbsp;the ovector was too small for that group<br/>
&nbsp;&nbsp;PCRE2_ERROR_UNSET&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the group did not participate in the match<br/>
&nbsp;&nbsp;PCRE2_ERROR_NOMEMORY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;memory could not be obtained There is a complete description of the PCRE2 native API in the <code>pcre2api</code> page and a description of the POSIX API in the <code>pcre2posix</code> page. </p>
