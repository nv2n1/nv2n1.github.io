---
title: "uisok(3)"
name: "uisok"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uisok/"
description: "uisok – Low level helper function for testing Unicode text data. Allegro game programming library."
---

<p>uisok – Low level helper function for testing Unicode text data. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int uisok(int c);</code></pre><h2>DESCRIPTION</h2>
<p>Low level helper function for testing Unicode text data. Finds out if the character value `c' can be encoded correctly in the current format, which can be useful if you are converting from Unicode to ASCII or another encoding format where the range of valid characters is limited.</p> <h2>RETURN VALUE</h2>
<p>Returns non-zero if the value can be correctly encoded, zero otherwise.</p>
 <h2>SEE ALSO</h2>
<p><b>ugetc</b>(3alleg4), <b>ugetx</b>(3alleg4), <b>usetc</b>(3alleg4), <b>uwidth</b>(3alleg4), <b>ucwidth</b>(3alleg4)</p>
