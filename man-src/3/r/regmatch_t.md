---
title: "regmatch_t(3)"
name: "regmatch_t"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regmatch_t/"
description: "regcomp, regexec, regerror, regfree – POSIX regex functions"
---

<p>regcomp, regexec, regerror, regfree – POSIX regex functions</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;regex.h&gt;
int regcomp(regex_t *restrict preg, const char *restrict regex,
            int cflags);
int regexec(const regex_t *restrict preg,
            const char *restrict string,
            size_t n, regmatch_t pmatch[_Nullable restrict n],
            int eflags);
size_t regerror(size_t errbuf_size;
            int errcode, const regex_t *_Nullable restrict preg,
            char errbuf[_Nullable restrict errbuf_size],
            size_t errbuf_size);
void regfree(regex_t *preg);
typedef struct {
    size_t    re_nsub;
} regex_t;
typedef struct {
    regoff_t  rm_so;
    regoff_t  rm_eo;
} regmatch_t;
typedef /* ... */  regoff_t;</code></pre><h2>DESCRIPTION</h2> <h3>Compilation</h3>
<p><b>regcomp</b>() is used to compile a regular expression into a form that is suitable for subsequent <b>regexec</b>() searches.</p>
<p>On success, the pattern buffer at <i>*preg</i> is initialized. <i>regex</i> is a null-terminated string. The locale must be the same when running <b>regexec</b>().</p>
<p>After <b>regcomp</b>() succeeds, <i>preg-&gt;re_nsub</i> holds the number of subexpressions in <i>regex</i>. Thus, a value of <i>preg-&gt;re_nsub</i> + 1 passed as <i>n</i> to <b>regexec</b>() is sufficient to capture all matches.</p>
<p><i>cflags</i> is the bitwise OR of zero or more of the following:</p>
<dl> 
<dt><b>REG_EXTENDED</b></dt> 
<dd>Use POSIX Extended Regular Expression syntax when interpreting <i>regex</i>. If not set, POSIX Basic Regular Expression syntax is used.</dd> 
<dt><b>REG_ICASE</b></dt> 
<dd>Do not differentiate case. Subsequent <b>regexec</b>() searches using this pattern buffer will be case insensitive.</dd> 
<dt><b>REG_NOSUB</b></dt> 
<dd>Report only overall success. <b>regexec</b>() will use only <i>pmatch</i> for <b>REG_STARTEND</b>, ignoring <i>n</i>.</dd> 
<dt><b>REG_NEWLINE</b></dt> 
<dd>Match-any-character operators don't match a newline.</dd>
<dd>A nonmatching list (<b>[^...]</b>) not containing a newline does not match a newline.</dd> 
 
<dd>Match-beginning-of-line operator (<b>^</b>) matches the empty string immediately after a newline, regardless of whether <i>eflags</i>, the execution flags of <b>regexec</b>(), contains <b>REG_NOTBOL</b>.</dd> 
 
<dd>Match-end-of-line operator (<b>$</b>) matches the empty string immediately before a newline, regardless of whether <i>eflags</i> contains <b>REG_NOTEOL</b>.</dd></dl> <h3>Matching</h3>
<p><b>regexec</b>() is used to match a null-terminated string against the compiled pattern buffer in <i>*preg</i>, which must have been initialised with <b>regcomp</b>(). <i>eflags</i> is the bitwise OR of zero or more of the following flags:</p>
<dl> 
<dt><b>REG_NOTBOL</b></dt> 
<dd>The match-beginning-of-line operator always fails to match (but see the compilation flag <b>REG_NEWLINE</b> above). This flag may be used when different portions of a string are passed to <b>regexec</b>() and the beginning of the string should not be interpreted as the beginning of the line.</dd> 
<dt><b>REG_NOTEOL</b></dt> 
<dd>The match-end-of-line operator always fails to match (but see the compilation flag <b>REG_NEWLINE</b> above).</dd> 
<dt><b>REG_STARTEND</b></dt> 
<dd>Match [<i>string + pmatch[0].rm_so</i>,<i> string + pmatch[0].rm_eo</i>) instead of [<i>string</i>, <i>strnul(string)</i>). This allows matching embedded NUL bytes. If any matches are returned (<b>REG_NOSUB</b> wasn't passed to <b>regcomp</b>(), the match succeeded, and <i>n</i> &gt; 0), they overwrite <i>pmatch</i> as usual, and the match offsets remain relative to <i>string</i> (not <i>string + pmatch[0].rm_so</i>). This flag is a BSD extension, not present in POSIX.</dd>
</dl> <h3>Match offsets</h3>
<p>Unless <b>REG_NOSUB</b> was passed to <b>regcomp</b>(), it is possible to obtain the locations of matches within <i>string</i>: <b>regexec</b>() fills <i>n</i> elements of <i>pmatch</i> with results: <i>pmatch[0]</i> corresponds to the entire match, <i>pmatch[1]</i> to the first subexpression, etc. If there were more matches than <i>n</i>, they are discarded; if fewer, unused elements of <i>pmatch</i> are filled with <b>-1</b>s.</p>
<p>Each returned valid (non-<b>-1</b>) match corresponds to the range [<i>string + rm_so</i>,<i> string + rm_eo</i>).</p>
<p><i>regoff_t</i> is a signed integer type capable of storing the largest value that can be stored in either an <i>ptrdiff_t</i> type or a <i>ssize_t</i> type.</p> <h3>Error reporting</h3>
<p><b>regerror</b>() is used to turn the error codes that can be returned by both <b>regcomp</b>() and <b>regexec</b>() into error message strings.</p>
<p>If <i>preg</i> isn't a null pointer, <i>errcode</i> must be the latest error returned from an operation on <i>preg</i>.</p>
<p>If <i>errbuf_size</i> isn't 0, up to <i>errbuf_size</i> bytes are copied to <i>errbuf</i>; the error string is always null-terminated, and truncated to fit.</p> <h3>Freeing</h3>
<p><b>regfree</b>() deinitializes the pattern buffer at <i>*preg</i>, freeing any associated memory; <i>*preg</i> must have been initialized via <b>regcomp</b>().</p> <h2>RETURN VALUE</h2>
<p><b>regcomp</b>() returns zero for a successful compilation or an error code for failure.</p>
<p><b>regexec</b>() returns zero for a successful match or <b>REG_NOMATCH</b> for failure.</p>
<p><b>regerror</b>() returns the size of the buffer required to hold the string.</p> <h2>ERRORS</h2>
<p>The following errors can be returned by <b>regcomp</b>():</p>
<dl> 
<dt><b>REG_BADBR</b></dt> 
<dd>Invalid use of back reference operator.</dd> 
<dt><b>REG_BADPAT</b></dt> 
<dd>Invalid use of pattern operators such as group or list.</dd> 
<dt><b>REG_BADRPT</b></dt> 
<dd>Invalid use of repetition operators such as using '*' as the first character.</dd> 
<dt><b>REG_EBRACE</b></dt> 
<dd>Un-matched brace interval operators.</dd> 
<dt><b>REG_EBRACK</b></dt> 
<dd>Un-matched bracket list operators.</dd> 
<dt><b>REG_ECOLLATE</b></dt> 
<dd>Invalid collating element.</dd> 
<dt><b>REG_ECTYPE</b></dt> 
<dd>Unknown character class name.</dd> 
<dt><b>REG_EEND</b></dt> 
<dd>Nonspecific error. This is not defined by POSIX.</dd> 
<dt><b>REG_EESCAPE</b></dt> 
<dd>Trailing backslash.</dd> 
<dt><b>REG_EPAREN</b></dt> 
<dd>Un-matched parenthesis group operators.</dd> 
<dt><b>REG_ERANGE</b></dt> 
<dd>Invalid use of the range operator; for example, the ending point of the range occurs prior to the starting point.</dd> 
<dt><b>REG_ESIZE</b></dt> 
<dd>Compiled regular expression requires a pattern buffer larger than 64 kB. This is not defined by POSIX.</dd> 
<dt><b>REG_ESPACE</b></dt> 
<dd>The regex routines ran out of memory.</dd> 
<dt><b>REG_ESUBREG</b></dt> 
<dd>Invalid back reference to a subexpression.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>regcomp (), regexec ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr> <tr> <td>regerror ()</td> <td>Thread safety</td> <td>MT-Safe env</td> </tr> <tr> <td>regfree ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<p>Prior to POSIX.1-2008, <i>regoff_t</i> was required to be capable of storing the largest value that can be stored in either an <i>off_t</i> type or a <i>ssize_t</i> type.</p> <h2>CAVEATS</h2>
<p><i>re_nsub</i> is only required to be initialized if <b>REG_NOSUB</b> wasn't specified, but all known implementations initialize it regardless.</p>
<p>Both <i>regex_t</i> and <i>regmatch_t</i> may (and do) have more members, in any order. Always reference them by name.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;stdcountof.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;regex.h&gt;
static const char *const str =
        &quot;1) John Driverhacker;\n2) John Doe;\n3) John Foo;\n&quot;;
static const char *const re = &quot;John.*o&quot;;
int main(void)
{
    static const char *s = str;
    regex_t     regex;
    regmatch_t  pmatch[1];
    regoff_t    off, len;
    if (regcomp(&amp;regex, re, REG_NEWLINE))
        exit(EXIT_FAILURE);
    printf(&quot;String = \&quot;%s\&quot;\n&quot;, str);
    printf(&quot;Matches:\n&quot;);
    for (unsigned int i = 0; ; i++) {
        if (regexec(&amp;regex, s, countof(pmatch), pmatch, 0))
            break;
        off = pmatch[0].rm_so + (s - str);
        len = pmatch[0].rm_eo - pmatch[0].rm_so;
        printf(&quot;#%u:\n&quot;, i);
        printf(&quot;offset = %jd; length = %jd\n&quot;, (intmax_t) off,
                (intmax_t) len);
        printf(&quot;substring = \&quot;%.*s\&quot;\n&quot;, len, s + pmatch[0].rm_so);
        s += pmatch[0].rm_eo;
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7)</p>
<p>The glibc manual section, <i>Regular Expressions</i></p>
