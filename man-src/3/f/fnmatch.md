---

title: "fnmatch(3)"
name: "fnmatch"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fnmatch/"
description: "fnmatch – match filename or pathname"
---

<p>fnmatch – match filename or pathname</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fnmatch.h&gt;
int fnmatch(const char *pattern, const char *string, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fnmatch</b>() function checks whether the <i>string</i> argument matches the <i>pattern</i> argument, which is a shell wildcard pattern (see <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)).</p>
<p>The <i>flags</i> argument modifies the behavior; it is the bitwise OR of zero or more of the following flags:</p>
<dl> 
<dt><b>FNM_NOESCAPE</b></dt> 
<dd>If this flag is set, treat backslash as an ordinary character, instead of an escape character.</dd> 
<dt><b>FNM_PATHNAME</b></dt> 
<dd>If this flag is set, match a slash in <i>string</i> only with a slash in <i>pattern</i> and not by an asterisk (*) or a question mark (?) metacharacter, nor by a bracket expression ([]) containing a slash.</dd> 
<dt><b>FNM_PERIOD</b></dt> 
<dd>If this flag is set, a leading period in <i>string</i> has to be matched exactly by a period in <i>pattern</i>. A period is considered to be leading if it is the first character in <i>string</i>, or if both <b>FNM_PATHNAME</b> is set and the period immediately follows a slash.</dd> 
<dt><b>FNM_FILE_NAME</b></dt> 
<dd>This is a GNU synonym for <b>FNM_PATHNAME</b>.</dd> 
<dt><b>FNM_LEADING_DIR</b></dt> 
<dd>If this flag (a GNU extension) is set, the pattern is considered to be matched if it matches an initial segment of <i>string</i> which is followed by a slash. This flag is mainly for the internal use of glibc and is implemented only in certain cases.</dd> 
<dt><b>FNM_CASEFOLD</b></dt> 
 
<dt><b>FNM_IGNORECASE</b> (same as <b>FNM_CASEFOLD</b>)</dt> 
<dd>If this flag is set, the pattern is matched case-insensitively.</dd> 
<dt><b>FNM_EXTMATCH</b></dt> 
<dd>If this flag (a GNU extension) is set, extended patterns are supported, as introduced by 'ksh' and now supported by other shells. The extended format is as follows, with <i>pattern-list</i> being a '|' separated list of patterns.</dd> 
<dt>'?(<i>pattern-list</i>)'</dt> 
<dd>The pattern matches if zero or one occurrences of any of the patterns in the <i>pattern-list</i> match the input <i>string</i>.</dd> 
<dt>'*(<i>pattern-list</i>)'</dt> 
<dd>The pattern matches if zero or more occurrences of any of the patterns in the <i>pattern-list</i> match the input <i>string</i>.</dd> 
<dt>'+(<i>pattern-list</i>)'</dt> 
<dd>The pattern matches if one or more occurrences of any of the patterns in the <i>pattern-list</i> match the input <i>string</i>.</dd> 
<dt>'@(<i>pattern-list</i>)'</dt> 
<dd>The pattern matches if exactly one occurrence of any of the patterns in the <i>pattern-list</i> match the input <i>string</i>.</dd> 
<dt>'!(<i>pattern-list</i>)'</dt> 
<dd>The pattern matches if the input <i>string</i> cannot be matched with any of the patterns in the <i>pattern-list</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Zero if <i>string</i> matches <i>pattern</i>, <b>FNM_NOMATCH</b> if there is no match or another nonzero value if there is an error.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>fnmatch ()</td> <td>Thread safety</td> <td>MT-Safe env locale</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>fnmatch</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>FNM_CASEFOLD</b></dt> 
 
<dt><b>FNM_IGNORECASE</b></dt> 
<dd>POSIX.1-2024.</dd> 
<dt><b>FNM_FILE_NAME</b></dt> 
 
<dt><b>FNM_LEADING_DIR</b></dt> 
<dd>GNU.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>fnmatch</b>()</dt> 
<dd>POSIX.1-2001, POSIX.2.</dd> 
<dt><b>FNM_CASEFOLD</b></dt> 
<dd>has been available on many systems even before POSIX.1-2024.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3), <b><a href="/docs/linux/man/3-scandir/">scandir</a></b>(3), <b><a href="/docs/linux/man/3-wordexp/">wordexp</a></b>(3), <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)</p>
