---
title: "PS_save(3)"
name: "ps_save"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_save/"
description: "PS_save – Save current context"
---

<p>PS_save – Save current context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_save(PSDoc *psdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Saves the current graphics context, containing colors, translation and rotation settings and some more. A save context be restored with PS_restore(3).</p> <h2>SEE ALSO</h2>
<p>PS_restore(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
