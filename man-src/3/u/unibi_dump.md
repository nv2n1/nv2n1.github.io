---
title: "unibi_dump(3)"
name: "unibi_dump"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unibi_dump/"
description: "unibi_dump – convert a terminal object to compiled terminfo data"
---

<p>unibi_dump – convert a terminal object to compiled terminfo data</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;unibilium.h&gt;
 
 size_t unibi_dump(const unibi_term *ut, char *p, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>This function creates a compiled terminfo entry from <i>ut</i>. The output is written to <i>p</i>, which must have room for at least <i>n</i> bytes.</p>
<p>If all numeric properties in <i>ut</i> have values that fit in 15 bits, the traditional ncurses terminfo format is used (starting with the bytes &quot;1A 01&quot;), otherwise the newer &quot;wide integer&quot; format (starting with the bytes &quot;1E 02&quot;) is used.</p> <h2>RETURN VALUE</h2>
<p>&quot;unibi_dump&quot; returns the number of bytes required to store the terminfo data. If this exceeds <i>n</i>, nothing is written to <i>p</i>. If the terminal object can't be represented in terminfo format (e.g. because the string table would be too large), the return value is &quot;SIZE_MAX&quot;.</p> <h2>ERRORS</h2>
<dl> 
<dt>&quot;EINVAL&quot;</dt> 
<dd><i>ut</i> can't be converted to terminfo format.</dd> 
<dt>&quot;EFAULT&quot;</dt> 
<dd>The resulting terminfo entry would be longer than <i>n</i> bytes.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>unibilium.h</b>(3), <b>unibi_destroy</b>(3), <b>unibi_from_mem</b>(3)</p>
