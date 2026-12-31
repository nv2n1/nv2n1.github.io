---

title: "fstrcoll(3)"
name: "fstrcoll"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fstrcoll/"
description: "fstrcoll – fuzzy comparison of two strings using the current locale"
---

<p>fstrcoll – fuzzy comparison of two strings using the current locale</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fstrcmp.h&gt;
#define FSTRCMP_IDENTICAL
#define FSTRCMP_THRESHOLD
#define FSTRCMP_ERROR
double fstrcoll(const char *string1, const char *string2);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strcoll</b>() function compares the two strings <i>sting1</i> and <i>string2</i>. The comparison is based on strings interpreted as appropriate for the program's current locale for category LC_CTYPE.</p> <h2>RETURN VALUE</h2>
<p>The <b>fstrcoll</b> function returns a floating point value between 0.0 and FSTRCMP_IDENTICAL. A value of 0.0 means the strings are utterly un-alike. A value of FSTRCMP_IDENTICAL means the strings are identical. A value of more than FSTRCMP_THRESHOLD (it lies between 0.0 and FSTRCMP_IDENTICAL) would be considered &quot;similar&quot; by most people.</p>
<p>A value of FSTRCMP_ERROR (always negative) indicates a <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) or <i><a href="/docs/linux/man/3-mbstowcs/">mbstowcs</a></i>(3) failure.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-fstrcmp/">fstrcmp</a></i>(3)</dt> 
<dd>fuzzy comparison of two strings</dd> 
<dt><i><a href="/docs/linux/man/3-fstrcolli/">fstrcolli</a></i>(3)</dt> 
<dd>fuzzy comparison of two strings using the current locale</dd> 
<dt><i><a href="/docs/linux/man/3-strcoll/">strcoll</a></i>(3)</dt> 
<dd>compare two strings using the current locale</dd> 
<dt><i><a href="/docs/linux/man/3-mbstowcs/">mbstowcs</a></i>(3)</dt> 
<dd>convert a multibyte string to a wide-character string</dd>
</dl> <h2>COPYRIGHT</h2>
<p>fstrcmp version 0.7 <br/> Copyright (C) 2009 Peter Miller <br/> Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
<p>The comparison code is derived from the fuzzy comparison functions in GNU Gettext 0.17. The GNU Gettext comparison functions were, in turn, derived from GNU Diff 2.7.</p>
<p>Copyright (C) 1988-2009 Free Software Foundation</p>
