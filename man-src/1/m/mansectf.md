---
title: "mansectf(1)"
name: "mansectf"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mansectf/"
description: "mansectf – format specific sections of manual pages"
---

<p>mansectf – format specific sections of manual pages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mansectf</code></td> <td><i>section</i> [<i>file</i> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>mansectf</b> command formats specific sections of manual-page files.</p> <h2>PARAMETERS</h2>
<p>See <b>mansect</b>(1).</p> <h2>ENVIRONMENT</h2>
<p>See <b><a href="/docs/linux/man/1-man/">man</a></b>(1).</p> <h2>EXAMPLES</h2>
<pre>$ <b>man -w strtol strtoul | xargs mansectf 'NAME|SEE ALSO' | cat</b>;
strtol(3)           Library Functions Manual          strtol(3)
NAME
     strtol, strtoll, strtoq - convert a string to a long inte‐
     ger
SEE ALSO
     atof(3),  atoi(3),  atol(3), strtod(3), strtoimax(3), str‐
     toul(3)
Linux man‐pages 6.16       2025‐12‐01                 strtol(3)
---------------------------------------------------------------
strtoul(3)          Library Functions Manual         strtoul(3)
NAME
     strtoul, strtoull, strtouq - convert a string  to  an  un‐
     signed long integer
SEE ALSO
     a64l(3),  atof(3), atoi(3), atol(3), strtod(3), strtol(3),
     strtoumax(3)
Linux man‐pages 6.16       2025‐09‐21                strtoul(3)
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lexgrog/">lexgrog</a></b>(1), <b><a href="/docs/linux/man/1-groff/">groff</a></b>(1), <b><a href="/docs/linux/man/1-pcre2grep/">pcre2grep</a></b>(1), <b><a href="/docs/linux/man/8-mandb/">mandb</a></b>(8)</p>
