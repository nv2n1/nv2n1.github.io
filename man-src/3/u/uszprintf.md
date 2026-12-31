---
title: "uszprintf(3)"
name: "uszprintf"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uszprintf/"
description: "uszprintf – Writes formatted data into a buffer, specifying size. Allegro game programming library."
---

<p>uszprintf – Writes formatted data into a buffer, specifying size. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int uszprintf(char *buf, int size, const char *format, ...);</code></pre><h2>DESCRIPTION</h2>
<p>This function writes formatted data into the output buffer, whose length in bytes is specified by `size' and which is guaranteed to be NULL terminated. Example:</p>

<pre>   char buffer[10];
   int player_score;
   ...
   uszprintf(buffer, sizeof(buffer), &quot;Your score is: %d&quot;, player_score);</pre> <h2>RETURN VALUE</h2>
<p>Returns the number of characters that would have been written without eventual truncation (like with usprintf), not including the terminating null character.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>usprintf</b>(3alleg4), <b>uvszprintf</b>(3alleg4), <b>exgui</b>(3alleg4)</p>
