---

title: "fstrcasecmp(3)"
name: "fstrcasecmp"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fstrcasecmp/"
description: "fstrcasecmp – fuzzy comparison of two strings ignoring case"
---

<p>fstrcasecmp – fuzzy comparison of two strings ignoring case</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fstrcmp.h&gt;
#define FSTRCMP_IDENTICAL
#define FSTRCMP_THRESHOLD
#define FSTRCMP_ERROR
double fstrcasecmp(const char *string1, const char *string2);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fstrcmp</b>() function compares the two strings, <i>string1</i> and <i>string2</i>, ignoring case.</p> <h2>RETURN VALUE</h2>
<p>The <b>fstrcasecmp</b> function returns a floating point value between 0.0 and FSTRCMP_IDENTICAL. A value of 0.0 means the strings are utterly un-alike. A value of FSTRCMP_IDENTICAL means the strings are identical. A value of more than FSTRCMP_THRESHOLD (it lies between 0.0 and FSTRCMP_IDENTICAL) would be considered &quot;similar&quot; by most people.</p>
<p>A value of FSTRCMP_ERROR (always negative) indicates a <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) failure.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-fmemcmp/">fmemcmp</a></i>(3)</dt> 
<dd>fuzzy comparison of two memory areas</dd> 
<dt><i><a href="/docs/linux/man/3-fstrcasecmpi/">fstrcasecmpi</a></i>(3)</dt> 
<dd>fuzzy comparison of two strings ignoring case</dd> 
<dt><i><a href="/docs/linux/man/3-fstrcmp/">fstrcmp</a></i>(3)</dt> 
<dd>fuzzy comparison of two strings</dd> 
<dt><i><a href="/docs/linux/man/3-strcasecmp/">strcasecmp</a></i>(3)</dt> 
<dd>compare two strings ignoring case</dd>
</dl> <h2>COPYRIGHT</h2>
<p>fstrcmp version 0.7 <br/> Copyright (C) 2009 Peter Miller <br/> Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
<p>The comparison code is derived from the fuzzy comparison functions in GNU Gettext 0.17. The GNU Gettext comparison functions were, in turn, derived from GNU Diff 2.7.</p>
<p>Copyright (C) 1988-2009 Free Software Foundation</p>
