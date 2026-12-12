---

title: "pcre32_fullinfo(3)"
name: "pcre32_fullinfo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre32_fullinfo/"
description: "PCRE – Perl-compatible regular expressions"
---

<p>PCRE &#8211; Perl-compatible regular expressions </p>

<p> <code>#include &lt;pcre.h&gt;</code> </p>
<pre><code>
 int pcre_fullinfo(const pcre *  code , const pcre_extra * extra ,
      int  what , void * where );
 int pcre16_fullinfo(const pcre16 *  code , const pcre16_extra * extra ,
      int  what , void * where );
 int pcre32_fullinfo(const pcre32 *  code , const pcre32_extra * extra ,
      int  what , void * where );
</code></pre>
<h2>DESCRIPTION</h2>
<p>This function returns information about a compiled pattern. Its arguments are: </p>
<p> <br/>
&nbsp;&nbsp;<i>code</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Compiled regular expression <br/>
&nbsp;&nbsp;<i>extra</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Result of&nbsp;<code>pcre[16|32]_study()</code>&nbsp;or NULL <br/>
&nbsp;&nbsp;<i>what</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;What information is required <br/>
&nbsp;&nbsp;<i>where</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Where to put the information </p>
<p>The following information is available: </p>
<p> <br/>
&nbsp;&nbsp;PCRE_INFO_BACKREFMAX&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Number of highest back reference <br/>
&nbsp;&nbsp;PCRE_INFO_CAPTURECOUNT&nbsp;&nbsp;&nbsp;&nbsp;Number of capturing subpatterns <br/>
&nbsp;&nbsp;PCRE_INFO_DEFAULT_TABLES&nbsp;&nbsp;Pointer to default tables <br/>
&nbsp;&nbsp;PCRE_INFO_FIRSTBYTE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Fixed first data unit for a match, or <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;-1 for start of string <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;or after newline, or <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;-2 otherwise <br/>
&nbsp;&nbsp;PCRE_INFO_FIRSTTABLE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Table of first data units&nbsp;(after studying) <br/>
&nbsp;&nbsp;PCRE_INFO_HASCRORLF&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return 1 if explicit CR or LF matches exist <br/>
&nbsp;&nbsp;PCRE_INFO_JCHANGED&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return 1 if&nbsp;(?J)&nbsp;or&nbsp;(?-J)&nbsp;was used <br/>
&nbsp;&nbsp;PCRE_INFO_JIT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return 1 after successful JIT compilation <br/>
&nbsp;&nbsp;PCRE_INFO_JITSIZE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Size of JIT compiled code <br/>
&nbsp;&nbsp;PCRE_INFO_LASTLITERAL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Literal last data unit required <br/>
&nbsp;&nbsp;PCRE_INFO_MINLENGTH&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Lower bound length of matching strings <br/>
&nbsp;&nbsp;PCRE_INFO_MATCHEMPTY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return 1 if the pattern can match an empty string, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0 otherwise <br/>
&nbsp;&nbsp;PCRE_INFO_MATCHLIMIT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Match limit if set, otherwise PCRE_RROR_UNSET <br/>
&nbsp;&nbsp;PCRE_INFO_MAXLOOKBEHIND&nbsp;&nbsp;&nbsp;Length&nbsp;(in characters)&nbsp;of the longest lookbehind assertion <br/>
&nbsp;&nbsp;PCRE_INFO_NAMECOUNT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Number of named subpatterns <br/>
&nbsp;&nbsp;PCRE_INFO_NAMEENTRYSIZE&nbsp;&nbsp;&nbsp;Size of name table entry <br/>
&nbsp;&nbsp;PCRE_INFO_NAMETABLE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pointer to name table <br/>
&nbsp;&nbsp;PCRE_INFO_OKPARTIAL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Return 1 if partial matching can be tried <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(always returns 1 after release 8.00) <br/>
&nbsp;&nbsp;PCRE_INFO_OPTIONS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Option bits used for compilation <br/>
&nbsp;&nbsp;PCRE_INFO_SIZE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Size of compiled pattern <br/>
&nbsp;&nbsp;PCRE_INFO_STUDYSIZE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Size of study data <br/>
&nbsp;&nbsp;PCRE_INFO_FIRSTCHARACTER&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Fixed first data unit for a match <br/>
&nbsp;&nbsp;PCRE_INFO_FIRSTCHARACTERFLAGS Returns <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1 if there is a first data character set, which can <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;then be retrieved using PCRE_INFO_FIRSTCHARACTER, <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;2 if the first character is at the start of the data <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;string or after a newline, and <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0 otherwise <br/>
&nbsp;&nbsp;PCRE_INFO_RECURSIONLIMIT&nbsp;&nbsp;&nbsp;&nbsp;Recursion limit if set, otherwise PCRE_ERROR_UNSET <br/>
&nbsp;&nbsp;PCRE_INFO_REQUIREDCHAR&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Literal last data unit required <br/>
&nbsp;&nbsp;PCRE_INFO_REQUIREDCHARFLAGS Returns 1 if the last data character is set&nbsp;(which can then <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;be retrieved using PCRE_INFO_REQUIREDCHAR);&nbsp;0 otherwise </p>
<p>The <i>where</i> argument must point to an integer variable, except for the following <i>what</i> values: </p>
<p> <br/>
&nbsp;&nbsp;PCRE_INFO_DEFAULT_TABLES&nbsp;&nbsp;const uint8_t&nbsp;* <br/>
&nbsp;&nbsp;PCRE_INFO_FIRSTCHARACTER&nbsp;&nbsp;uint32_t <br/>
&nbsp;&nbsp;PCRE_INFO_FIRSTTABLE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;const uint8_t&nbsp;* <br/>
&nbsp;&nbsp;PCRE_INFO_JITSIZE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size_t <br/>
&nbsp;&nbsp;PCRE_INFO_MATCHLIMIT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;uint32_t <br/>
&nbsp;&nbsp;PCRE_INFO_NAMETABLE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE_SPTR16&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(16-bit library) <br/>
&nbsp;&nbsp;PCRE_INFO_NAMETABLE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;PCRE_SPTR32&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(32-bit library) <br/>
&nbsp;&nbsp;PCRE_INFO_NAMETABLE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;const unsigned char&nbsp;*&nbsp;(8-bit library) <br/>
&nbsp;&nbsp;PCRE_INFO_OPTIONS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unsigned long int <br/>
&nbsp;&nbsp;PCRE_INFO_SIZE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size_t <br/>
&nbsp;&nbsp;PCRE_INFO_STUDYSIZE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;size_t <br/>
&nbsp;&nbsp;PCRE_INFO_RECURSIONLIMIT&nbsp;&nbsp;uint32_t <br/>
&nbsp;&nbsp;PCRE_INFO_REQUIREDCHAR&nbsp;&nbsp;&nbsp;&nbsp;uint32_t </p>
<p>The yield of the function is zero on success or: </p>
<p> <br/>
&nbsp;&nbsp;PCRE_ERROR_NULL&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the argument&nbsp;<i>code</i>&nbsp;was NULL <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the argument&nbsp;<i>where</i>&nbsp;was NULL <br/>
&nbsp;&nbsp;PCRE_ERROR_BADMAGIC&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the&nbsp;&quot;magic number&quot;&nbsp;was not found <br/>
&nbsp;&nbsp;PCRE_ERROR_BADOPTION&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the value of&nbsp;<i>what</i>&nbsp;was invalid <br/>
&nbsp;&nbsp;PCRE_ERROR_UNSET&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the option was not set </p>
<p>There is a complete description of the PCRE native API in the <code>pcreapi</code> page and a description of the POSIX API in the <code>pcreposix</code> page. </p>
