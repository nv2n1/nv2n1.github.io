---
title: "ustrcat(3)"
name: "ustrcat"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrcat/"
description: "ustrcat – Concatenates a string to another one. Allegro game programming library."
---

<p>ustrcat – Concatenates a string to another one. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrcat(char *dest, const char *src);</code></pre><h2>DESCRIPTION</h2>
<p>This function concatenates `src' to the end of `dest`'. You should try to avoid this function because it is very easy to overflow the destination buffer, use ustrzcat instead.</p> <h2>RETURN VALUE</h2>
<p>Returns the value of `dest'.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrzcat</b>(3alleg4), <b>ustrncat</b>(3alleg4), <b>exunicod</b>(3alleg4)</p>
