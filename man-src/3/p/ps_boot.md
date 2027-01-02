---
title: "PS_boot(3)"
name: "ps_boot"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_boot/"
description: "PS_boot – Initialize library"
---

<p>PS_boot – Initialize library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_boot(void)</code></pre><h2>DESCRIPTION</h2>
<p>Does some initialization. Currently it only binds to a textdomain for gettext and sets locale for LC_CTYPE and LC_MESSAGES. Setting LC_CTYPE is needed for propper hyphenation.</p> <h2>SEE ALSO</h2>
<p>PS_shutdown(3), <a href="/docs/linux/man/3-setlocale/">setlocale</a>(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann &lt;uwe@steinmann.cx&gt;.</p>
