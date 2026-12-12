---

title: "fwcscmp(3)"
name: "fwcscmp"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fwcscmp/"
description: "fwcscmp - fuzzy comparison of two wide-character strings"
---

fwcscmp - fuzzy comparison of two wide-character strings

<h2>SYNOPSIS</h2>

 #include &lt;fstrcmp.h&gt; 

 #define FSTRCMP_IDENTICAL 
 #define FSTRCMP_THRESHOLD 
 #define FSTRCMP_ERROR 

 double fwcscmp(const wchar_t *string1, const wchar_t *string2);

<h2>DESCRIPTION</h2>

 The fwcscmp() function compares the two wide-character strings, string1 and string2.

<h2>RETURN VALUE</h2>

 The fwcscmp function returns a floating point value between 0.0 and FSTRCMP_IDENTICAL. A value of 0.0 means the two wide-character strings are utterly un-alike. A value of FSTRCMP_IDENTICAL means the two wide-character strings are identical. A value of more than FSTRCMP_THRESHOLD (it lies between 0.0 and FSTRCMP_IDENTICAL) would be considered &quot;similar&quot; by most people. 

 A value of FSTRCMP_ERROR (always negative) indicates a <a HREF="/docs/linux/man/3-malloc/">malloc</a>(3) failure.

<h2>SEE ALSO</h2>

<dl>
<dt><a HREF="/docs/linux/man/3-fstrcmp/">fstrcmp</a>(3)
</dt><dd> fuzzy comparison of two strings
</dd><dt><a HREF="/docs/linux/man/3-fwcscmpi/">fwcscmpi</a>(3)
</dt><dd> fuzzy comparison of two wide-character strings
</dd><dt><a HREF="/docs/linux/man/3-wcscmp/">wcscmp</a>(3)
</dt><dd> compare two wide-character strings</dd></dl>

<h2>COPYRIGHT</h2>

 fstrcmp version 0.7 
 Copyright (C) 2009 Peter Miller 
 Peter Miller &lt;pmiller [at] opensource.org.au&gt; 

 The comparison code is derived from the fuzzy comparison functions in GNU Gettext 0.17. The GNU Gettext comparison functions were, in turn, derived from GNU Diff 2.7. 

 Copyright (C) 1988-2009 Free Software Foundation
