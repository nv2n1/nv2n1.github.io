---
title: "usetc(3)"
name: "usetc"
section: "3"
letter: "u"
url: "/docs/linux/man/3-usetc/"
description: "usetc – Low level helper function for writing Unicode text data. Allegro game programming library."
---

<p>usetc – Low level helper function for writing Unicode text data. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int usetc(char *s, int c);</code></pre><h2>DESCRIPTION</h2>
<p>Low level helper function for writing Unicode text data. Writes the character `c' to the address pointed to by `s'.</p> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes written, which is equal to the width of the character in the current encoding format.</p>
 <h2>SEE ALSO</h2>
<p><b>ugetc</b>(3alleg4), <b>ugetx</b>(3alleg4), <b>uwidth</b>(3alleg4), <b>ucwidth</b>(3alleg4), <b>uisok</b>(3alleg4)</p>
