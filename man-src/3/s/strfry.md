---
title: "strfry(3)"
name: "strfry"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strfry/"
description: "strfry – string fry (obfuscate)"
---

<p>strfry – string fry (obfuscate)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;string.h&gt;
char *strfry(char *string);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strfry</b>() function randomizes the contents of <i>string</i> by randomly swapping characters in the string. The result is an anagram of <i>string</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>strfry</b>() functions returns a pointer to the randomized string.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strfry ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-memfrob/">memfrob</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3)</p>
