---

title: "fstrcoll(3)"
name: "fstrcoll"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fstrcoll/"
description: "fstrcoll - fuzzy comparison of two strings using the current locale"
---

fstrcoll - fuzzy comparison of two strings using the current locale

<h2>SYNOPSIS</h2>

 #include &lt;fstrcmp.h&gt; 

 #define FSTRCMP_IDENTICAL 
 #define FSTRCMP_THRESHOLD 
 #define FSTRCMP_ERROR 

 double fstrcoll(const char *string1, const char *string2);

<h2>DESCRIPTION</h2>

 The strcoll() function compares the two strings sting1 and string2. The comparison is based on strings interpreted as appropriate for the program's current locale for category LC_CTYPE.

<h2>RETURN VALUE</h2>

 The fstrcoll function returns a floating point value between 0.0 and FSTRCMP_IDENTICAL. A value of 0.0 means the strings are utterly un-alike. A value of FSTRCMP_IDENTICAL means the strings are identical. A value of more than FSTRCMP_THRESHOLD (it lies between 0.0 and FSTRCMP_IDENTICAL) would be considered &quot;similar&quot; by most people. 

 A value of FSTRCMP_ERROR (always negative) indicates a <a HREF="/docs/linux/man/3-malloc/">malloc</a>(3) or <a HREF="/docs/linux/man/3-mbstowcs/">mbstowcs</a>(3) failure.

<h2>SEE ALSO</h2>

<dl>
<dt><a HREF="/docs/linux/man/3-fstrcmp/">fstrcmp</a>(3)
</dt><dd> fuzzy comparison of two strings
</dd><dt><a HREF="/docs/linux/man/3-fstrcolli/">fstrcolli</a>(3)
</dt><dd> fuzzy comparison of two strings using the current locale
</dd><dt><a HREF="/docs/linux/man/3-strcoll/">strcoll</a>(3)
</dt><dd> compare two strings using the current locale
</dd><dt><a HREF="/docs/linux/man/3-mbstowcs/">mbstowcs</a>(3)
</dt><dd> convert a multibyte string to a wide-character string</dd></dl>

<h2>COPYRIGHT</h2>

 fstrcmp version 0.7 
 Copyright (C) 2009 Peter Miller 
 Peter Miller &lt;pmiller [at] opensource.org.au&gt; 

 The comparison code is derived from the fuzzy comparison functions in GNU Gettext 0.17. The GNU Gettext comparison functions were, in turn, derived from GNU Diff 2.7. 

 Copyright (C) 1988-2009 Free Software Foundation
