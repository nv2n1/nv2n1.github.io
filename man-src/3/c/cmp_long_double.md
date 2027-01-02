---
title: "cmp_long_double(3)"
name: "cmp_long_double"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmp_long_double/"
description: "cmp_long_double – comparison functions for qsort, bsearch, and others"
---

<p>cmp_set_offset, cmp_struct, cmp_char, cmp_short, cmp_int, cmp_long, cmp_float, cmp_double, cmp_long_double, cmp_schar, cmp_uchar, cmp_ushort, cmp_uint, cmp_ulong, cmp_charptr, cmp_chararr – comparison functions for qsort, bsearch, and others</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cmp.h&gt;
void cmp_set_offset(size_t offset, int (*)(const void *, const void *));
int cmp_struct(const void *, const void *);
int cmp_char(const void *, const void *);
int cmp_short(const void *, const void *);
int cmp_int(const void *, const void *);
int cmp_long(const void *, const void *);
int cmp_float(const void *, const void *);
int cmp_double(const void *, const void *);
int cmp_long_double(const void *, const void *);
int cmp_schar(const void *, const void *);
int cmp_uchar(const void *, const void *);
int cmp_ushort(const void *, const void *);
int cmp_uint(const void *, const void *);
int cmp_ulong(const void *, const void *);
int cmp_charptr(const void *, const void *);
int cmp_chararr(const void *, const void *);</code></pre><h2>DESCRIPTION</h2>
<p>The functions declared above, with the exception of <i>cmp_set_offset</i>, compare two array elements of the indicated type when given pointers to them. The functions are designed to work with <i><a href="/docs/linux/man/3-qsort/">qsort</a>(3)</i>, <i><a href="/docs/linux/man/3-bsearch/">bsearch</a>(3)</i>, and a number of other library functions which all need the same type of comparison function. They all return negative if the value indicated by the first argument is less than the second, 0 if they are the same, and positive otherwise.</p>
<p><i>cmp_struct</i> compares elements of a structure. It needs to know the offset of the element, and a comparison function suitable for the type of the element. These are set with <i>cmp_set_offset</i>, which should be called before <i><a href="/docs/linux/man/3-qsort/">qsort</a>(3)</i>. The settings stay in effect until changed.</p> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-qsort/">qsort</a>(3), <a href="/docs/linux/man/3-bsearch/">bsearch</a>(3), isort(3), <a href="/docs/linux/man/3-lsearch/">lsearch</a>(3), <a href="/docs/linux/man/3-lfind/">lfind</a>(3)</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
