---

title: "fmemcmpi(3)"
name: "fmemcmpi"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fmemcmpi/"
description: "fmemcmpi – fuzzy comparison of two memory areas"
---

<p>fmemcmpi – fuzzy comparison of two memory areas</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fstrcmp.h&gt;
#define FSTRCMPI_IDENTICAL
#define FSTRCMPI_THRESHOLD
#define FSTRCMPI_ERROR
int
fmemcmpi(const void *data1, size_t size1, const void *data2, size_t size2);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fmemcmpi</b>() function compares the two memory areas, the <i>size1</i> bytes pointed to by <i>data1</i> and the <i>size2</i> bytes pointed to by <i>data2</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>fmemcmpi</b> function returns an <b>int</b> value between 0 and FSTRCMPI_IDENTICAL. A value of 0 means the memory areas are utterly un‐alike. A value of FSTRCMPI_IDENTICAL means the memory areas are identical. A value of more than FSTRCMPI_THRESHOLD (it lies between 0.0 and FSTRCMP_IDENTICAL) would be considered &quot;similar&quot; by most people.</p>
<p>A value of FSTRCMPI_ERROR (always negative) indicates a <i><a href="/docs/linux/man/3-malloc/">malloc</a></i>(3) failure.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/3-fmemcmp/">fmemcmp</a></i>(3)</dt> 
<dd>fuzzy comparison of two memory areas</dd> 
<dt><i><a href="/docs/linux/man/3-fstrcmpi/">fstrcmpi</a></i>(3)</dt> 
<dd>fuzzy comparison of two strings</dd> 
<dt><i><a href="/docs/linux/man/3-memcmp/">memcmp</a></i>(3)</dt> 
<dd>compare memory areas</dd>
</dl> <h2>COPYRIGHT</h2>
<p>fstrcmp version 0.7 <br/> Copyright (C) 2009 Peter Miller <br/> Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
<p>The comparison code is derived from the fuzzy comparison functions in GNU Gettext 0.17. The GNU Gettext comparison functions were, in turn, derived from GNU Diff 2.7.</p>
<p>Copyright (C) 1988-2009 Free Software Foundation</p>
