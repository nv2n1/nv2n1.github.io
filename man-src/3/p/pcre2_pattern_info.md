---

title: "pcre2_pattern_info(3)"
name: "pcre2_pattern_info"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2_pattern_info/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---

<p>PCRE2 &#8211; Perl-compatible regular expressions (revised API) </p>

<p> <code>#include &lt;pcre2.h&gt;</code> </p>
<pre><code>
 int pcre2_pattern_info(const pcre2_code *  code , uint32_t what ,
    void *  where );
</code></pre>
<h2>DESCRIPTION</h2>
<p>This function returns information about a compiled pattern. Its arguments are: </p>
<p> <br/>
&nbsp;&nbsp;<i>code</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pointer to a compiled regular expression pattern <br/>
&nbsp;&nbsp;<i>what</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;What information is required <br/>
&nbsp;&nbsp;<i>where</i>&nbsp;&nbsp;&nbsp;&nbsp;Where to put the information </p>
<p>The recognized values for the <i>what</i> argument, and the information they request are as follows: </p>
<p> <br/>
&nbsp;&nbsp;PCRE2_INFO_ALLOPTIONS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Final options after compiling <br/>
&nbsp;&nbsp;PCRE2_INFO_ARGOPTIONS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Options passed to&nbsp;<code>pcre2_compile()</code> <br/>
&nbsp;&nbsp;PCRE2_INFO_BACKREFMAX&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Number of highest backreference <br/>
&nbsp;&nbsp;PCRE2_INFO_BSR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;What&nbsp;\R matches: <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE2_BSR_UNICODE: Unicode line endings <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE2_BSR_ANYCRLF: CR, LF, or CRLF only <br/>
&nbsp;&nbsp;PCRE2_INFO_CAPTURECOUNT&nbsp;&nbsp;&nbsp;&nbsp;Number of capturing subpatterns <br/>
&nbsp;&nbsp;PCRE2_INFO_DEPTHLIMIT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Backtracking depth limit if set, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;otherwise PCRE2_ERROR_UNSET <br/>
&nbsp;&nbsp;PCRE2_INFO_EXTRAOPTIONS&nbsp;&nbsp;&nbsp;&nbsp;Extra options that were passed in the <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;compile context <br/>
&nbsp;&nbsp;PCRE2_INFO_FIRSTBITMAP&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Bitmap of first code units, or NULL <br/>
&nbsp;&nbsp;PCRE2_INFO_FIRSTCODETYPE&nbsp;&nbsp;&nbsp;Type of start-of-match information <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0 nothing set <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1 first code unit is set <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;2 start of string or after newline <br/>
&nbsp;&nbsp;PCRE2_INFO_FIRSTCODEUNIT&nbsp;&nbsp;&nbsp;First code unit when type is 1 <br/>
&nbsp;&nbsp;PCRE2_INFO_FRAMESIZE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Size of backtracking frame <br/>
&nbsp;&nbsp;PCRE2_INFO_HASBACKSLASHC&nbsp;&nbsp;&nbsp;Return 1 if pattern contains&nbsp;\C <br/>
&nbsp;&nbsp;PCRE2_INFO_HASCRORLF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return 1 if explicit CR or LF matches <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exist in the pattern <br/>
&nbsp;&nbsp;PCRE2_INFO_HEAPLIMIT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Heap memory limit if set, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;otherwise PCRE2_ERROR_UNSET <br/>
&nbsp;&nbsp;PCRE2_INFO_JCHANGED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return 1 if&nbsp;(?J)&nbsp;or&nbsp;(?-J)&nbsp;was used <br/>
&nbsp;&nbsp;PCRE2_INFO_JITSIZE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Size of JIT compiled code, or 0 <br/>
&nbsp;&nbsp;PCRE2_INFO_LASTCODETYPE&nbsp;&nbsp;&nbsp;&nbsp;Type of must-be-present information <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0 nothing set <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1 code unit is set <br/>
&nbsp;&nbsp;PCRE2_INFO_LASTCODEUNIT&nbsp;&nbsp;&nbsp;&nbsp;Last code unit when type is 1 <br/>
&nbsp;&nbsp;PCRE2_INFO_MATCHEMPTY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1 if the pattern can match an <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;empty string, 0 otherwise <br/>
&nbsp;&nbsp;PCRE2_INFO_MATCHLIMIT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Match limit if set, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;otherwise PCRE2_ERROR_UNSET <br/>
&nbsp;&nbsp;PCRE2_INFO_MAXLOOKBEHIND&nbsp;&nbsp;&nbsp;Length&nbsp;(in characters)&nbsp;of the longest <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;lookbehind assertion <br/>
&nbsp;&nbsp;PCRE2_INFO_MINLENGTH&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Lower bound length of matching strings <br/>
&nbsp;&nbsp;PCRE2_INFO_NAMECOUNT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Number of named subpatterns <br/>
&nbsp;&nbsp;PCRE2_INFO_NAMEENTRYSIZE&nbsp;&nbsp;&nbsp;Size of name table entries <br/>
&nbsp;&nbsp;PCRE2_INFO_NAMETABLE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pointer to name table <br/>
&nbsp;&nbsp;PCRE2_CONFIG_NEWLINE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Code for the newline sequence: <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE2_NEWLINE_CR <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE2_NEWLINE_LF <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE2_NEWLINE_CRLF <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE2_NEWLINE_ANY <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE2_NEWLINE_ANYCRLF <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE2_NEWLINE_NUL <br/>
&nbsp;&nbsp;PCRE2_INFO_RECURSIONLIMIT&nbsp;&nbsp;Obsolete synonym for PCRE2_INFO_DEPTHLIMIT <br/>
&nbsp;&nbsp;PCRE2_INFO_SIZE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Size of compiled pattern </p>
<p>If <i>where</i> is NULL, the function returns the amount of memory needed for the requested information, in bytes. Otherwise, the <i>where</i> argument must point to an unsigned 32-bit integer (uint32_t variable), except for the following <i>what</i> values, when it must point to a variable of the type shown: </p>
<p> <br/>
&nbsp;&nbsp;PCRE2_INFO_FIRSTBITMAP&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;const uint8_t&nbsp;* <br/>
&nbsp;&nbsp;PCRE2_INFO_JITSIZE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size_t <br/>
&nbsp;&nbsp;PCRE2_INFO_NAMETABLE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE2_SPTR <br/>
&nbsp;&nbsp;PCRE2_INFO_SIZE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size_t </p>
<p>The yield of the function is zero on success or: </p>
<p> <br/>
&nbsp;&nbsp;PCRE2_ERROR_NULL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the argument&nbsp;<i>code</i>&nbsp;is NULL <br/>
&nbsp;&nbsp;PCRE2_ERROR_BADMAGIC&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the&nbsp;&quot;magic number&quot;&nbsp;was not found <br/>
&nbsp;&nbsp;PCRE2_ERROR_BADOPTION&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the value of&nbsp;<i>what</i>&nbsp;is invalid <br/>
&nbsp;&nbsp;PCRE2_ERROR_BADMODE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the pattern was compiled in the wrong mode <br/>
&nbsp;&nbsp;PCRE2_ERROR_UNSET&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the requested information is not set </p>
<p>There is a complete description of the PCRE2 native API in the <code>pcre2api</code> page and a description of the POSIX API in the <code>pcre2posix</code> page. </p>
