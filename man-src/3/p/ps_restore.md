---
title: "PS_restore(3)"
name: "ps_restore"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_restore/"
description: "PS_restore – Restore previously save context"
---

<p>PS_restore – Restore previously save context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_restore(PSDoc *psdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Restores a previously saved graphics context. Any call of PS_save(3) must be accompanied by a call to PS_restore(3).</p> <h2>SEE ALSO</h2>
<p>PS_save(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
