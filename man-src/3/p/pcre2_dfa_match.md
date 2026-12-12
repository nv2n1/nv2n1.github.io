---
title: "pcre2_dfa_match(3)"
name: "pcre2_dfa_match"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_dfa_match/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 &#8211; Perl-compatible regular expressions (revised API)</p>
<h2>Synopsis</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_dfa_match(const pcre2_code *code, PCRE2_SPTR subject,
                    PCRE2_SIZE length, PCRE2_SIZE startoffset,
                    uint32_t options, pcre2_match_data *match_data,
                    pcre2_match_context *mcontext,
                    int *workspace, PCRE2_SIZE wscount);</code></pre>
<h2>Description</h2>
<p>This function matches a compiled regular expression against a given subject string, using an alternative matching algorithm that scans the subject string just once (except when processing lookaround assertions). This function is <i>not</i> Perl-compatible (the Perl-compatible matching function is <code>pcre2_match()</code>). The arguments for this function are:<br/>
&nbsp;&nbsp;<i>code</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to the compiled pattern<br/>
&nbsp;&nbsp;<i>subject</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to the subject string<br/>
&nbsp;&nbsp;<i>length</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Length of the subject string<br/>
&nbsp;&nbsp;<i>startoffset</i>&nbsp;&nbsp;Offset in the subject at which to start matching<br/>
&nbsp;&nbsp;<i>options</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Option bits<br/>
&nbsp;&nbsp;<i>match_data</i>&nbsp;&nbsp;&nbsp;Points to a match data block, for results<br/>
&nbsp;&nbsp;<i>mcontext</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to a match context, or is NULL<br/>
&nbsp;&nbsp;<i>workspace</i>&nbsp;&nbsp;&nbsp;&nbsp;Points to a vector of ints used as working space<br/>
&nbsp;&nbsp;<i>wscount</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Number of elements in the vector For <code>pcre2_dfa_match()</code>, a match context is needed only if you want to set up a callout function or specify the heap limit or the match or the recursion depth limits. The <i>length</i> and <i>startoffset</i> values are code units, not characters. The options are:<br/>
&nbsp;&nbsp;PCRE2_ANCHORED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Match only at the first position<br/>
&nbsp;&nbsp;PCRE2_COPY_MATCHED_SUBJECT<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;On success, make a private subject copy<br/>
&nbsp;&nbsp;PCRE2_ENDANCHORED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pattern can match only at end of subject<br/>
&nbsp;&nbsp;PCRE2_NOTBOL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Subject is not the beginning of a line<br/>
&nbsp;&nbsp;PCRE2_NOTEOL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Subject is not the end of a line<br/>
&nbsp;&nbsp;PCRE2_NOTEMPTY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;An empty string is not a valid match<br/>
&nbsp;&nbsp;PCRE2_NOTEMPTY_ATSTART&nbsp;&nbsp;An empty string at the start of the subject<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;is not a valid match<br/>
&nbsp;&nbsp;PCRE2_NO_UTF_CHECK&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not check the subject for UTF<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;validity&nbsp;(only relevant if PCRE2_UTF<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;was set at compile time)<br/>
&nbsp;&nbsp;PCRE2_PARTIAL_HARD&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return PCRE2_ERROR_PARTIAL for a partial<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;match even if there is a full match<br/>
&nbsp;&nbsp;PCRE2_PARTIAL_SOFT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return PCRE2_ERROR_PARTIAL for a partial<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;match if no full matches are found<br/>
&nbsp;&nbsp;PCRE2_DFA_RESTART&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Restart after a partial match<br/>
&nbsp;&nbsp;PCRE2_DFA_SHORTEST&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return only the shortest match There are restrictions on what may appear in a pattern when using this matching function. Details are given in the <code>pcre2matching</code> documentation. For details of partial matching, see the <code>pcre2partial</code> page. There is a complete description of the PCRE2 native API in the <code>pcre2api</code> page and a description of the POSIX API in the <code>pcre2posix</code> page. </p>
