---

title: "fwcscmp(3)"
name: "fwcscmp"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fwcscmp/"
description: "fwcscmp – fuzzy comparison of two wide-character strings"
---

<p>fwcscmp – fuzzy comparison of two wide-character strings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fstrcmp.h&gt;
#define FSTRCMP_IDENTICAL
#define FSTRCMP_THRESHOLD
#define FSTRCMP_ERROR
double fwcscmp(const wchar_t *string1, const wchar_t *string2);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fwcscmp</b>() function compares the two wide-character strings, <i>string1</i> and <i>string2</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>fwcscmp</b> function returns a floating point value between 0.0 and FSTRCMP_IDENTICAL. A value of 0.0 means the two wide-character strings are utterly un-alike. A value of FSTRCMP_IDENTICAL means the two wide-character strings are identical. A value of more than FSTRCMP_THRESHOLD (it lies between 0.0 and FSTRCMP_IDENTICAL) would be considered &quot;similar&quot; by most people.</p>
<p>A value of FSTRCMP_ERROR (always negative) indicates a <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) failure.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-fstrcmp/">fstrcmp</a></i>(3)</dt> 
<dd>fuzzy comparison of two strings</dd> 
<dt><i><a href="/docs/linux/man/3-fwcscmpi/">fwcscmpi</a></i>(3)</dt> 
<dd>fuzzy comparison of two wide-character strings</dd> 
<dt><i><a href="/docs/linux/man/3-wcscmp/">wcscmp</a></i>(3)</dt> 
<dd>compare two wide-character strings</dd>
</dl> <h2>COPYRIGHT</h2>
<p>fstrcmp version 0.7 <br/> Copyright (C) 2009 Peter Miller <br/> Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
<p>The comparison code is derived from the fuzzy comparison functions in GNU Gettext 0.17. The GNU Gettext comparison functions were, in turn, derived from GNU Diff 2.7.</p>
<p>Copyright (C) 1988-2009 Free Software Foundation</p>
