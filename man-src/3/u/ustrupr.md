---
title: "ustrupr(3)"
name: "ustrupr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrupr/"
description: "ustrupr – Replaces all letters with upper case. Allegro game programming library."
---

<p>ustrupr – Replaces all letters with upper case. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrupr(char *s);</code></pre><h2>DESCRIPTION</h2>
<p>This function replaces all lower case letters in `s' with upper case letters. Example:</p>

<pre>   char buffer[] = &quot;lower case string&quot;;
   allegro_message(ustrupr(buffer));</pre> <h2>RETURN VALUE</h2>
<p>The return value is the value of `s'.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>utolower</b>(3alleg4), <b>ustrlwr</b>(3alleg4)</p>
