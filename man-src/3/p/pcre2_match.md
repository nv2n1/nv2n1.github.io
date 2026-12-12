---
title: "pcre2_match(3)"
name: "pcre2_match"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_match/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 &#8211; Perl-compatible regular expressions (revised API)</p>
<h2>Synopsis</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_match(const pcre2_code *code, PCRE2_SPTR subject,
                PCRE2_SIZE length, PCRE2_SIZE startoffset,
                uint32_t options, pcre2_match_data *match_data,
                pcre2_match_context *mcontext);</code></pre>
<h2>Description</h2>
<p>This function matches a compiled regular expression against a given subject string, using a matching algorithm that is similar to Perl&#8217;s. It returns offsets to what it has matched and to captured substrings via the <code>match_data</code> block, which can be processed by functions with names that start with <code>pcre2_get_ovector_&#8230;()</code> or <code>pcre2_substring_&#8230;()</code>. The return from <code>pcre2_match()</code> is one more than the highest numbered capturing pair that has been set (for example, 1 if there are no captures), zero if the vector of offsets is too small, or a negative error code for no match and other errors. The function arguments are:<br/>
&nbsp;&nbsp;<i>code</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to the compiled pattern<br/>
&nbsp;&nbsp;<i>subject</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to the subject string<br/>
&nbsp;&nbsp;<i>length</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Length of the subject string<br/>
&nbsp;&nbsp;<i>startoffset</i>&nbsp;&nbsp;Offset in the subject at which to start matching<br/>
&nbsp;&nbsp;<i>options</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Option bits<br/>
&nbsp;&nbsp;<i>match_data</i>&nbsp;&nbsp;&nbsp;Points to a match data block, for results<br/>
&nbsp;&nbsp;<i>mcontext</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to a match context, or is NULL A match context is needed only if you want to:<br/>
&nbsp;&nbsp;Set up a callout function<br/>
&nbsp;&nbsp;Set a matching offset limit<br/>
&nbsp;&nbsp;Change the heap memory limit<br/>
&nbsp;&nbsp;Change the backtracking match limit<br/>
&nbsp;&nbsp;Change the backtracking depth limit<br/>
&nbsp;&nbsp;Set custom memory management specifically for the match The <i>length</i> and <i>startoffset</i> values are code units, not characters. The length may be given as PCRE2_ZERO_TERMINATED for a subject that is terminated by a binary zero code unit. The options are:<br/>
&nbsp;&nbsp;PCRE2_ANCHORED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Match only at the first position<br/>
&nbsp;&nbsp;PCRE2_COPY_MATCHED_SUBJECT<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;On success, make a private subject copy<br/>
&nbsp;&nbsp;PCRE2_ENDANCHORED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pattern can match only at end of subject<br/>
&nbsp;&nbsp;PCRE2_NOTBOL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Subject string is not the beginning of a line<br/>
&nbsp;&nbsp;PCRE2_NOTEOL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Subject string is not the end of a line<br/>
&nbsp;&nbsp;PCRE2_NOTEMPTY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;An empty string is not a valid match<br/>
&nbsp;&nbsp;PCRE2_NOTEMPTY_ATSTART&nbsp;&nbsp;An empty string at the start of the subject<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;is not a valid match<br/>
&nbsp;&nbsp;PCRE2_NO_JIT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not use JIT matching<br/>
&nbsp;&nbsp;PCRE2_NO_UTF_CHECK&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not check the subject for UTF<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;validity&nbsp;(only relevant if PCRE2_UTF<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;was set at compile time)<br/>
&nbsp;&nbsp;PCRE2_PARTIAL_HARD&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return PCRE2_ERROR_PARTIAL for a partial<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;match even if there is a full match<br/>
&nbsp;&nbsp;PCRE2_PARTIAL_SOFT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return PCRE2_ERROR_PARTIAL for a partial<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;match if no full matches are found For details of partial matching, see the <code>pcre2partial</code> page. There is a complete description of the PCRE2 native API in the <code>pcre2api</code> page and a description of the POSIX API in the <code>pcre2posix</code> page. </p>
