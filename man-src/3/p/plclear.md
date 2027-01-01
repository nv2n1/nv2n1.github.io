---
title: "plclear(3)"
name: "plclear"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plclear/"
description: "plclear – Clear current (sub)page"
---

<p><b>plclear</b> - Clear current (sub)page</p> <h2>SYNOPSIS</h2>
<pre><code>plclear()</code></pre><h2>DESCRIPTION</h2>
<p>Clears the current page, effectively erasing everything that have been drawn. This command only works with interactive drivers; if the driver does not support this, the page is filled with the background color in use. If the current page is divided into subpages, only the current subpage is erased. The nth subpage can be selected with <b>pladv</b>(3plplot)(n).</p>
<p>Redacted form: General: <b>plclear()</b></p>

<p>This function is not used in any examples.</p> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
