---

title: "fstrcolli(3)"
name: "fstrcolli"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fstrcolli/"
description: "fstrcolli – fuzzy comparison of two strings using the current locale"
---

<p>fstrcolli – fuzzy comparison of two strings using the current locale</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fstrcmp.h&gt;
#define FSTRCMP_IDENTICAL
#define FSTRCMP_THRESHOLD
#define FSTRCMP_ERROR
int fstrcolli(const char *string1, const char *string2);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strcolli</b>() function compares the two strings <i>sting1</i> and <i>string2</i>. The comparison is based on strings interpreted as appropriate for the program's current locale for category LC_CTYPE.</p> <h2>RETURN VALUE</h2>
<p>The <b>fstrcolli</b> function returns an <b>int</b> value between 0 and FSTRCMPI_IDENTICAL. A value of 0 means the strings are utterly un-alike. A value of FSTRCMPI_IDENTICAL means the strings are identical. A value of more than FSTRCMPI_THRESHOLD (it lies between 0 and FSTRCMPI_IDENTICAL) would be considered &quot;similar&quot; by most people.</p>
<p>A value of FSTRCMPI_ERROR (always negative) indicates a <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) or <i><a href="/docs/linux/man/3-mbstowcs/">mbstowcs</a></i>(3) failure.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-fstrcmpi/">fstrcmpi</a></i>(3)</dt> 
<dd>fuzzy comparison of two strings</dd> 
<dt><i><a href="/docs/linux/man/3-fstrcoll/">fstrcoll</a></i>(3)</dt> 
<dd>fuzzy comparison of two strings using the current locale</dd> 
<dt><i><a href="/docs/linux/man/3-strcoll/">strcoll</a></i>(3)</dt> 
<dd>compare two strings using the current locale</dd> 
<dt><i><a href="/docs/linux/man/3-mbstowcs/">mbstowcs</a></i>(3)</dt> 
<dd>convert a multibyte string to a wide-character string</dd>
</dl> <h2>COPYRIGHT</h2>
<p>fstrcmp version 0.7 <br/> Copyright (C) 2009 Peter Miller <br/> Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
<p>The comparison code is derived from the fuzzy comparison functions in GNU Gettext 0.17. The GNU Gettext comparison functions were, in turn, derived from GNU Diff 2.7.</p>
<p>Copyright (C) 1988-2009 Free Software Foundation</p>
