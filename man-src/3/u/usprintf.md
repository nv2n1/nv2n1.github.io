---
title: "usprintf(3)"
name: "usprintf"
section: "3"
letter: "u"
url: "/docs/linux/man/3-usprintf/"
description: "usprintf – Writes formatted data into a buffer. Allegro game programming library."
---

<p>usprintf – Writes formatted data into a buffer. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int usprintf(char *buf, const char *format, ...);</code></pre><h2>DESCRIPTION</h2>
<p>This function writes formatted data into the output buffer. A NULL character is written to mark the end of the string. You should try to avoid this function because it is very easy to overflow the destination buffer. Use uszprintf instead.</p> <h2>RETURN VALUE</h2>
<p>Returns the number of characters written, not including the terminating null character.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>uszprintf</b>(3alleg4), <b>uvsprintf</b>(3alleg4), <b>exkeys</b>(3alleg4)</p>
