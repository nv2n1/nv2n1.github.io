---
title: "pcre16_dfa_exec(3)"
name: "pcre16_dfa_exec"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre16_dfa_exec/"
description: "PCRE – Perl-compatible regular expressions"
---

<p>PCRE &#8211; Perl-compatible regular expressions</p>
<h2>Synopsis</h2>
<pre><code>#include &lt;pcre.h&gt;
int pcre_dfa_exec(const pcre *code, const pcre_extra *extra,
                  const char *subject, int length, int startoffset,
                  int options, int *ovector, int ovecsize,
                  int *workspace, int wscount);
int pcre16_dfa_exec(const pcre16 *code, const pcre16_extra *extra,
                    PCRE_SPTR16 subject, int length, int startoffset,
                    int options, int *ovector, int ovecsize,
                    int *workspace, int wscount);
int pcre32_dfa_exec(const pcre32 *code, const pcre32_extra *extra,
                    PCRE_SPTR32 subject, int length, int startoffset,
                    int options, int *ovector, int ovecsize,
                    int *workspace, int wscount);</code></pre>
<h2>Description</h2>
<p>This function matches a compiled regular expression against a given subject string, using an alternative matching algorithm that scans the subject string just once (<i>not</i> Perl-compatible). Note that the main, Perl-compatible, matching function is <code>pcre[16|32]_exec()</code>. The arguments for this function are:<br/>
&nbsp;&nbsp;<i>code</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to the compiled pattern<br/>
&nbsp;&nbsp;<i>extra</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to an associated&nbsp;<code>pcre[16|32]_extra</code>&nbsp;structure,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;or is NULL<br/>
&nbsp;&nbsp;<i>subject</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to the subject string<br/>
&nbsp;&nbsp;<i>length</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Length of the subject string<br/>
&nbsp;&nbsp;<i>startoffset</i>&nbsp;&nbsp;Offset in the subject at which to start matching<br/>
&nbsp;&nbsp;<i>options</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Option bits<br/>
&nbsp;&nbsp;<i>ovector</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to a vector of ints for result offsets<br/>
&nbsp;&nbsp;<i>ovecsize</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Number of elements in the vector<br/>
&nbsp;&nbsp;<i>workspace</i>&nbsp;&nbsp;&nbsp;&nbsp;Points to a vector of ints used as working space<br/>
&nbsp;&nbsp;<i>wscount</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Number of elements in the vector The units for <i>length</i> and <i>startoffset</i> are bytes for <code>pcre_exec()</code>, 16-bit data items for <code>pcre16_exec()</code>, and 32-bit items for <code>pcre32_exec()</code>. The options are:<br/>
&nbsp;&nbsp;PCRE_ANCHORED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Match only at the first position<br/>
&nbsp;&nbsp;PCRE_BSR_ANYCRLF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\R matches only CR, LF, or CRLF<br/>
&nbsp;&nbsp;PCRE_BSR_UNICODE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\R matches all Unicode line endings<br/>
&nbsp;&nbsp;PCRE_NEWLINE_ANY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Recognize any Unicode newline sequence<br/>
&nbsp;&nbsp;PCRE_NEWLINE_ANYCRLF&nbsp;&nbsp;&nbsp;Recognize CR, LF,&nbsp;&amp;&nbsp;CRLF as newline sequences<br/>
&nbsp;&nbsp;PCRE_NEWLINE_CR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Recognize CR as the only newline sequence<br/>
&nbsp;&nbsp;PCRE_NEWLINE_CRLF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Recognize CRLF as the only newline sequence<br/>
&nbsp;&nbsp;PCRE_NEWLINE_LF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Recognize LF as the only newline sequence<br/>
&nbsp;&nbsp;PCRE_NOTBOL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Subject is not the beginning of a line<br/>
&nbsp;&nbsp;PCRE_NOTEOL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Subject is not the end of a line<br/>
&nbsp;&nbsp;PCRE_NOTEMPTY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;An empty string is not a valid match<br/>
&nbsp;&nbsp;PCRE_NOTEMPTY_ATSTART&nbsp;&nbsp;An empty string at the start of the subject<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;is not a valid match<br/>
&nbsp;&nbsp;PCRE_NO_START_OPTIMIZE Do not do&nbsp;&quot;start-match&quot;&nbsp;optimizations<br/>
&nbsp;&nbsp;PCRE_NO_UTF16_CHECK&nbsp;&nbsp;&nbsp;&nbsp;Do not check the subject for UTF-16<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;validity&nbsp;(only relevant if PCRE_UTF16<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;was set at compile time)<br/>
&nbsp;&nbsp;PCRE_NO_UTF32_CHECK&nbsp;&nbsp;&nbsp;&nbsp;Do not check the subject for UTF-32<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;validity&nbsp;(only relevant if PCRE_UTF32<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;was set at compile time)<br/>
&nbsp;&nbsp;PCRE_NO_UTF8_CHECK&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Do not check the subject for UTF-8<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;validity&nbsp;(only relevant if PCRE_UTF8<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;was set at compile time)<br/>
&nbsp;&nbsp;PCRE_PARTIAL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)&nbsp;Return PCRE_ERROR_PARTIAL for a partial<br/>
&nbsp;&nbsp;PCRE_PARTIAL_SOFT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)&nbsp;&nbsp;&nbsp;match if no full matches are found<br/>
&nbsp;&nbsp;PCRE_PARTIAL_HARD&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return PCRE_ERROR_PARTIAL for a partial match<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;even if there is a full match as well<br/>
&nbsp;&nbsp;PCRE_DFA_SHORTEST&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return only the shortest match<br/>
&nbsp;&nbsp;PCRE_DFA_RESTART&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Restart after a partial match There are restrictions on what may appear in a pattern when using this matching function. Details are given in the <code>pcrematching</code> documentation. For details of partial matching, see the <code>pcrepartial</code> page. A <code>pcre[16|32]_extra</code> structure contains the following fields:<br/>
&nbsp;&nbsp;<i>flags</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Bits indicating which fields are set<br/>
&nbsp;&nbsp;<i>study_data</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Opaque data from&nbsp;<code>pcre[16|32]_study()</code><br/>
&nbsp;&nbsp;<i>match_limit</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Limit on internal resource use<br/>
&nbsp;&nbsp;<i>match_limit_recursion</i>&nbsp;&nbsp;Limit on internal recursion depth<br/>
&nbsp;&nbsp;<i>callout_data</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Opaque data passed back to callouts<br/>
&nbsp;&nbsp;<i>tables</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Points to character tables or is NULL<br/>
&nbsp;&nbsp;<i>mark</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;For passing back a&nbsp;*MARK pointer<br/>
&nbsp;&nbsp;<i>executable_jit</i>&nbsp;&nbsp;&nbsp;Opaque data from JIT compilation The flag bits are PCRE_EXTRA_STUDY_DATA, PCRE_EXTRA_MATCH_LIMIT, PCRE_EXTRA_MATCH_LIMIT_RECURSION, PCRE_EXTRA_CALLOUT_DATA, PCRE_EXTRA_TABLES, PCRE_EXTRA_MARK and PCRE_EXTRA_EXECUTABLE_JIT. For this matching function, the <i>match_limit</i> and <i>match_limit_recursion</i> fields are not used, and must not be set. The PCRE_EXTRA_EXECUTABLE_JIT flag and the corresponding variable are ignored. There is a complete description of the PCRE native API in the <code>pcreapi</code> page and a description of the POSIX API in the <code>pcreposix</code> page. </p>
