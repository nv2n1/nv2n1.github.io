---

title: "pcre2_substitute(3)"
name: "pcre2_substitute"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_substitute/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 &#8211; Perl-compatible regular expressions (revised API) </p>

<p> <code>#include &lt;pcre2.h&gt;</code> </p>
<pre><code>
 int pcre2_substitute(const pcre2_code *  code , PCRE2_SPTR subject ,
   PCRE2_SIZE  length , PCRE2_SIZE startoffset ,
   uint32_t  options , pcre2_match_data * match_data ,
   pcre2_match_context *  mcontext , PCRE2_SPTR replacement ,
   PCRE2_SIZE  rlength , PCRE2_UCHAR * outputbuffer ,
   PCRE2_SIZE *  outlengthptr );
</code></pre>
<h2>DESCRIPTION</h2>
<p>This function matches a compiled regular expression against a given subject string, using a matching algorithm that is similar to Perl&#8217;s. It then makes a copy of the subject, substituting a replacement string for what was matched. Its arguments are: </p>
<p> <br/>
&nbsp;&nbsp;<i>code</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to the compiled pattern <br/>
&nbsp;&nbsp;<i>subject</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to the subject string <br/>
&nbsp;&nbsp;<i>length</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Length of the subject string <br/>
&nbsp;&nbsp;<i>startoffset</i>&nbsp;&nbsp;&nbsp;Offset in the subject at which to start matching <br/>
&nbsp;&nbsp;<i>options</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Option bits <br/>
&nbsp;&nbsp;<i>match_data</i>&nbsp;&nbsp;&nbsp;&nbsp;Points to a match data block, or is NULL <br/>
&nbsp;&nbsp;<i>mcontext</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to a match context, or is NULL <br/>
&nbsp;&nbsp;<i>replacement</i>&nbsp;&nbsp;&nbsp;Points to the replacement string <br/>
&nbsp;&nbsp;<i>rlength</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Length of the replacement string <br/>
&nbsp;&nbsp;<i>outputbuffer</i>&nbsp;&nbsp;Points to the output buffer <br/>
&nbsp;&nbsp;<i>outlengthptr</i>&nbsp;&nbsp;Points to the length of the output buffer </p>
<p>A match data block is needed only if you want to inspect the data from the match that is returned in that block. A match context is needed only if you want to: </p>
<p> <br/>
&nbsp;&nbsp;Set up a callout function <br/>
&nbsp;&nbsp;Set a matching offset limit <br/>
&nbsp;&nbsp;Change the backtracking match limit <br/>
&nbsp;&nbsp;Change the backtracking depth limit <br/>
&nbsp;&nbsp;Set custom memory management in the match context </p>
<p>The <i>length</i>, <i>startoffset</i> and <i>rlength</i> values are code units, not characters, as is the contents of the variable pointed at by <i>outlengthptr</i>, which is updated to the actual length of the new string. The subject and replacement lengths can be given as PCRE2_ZERO_TERMINATED for zero-terminated strings. The options are: </p>
<p> <br/>
&nbsp;&nbsp;PCRE2_ANCHORED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Match only at the first position <br/>
&nbsp;&nbsp;PCRE2_ENDANCHORED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pattern can match only at end of subject <br/>
&nbsp;&nbsp;PCRE2_NOTBOL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Subject is not the beginning of a line <br/>
&nbsp;&nbsp;PCRE2_NOTEOL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Subject is not the end of a line <br/>
&nbsp;&nbsp;PCRE2_NOTEMPTY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;An empty string is not a valid match <br/>
&nbsp;&nbsp;PCRE2_NOTEMPTY_ATSTART&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;An empty string at the start of the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;subject is not a valid match <br/>
&nbsp;&nbsp;PCRE2_NO_JIT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not use JIT matching <br/>
&nbsp;&nbsp;PCRE2_NO_UTF_CHECK&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not check the subject or replacement <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for UTF validity&nbsp;(only relevant if <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE2_UTF was set at compile time) <br/>
&nbsp;&nbsp;PCRE2_SUBSTITUTE_EXTENDED&nbsp;&nbsp;Do extended replacement processing <br/>
&nbsp;&nbsp;PCRE2_SUBSTITUTE_GLOBAL&nbsp;&nbsp;&nbsp;&nbsp;Replace all occurrences in the subject <br/>
&nbsp;&nbsp;PCRE2_SUBSTITUTE_OVERFLOW_LENGTH&nbsp;&nbsp;If overflow, compute needed length <br/>
&nbsp;&nbsp;PCRE2_SUBSTITUTE_UNKNOWN_UNSET&nbsp;&nbsp;Treat unknown group as unset <br/>
&nbsp;&nbsp;PCRE2_SUBSTITUTE_UNSET_EMPTY&nbsp;&nbsp;Simple unset insert&nbsp;=&nbsp;empty string </p>
<p>The function returns the number of substitutions, which may be zero if there were no matches. The result can be greater than one only when PCRE2_SUBSTITUTE_GLOBAL is set. In the event of an error, a negative error code is returned. </p>
<p>There is a complete description of the PCRE2 native API in the <code>pcre2api</code> page and a description of the POSIX API in the <code>pcre2posix</code> page. </p>
