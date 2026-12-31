---
title: "ustrlwr(3)"
name: "ustrlwr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrlwr/"
description: "ustrlwr – Replaces all letters with lower case. Allegro game programming library."
---

<p>ustrlwr – Replaces all letters with lower case. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrlwr(char *s);</code></pre><h2>DESCRIPTION</h2>
<p>This function replaces all upper case letters in `s' with lower case letters. Example:</p>

<pre>   char buffer[] = &quot;UPPER CASE STRING&quot;;
   allegro_message(ustrlwr(buffer));</pre> <h2>RETURN VALUE</h2>
<p>The return value is the value of `s'.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>utolower</b>(3alleg4), <b>ustrupr</b>(3alleg4)</p>
