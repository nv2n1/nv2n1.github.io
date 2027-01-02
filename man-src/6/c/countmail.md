---
title: "countmail(6)"
name: "countmail"
section: "6"
letter: "c"
url: "/docs/linux/man/6-countmail/"
description: "countmail – be obnoxious about how much mail you have"
---

<p><code>countmail</code> – be obnoxious about how much mail you have</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>countmail</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>countmail</code> program counts your mail and tells you about it rather obnoxiously.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-from/">from</a>(1)</p> <h2>HISTORY</h2>
<p>The <code>countmail</code> program first appeared in NetBSD 1.3.</p> <h2>AUTHORS</h2>
<p><code>countmail</code> was first written by Noah Friedman &lt;<a href="mailto:friedman@splode.com">friedman@splode.com</a>&gt; in 1993. This version was written by Charles M. Hannum ⟨mycroft@NetBSD.org⟩.</p> <h2>CAVEATS</h2>
<p>The read loop is horrendously slow on every shell implementation tried. <code>countmail</code> uses <a href="/docs/linux/man/1-from/">from</a>(1) and <a href="/docs/linux/man/1-wc/">wc</a>(1) instead, though these are not shell builtins.</p>
