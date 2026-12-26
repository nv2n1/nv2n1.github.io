---
title: "pcre2_match(3)"
name: "pcre2_match"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_match/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_match(const pcre2_code *code, PCRE2_SPTR subject,
  PCRE2_SIZE length, PCRE2_SIZE startoffset,
  uint32_t options, pcre2_match_data *match_data,
  pcre2_match_context *mcontext);</code></pre><h2>DESCRIPTION</h2>
<p>This function matches a compiled regular expression against a given subject string, using a matching algorithm that is similar to Perl's. It returns offsets to what it has matched and to captured substrings via the <b>match_data</b> block, which can be processed by functions with names that start with <b>pcre2_get_ovector_...()</b> or <b>pcre2_substring_...()</b>. The return from <b>pcre2_match()</b> is one more than the highest numbered capturing pair that has been set (for example, 1 if there are no captures), zero if the vector of offsets is too small, or a negative error code for no match and other errors. The function arguments are:</p>
<p> <br/> <i>code</i> Points to the compiled pattern <br/> <i>subject</i> Points to the subject string <br/> <i>length</i> Length of the subject string <br/> <i>startoffset</i> Offset in the subject at which to start matching <br/> <i>options</i> Option bits <br/> <i>match_data</i> Points to a match data block, for results <br/> <i>mcontext</i> Points to a match context, or is NULL</p>
<p>A match context is needed only if you want to:</p>
<p> <br/> Set up a callout function <br/> Set a matching offset limit <br/> Change the heap memory limit <br/> Change the backtracking match limit <br/> Change the backtracking depth limit <br/> Set custom memory management specifically for the match</p>
<p>The <i>length</i> and <i>startoffset</i> values are code units, not characters. The length may be given as PCRE2_ZERO_TERMINATED for a subject that is terminated by a binary zero code unit. The options are:</p>
<p> <br/> PCRE2_ANCHORED Match only at the first position <br/> PCRE2_COPY_MATCHED_SUBJECT <br/> On success, make a private subject copy <br/> PCRE2_DISABLE_RECURSELOOP_CHECK <br/> Only useful in rare cases; use with care <br/> PCRE2_ENDANCHORED Pattern can match only at end of subject <br/> PCRE2_NOTBOL Subject string is not the beginning of a line <br/> PCRE2_NOTEOL Subject string is not the end of a line <br/> PCRE2_NOTEMPTY An empty string is not a valid match <br/> PCRE2_NOTEMPTY_ATSTART An empty string at the start of the subject <br/> is not a valid match <br/> PCRE2_NO_JIT Do not use JIT matching <br/> PCRE2_NO_UTF_CHECK Do not check the subject for UTF <br/> validity (only relevant if PCRE2_UTF <br/> was set at compile time) <br/> PCRE2_PARTIAL_HARD Return PCRE2_ERROR_PARTIAL for a partial <br/> match even if there is a full match <br/> PCRE2_PARTIAL_SOFT Return PCRE2_ERROR_PARTIAL for a partial <br/> match if no full matches are found</p>
<p>For details of partial matching, see the <b>pcre2partial</b> page. There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
