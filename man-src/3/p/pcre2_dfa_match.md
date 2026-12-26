---
title: "pcre2_dfa_match(3)"
name: "pcre2_dfa_match"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_dfa_match/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_dfa_match(const pcre2_code *code, PCRE2_SPTR subject,
  PCRE2_SIZE length, PCRE2_SIZE startoffset,
  uint32_t options, pcre2_match_data *match_data,
  pcre2_match_context *mcontext,
  int *workspace, PCRE2_SIZE wscount);</code></pre><h2>DESCRIPTION</h2>
<p>This function matches a compiled regular expression against a given subject string, using an alternative matching algorithm that scans the subject string just once (except when processing lookaround assertions). This function is <i>not</i> Perl-compatible (the Perl-compatible matching function is <b>pcre2_match()</b>). The arguments for this function are:</p>
<p> <br/> <i>code</i> Points to the compiled pattern <br/> <i>subject</i> Points to the subject string <br/> <i>length</i> Length of the subject string <br/> <i>startoffset</i> Offset in the subject at which to start matching <br/> <i>options</i> Option bits <br/> <i>match_data</i> Points to a match data block, for results <br/> <i>mcontext</i> Points to a match context, or is NULL <br/> <i>workspace</i> Points to a vector of ints used as working space <br/> <i>wscount</i> Number of elements in the vector</p>
<p>The size of output vector needed to contain all the results depends on the number of simultaneous matches, not on the number of parentheses in the pattern. Using <b>pcre2_match_data_create_from_pattern()</b> to create the match data block is therefore not advisable when using this function.</p>
<p>A match context is needed only if you want to set up a callout function or specify the heap limit or the match or the recursion depth limits. The <i>length</i> and <i>startoffset</i> values are code units, not characters. The options are:</p>
<p> <br/> PCRE2_ANCHORED Match only at the first position <br/> PCRE2_COPY_MATCHED_SUBJECT <br/> On success, make a private subject copy <br/> PCRE2_ENDANCHORED Pattern can match only at end of subject <br/> PCRE2_NOTBOL Subject is not the beginning of a line <br/> PCRE2_NOTEOL Subject is not the end of a line <br/> PCRE2_NOTEMPTY An empty string is not a valid match <br/> PCRE2_NOTEMPTY_ATSTART An empty string at the start of the subject <br/> is not a valid match <br/> PCRE2_NO_UTF_CHECK Do not check the subject for UTF <br/> validity (only relevant if PCRE2_UTF <br/> was set at compile time) <br/> PCRE2_PARTIAL_HARD Return PCRE2_ERROR_PARTIAL for a partial <br/> match even if there is a full match <br/> PCRE2_PARTIAL_SOFT Return PCRE2_ERROR_PARTIAL for a partial <br/> match if no full matches are found <br/> PCRE2_DFA_RESTART Restart after a partial match <br/> PCRE2_DFA_SHORTEST Return only the shortest match</p>
<p>There are restrictions on what may appear in a pattern when using this matching function. Details are given in the <b>pcre2matching</b> documentation. For details of partial matching, see the <b>pcre2partial</b> page. There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
