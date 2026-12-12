---

title: "fmemcmpi(3)"
name: "fmemcmpi"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fmemcmpi/"
description: "fmemcmpi - fuzzy comparison of two memory areas"
---

fmemcmpi - fuzzy comparison of two memory areas

<h2>SYNOPSIS</h2>

 #include &lt;fstrcmp.h&gt; 

 #define FSTRCMPI_IDENTICAL 
 #define FSTRCMPI_THRESHOLD 
 #define FSTRCMPI_ERROR 

 int fmemcmpi(const void *data1, size_t size1, const void *data2, size_t size2);

<h2>DESCRIPTION</h2>

 The fmemcmpi() function compares the two memory areas, the size1 bytes pointed to by data1 and the size2 bytes pointed to by data2.

<h2>RETURN VALUE</h2>

 The fmemcmpi function returns an int value between 0 and FSTRCMPI_IDENTICAL. A value of 0 means the memory areas are utterly un-alike. A value of FSTRCMPI_IDENTICAL means the memory areas are identical. A value of more than FSTRCMPI_THRESHOLD (it lies between 0.0 and FSTRCMP_IDENTICAL) would be considered &quot;similar&quot; by most people. 

 A value of FSTRCMPI_ERROR (always negative) indicates a <a HREF="/docs/linux/man/3-malloc/">malloc</a>(3) failure.

<h2>SEE ALSO</h2>

<dl>
<dt><a HREF="/docs/linux/man/3-fmemcmp/">fmemcmp</a>(3)
</dt><dd> fuzzy comparison of two memory areas
</dd><dt><a HREF="/docs/linux/man/3-fstrcmpi/">fstrcmpi</a>(3)
</dt><dd> fuzzy comparison of two strings
</dd><dt><a HREF="/docs/linux/man/3-memcmp/">memcmp</a>(3)
</dt><dd> compare memory areas</dd></dl>

<h2>COPYRIGHT</h2>

 fstrcmp version 0.7 
 Copyright (C) 2009 Peter Miller 
 Peter Miller &lt;pmiller [at] opensource.org.au&gt; 

 The comparison code is derived from the fuzzy comparison functions in GNU Gettext 0.17. The GNU Gettext comparison functions were, in turn, derived from GNU Diff 2.7. 

 Copyright (C) 1988-2009 Free Software Foundation
