---
title: "mansect(1)"
name: "mansect"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mansect/"
description: "mansect – print the source code of sections of manual pages"
---

<p>mansect – print the source code of sections of manual pages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mansect</code></td> <td><i>section</i> [<i>file</i> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>mansect</b> command prints the source code of the <i>section</i> of the given manual-page files.</p>
<p>The <b>TH</b> line is unconditionally printed.</p>
<p>The output of this program is suitable for piping to the <b><a href="/docs/linux/man/1-groff/">groff</a></b>(1) pipeline.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><i>section</i></dt> 
<dd>A PCRE2 regular expression.</dd> 
<dt><i>file</i></dt> 
<dd>If no files are specified, the standard input is used.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>$ <b>man -w strtol strtoul | xargs mansect 'NAME|SEE ALSO'</b>;
.lf 1 /usr/local/man/man3/strtol.3
.TH strtol 3 2024-07-23 &quot;Linux man-pages 6.9.1&quot;
.SH NAME
strtol, strtoll, strtoq - convert a string to a long integer
.SH SEE ALSO
.BR atof (3),
.BR atoi (3),
.BR atol (3),
.BR strtod (3),
.BR strtoimax (3),
.BR strtoul (3)
.lf 1 /usr/local/man/man3/strtoul.3
.TH strtoul 3 2024-07-23 &quot;Linux man-pages 6.9.1&quot;
.SH NAME
strtoul, strtoull, strtouq - convert a string to an unsigned long integer
.SH SEE ALSO
.BR a64l (3),
.BR atof (3),
.BR atoi (3),
.BR atol (3),
.BR strtod (3),
.BR strtol (3),
.BR strtoumax (3)
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lexgrog/">lexgrog</a></b>(1), <b><a href="/docs/linux/man/1-groff/">groff</a></b>(1), <b><a href="/docs/linux/man/1-pcre2grep/">pcre2grep</a></b>(1), <b><a href="/docs/linux/man/8-mandb/">mandb</a></b>(8)</p>
