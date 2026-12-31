---
title: "uvsprintf(3)"
name: "uvsprintf"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uvsprintf/"
description: "uvsprintf – Writes formatted data into a buffer, using variable arguments. Allegro game programming library."
---

<p>uvsprintf – Writes formatted data into a buffer, using variable arguments. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int uvsprintf(char *buf, const char *format, va_list args);</code></pre><h2>DESCRIPTION</h2>
<p>This is like usprintf(), but you pass the variable argument list directly, instead of the arguments themselves. You can use this function to implement printf like functions, also called variadic functions. You should try to avoid this function because it is very easy to overflow the destination buffer. Use uvszprintf instead.</p> <h2>RETURN VALUE</h2>
<p>Returns the number of characters written, not including the terminating null character.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>usprintf</b>(3alleg4), <b>uvszprintf</b>(3alleg4)</p>
