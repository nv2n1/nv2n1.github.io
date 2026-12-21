---

title: "memfrob(3)"
name: "memfrob"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memfrob/"
description: "memfrob – memory frobnicate (obfuscate)"
---

<p>memfrob – memory frobnicate (obfuscate)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;string.h&gt;  // see memory.h(3head)
void *memfrob(size_t n;
              void s[n], size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>memfrob</b>() function obfuscates the first <i>n</i> bytes of the memory area <i>s</i> by exclusive-ORing each character with the number 42. The effect can be reversed by using <b>memfrob</b>() on the obfuscated memory area.</p>
<p>Note that this function is not a proper encryption routine as the XOR constant is fixed, and is suitable only for hiding strings.</p> <h2>RETURN VALUE</h2>
<p>The <b>memfrob</b>() function returns a pointer to the obfuscated memory area.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>memfrob ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b><a href="/docs/linux/man/3-strfry/">strfry</a></b>(3)</p>
