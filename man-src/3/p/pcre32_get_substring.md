---
title: "pcre32_get_substring(3)"
name: "pcre32_get_substring"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre32_get_substring/"
description: "PCRE – Perl-compatible regular expressions"
---

<p>PCRE &#8211; Perl-compatible regular expressions</p>
<h2>Synopsis</h2>
<pre><code>#include &lt;pcre.h&gt;
int pcre_get_substring(const char *subject, int *ovector,
                       int stringcount, int stringnumber,
                       const char **stringptr);
int pcre16_get_substring(PCRE_SPTR16 subject, int *ovector,
                         int stringcount, int stringnumber,
                         PCRE_SPTR16 *stringptr);
int pcre32_get_substring(PCRE_SPTR32 subject, int *ovector,
                         int stringcount, int stringnumber,
                         PCRE_SPTR32 *stringptr);</code></pre>
<h2>Description</h2>
<p>This is a convenience function for extracting a captured substring. The arguments are:<br/>
&nbsp;&nbsp;<i>subject</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Subject that has been successfully matched<br/>
&nbsp;&nbsp;<i>ovector</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Offset vector that&nbsp;<code>pcre[16|32]_exec()</code>&nbsp;used<br/>
&nbsp;&nbsp;<i>stringcount</i>&nbsp;&nbsp;&nbsp;Value returned by&nbsp;<code>pcre[16|32]_exec()</code><br/>
&nbsp;&nbsp;<i>stringnumber</i>&nbsp;&nbsp;Number of the required substring<br/>
&nbsp;&nbsp;<i>stringptr</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Where to put the string pointer The memory in which the substring is placed is obtained by calling <code>pcre[16|32]_malloc()</code>. The convenience function <code>pcre[16|32]_free_substring()</code> can be used to free it when it is no longer needed. The yield of the function is the length of the substring, PCRE_ERROR_NOMEMORY if sufficient memory could not be obtained, or PCRE_ERROR_NOSUBSTRING if the string number is invalid. There is a complete description of the PCRE native API in the <code>pcreapi</code> page and a description of the POSIX API in the <code>pcreposix</code> page. </p>
