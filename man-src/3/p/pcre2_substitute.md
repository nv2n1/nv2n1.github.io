---

title: "pcre2_substitute(3)"
name: "pcre2_substitute"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_substitute/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 – Perl-compatible regular expressions (revised API)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcre2.h&gt;
int pcre2_substitute(const pcre2_code *code, PCRE2_SPTR subject,
  PCRE2_SIZE length, PCRE2_SIZE startoffset,
  uint32_t options, pcre2_match_data *match_data,
  pcre2_match_context *mcontext, PCRE2_SPTR replacement,
  PCRE2_SIZE rlength, PCRE2_UCHAR *outputbuffer,
  PCRE2_SIZE *outlengthptr);</code></pre><h2>DESCRIPTION</h2>
<p>This function matches a compiled regular expression against a given subject string, using a matching algorithm that is similar to Perl's. It then makes a copy of the subject, substituting a replacement string for what was matched. Its arguments are:</p>
<p> <br/> <i>code</i> Points to the compiled pattern <br/> <i>subject</i> Points to the subject string <br/> <i>length</i> Length of the subject string <br/> <i>startoffset</i> Offset in the subject at which to start matching <br/> <i>options</i> Option bits <br/> <i>match_data</i> Points to a match data block, or is NULL <br/> <i>mcontext</i> Points to a match context, or is NULL <br/> <i>replacement</i> Points to the replacement string <br/> <i>rlength</i> Length of the replacement string <br/> <i>outputbuffer</i> Points to the output buffer <br/> <i>outlengthptr</i> Points to the length of the output buffer</p>
<p>A match data block is needed only if you want to inspect the data from the final match that is returned in that block or if PCRE2_SUBSTITUTE_MATCHED is set. A match context is needed only if you want to:</p>
<p> <br/> Set up a callout function <br/> Set a matching offset limit <br/> Change the backtracking match limit <br/> Change the backtracking depth limit <br/> Set custom memory management in the match context</p>
<p>The <i>length</i>, <i>startoffset</i> and <i>rlength</i> values are code units, not characters, as is the contents of the variable pointed at by <i>outlengthptr</i>. This variable must contain the length of the output buffer when the function is called. If the function is successful, the value is changed to the length of the new string, excluding the trailing zero that is automatically added.</p>
<p>The subject and replacement lengths can be given as PCRE2_ZERO_TERMINATED for zero-terminated strings. The options are:</p>
<p> <br/> PCRE2_ANCHORED Match only at the first position <br/> PCRE2_ENDANCHORED Match only at end of subject <br/> PCRE2_NOTBOL Subject is not the beginning of a <br/> line <br/> PCRE2_NOTEOL Subject is not the end of a line <br/> PCRE2_NOTEMPTY An empty string is not a <br/> valid match <br/> PCRE2_NOTEMPTY_ATSTART An empty string at the start of <br/> the subject is not a valid match <br/> PCRE2_NO_JIT Do not use JIT matching <br/> PCRE2_NO_UTF_CHECK Do not check for UTF validity in <br/> the subject or replacement <br/> (only relevant if PCRE2_UTF was <br/> set at compile time) <br/> PCRE2_SUBSTITUTE_EXTENDED Do extended replacement processing <br/> PCRE2_SUBSTITUTE_GLOBAL Replace all occurrences in the <br/> subject <br/> PCRE2_SUBSTITUTE_LITERAL The replacement string is literal <br/> PCRE2_SUBSTITUTE_MATCHED Use pre-existing match data for <br/> first match <br/> PCRE2_SUBSTITUTE_OVERFLOW_LENGTH If overflow, compute needed length <br/> PCRE2_SUBSTITUTE_REPLACEMENT_ONLY Return only replacement string(s) <br/> PCRE2_SUBSTITUTE_UNKNOWN_UNSET Treat unknown group as unset <br/> PCRE2_SUBSTITUTE_UNSET_EMPTY Simple unset insert = empty string</p>
<p>If PCRE2_SUBSTITUTE_LITERAL is set, PCRE2_SUBSTITUTE_EXTENDED, PCRE2_SUBSTITUTE_UNKNOWN_UNSET, and PCRE2_SUBSTITUTE_UNSET_EMPTY are ignored.</p>
<p>If PCRE2_SUBSTITUTE_MATCHED is set, <i>match_data</i> must be non-NULL; its contents must be the result of a call to <b>pcre2_match()</b> using the same pattern and subject.</p>
<p>The function returns the number of substitutions, which may be zero if there are no matches. The result may be greater than one only when PCRE2_SUBSTITUTE_GLOBAL is set. In the event of an error, a negative error code is returned.</p>
<p>There is a complete description of the PCRE2 native API in the <b>pcre2api</b> page and a description of the POSIX API in the <b>pcre2posix</b> page.</p>
