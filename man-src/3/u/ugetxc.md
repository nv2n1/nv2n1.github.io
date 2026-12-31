---
title: "ugetxc(3)"
name: "ugetxc"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ugetxc/"
description: "ugetx, ugetxc – Low level helper function for reading Unicode text data. Allegro game programming library."
---

<p>ugetx, ugetxc – Low level helper function for reading Unicode text data. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int ugetx(char **s);
int ugetxc(const char **s);</code></pre><h2>DESCRIPTION</h2>
<p>Low level helper function for reading Unicode text data. ugetxc is provided for working with pointer-to-pointer-to-const char data. Example:</p>

<pre>   char *p = string;
   int first_letter, second_letter, third_letter;
   first_letter = ugetx(&amp;p);
   second_letter = ugetx(&amp;p);
   third_letter = ugetx(&amp;p);</pre> <h2>RETURN VALUE</h2>
<p>Returns the character pointed to by `s' in the current encoding format, and advances the pointer to the next character after the one just returned.</p>
 <h2>SEE ALSO</h2>
<p><b>ugetc</b>(3alleg4), <b>usetc</b>(3alleg4), <b>uwidth</b>(3alleg4), <b>ucwidth</b>(3alleg4), <b>uisok</b>(3alleg4)</p>
