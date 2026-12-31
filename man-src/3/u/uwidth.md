---
title: "uwidth(3)"
name: "uwidth"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uwidth/"
description: "uwidth – Low level helper function for testing Unicode text data. Allegro game programming library."
---

<p>uwidth – Low level helper function for testing Unicode text data. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int uwidth(const char *s);</code></pre><h2>DESCRIPTION</h2>
<p>Low level helper function for testing Unicode text data.</p> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes occupied by the first character of the specified string, in the current encoding format.</p>
 <h2>SEE ALSO</h2>
<p><b>uwidth_max</b>(3alleg4), <b>ugetc</b>(3alleg4), <b>ugetx</b>(3alleg4), <b>usetc</b>(3alleg4), <b>ucwidth</b>(3alleg4), <b>uisok</b>(3alleg4)</p>
