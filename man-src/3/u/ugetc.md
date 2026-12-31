---
title: "ugetc(3)"
name: "ugetc"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ugetc/"
description: "ugetc – Low level helper function for reading Unicode text data. Allegro game programming library."
---

<p>ugetc – Low level helper function for reading Unicode text data. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int ugetc(const char *s);</code></pre><h2>DESCRIPTION</h2>
<p>Low level helper function for reading Unicode text data. Example:</p>

<pre>   int first_unicode_letter = ugetc(text_string);</pre> <h2>RETURN VALUE</h2>
<p>Returns the character pointed to by `s' in the current encoding format.</p>
 <h2>SEE ALSO</h2>
<p><b>ugetx</b>(3alleg4), <b>usetc</b>(3alleg4), <b>uwidth</b>(3alleg4), <b>ucwidth</b>(3alleg4), <b>uisok</b>(3alleg4)</p>
