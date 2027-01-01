---
title: "plend(3)"
name: "plend"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plend/"
description: "plend – End plotting session"
---

<p><b>plend</b> - End plotting session</p> <h2>SYNOPSIS</h2>
<pre><code>plend()</code></pre><h2>DESCRIPTION</h2>
<p>Ends a plotting session, tidies up all the output files, switches interactive devices back into text mode and frees up any memory that was allocated. Must be called before end of program.</p>
<p>By default, PLplot's interactive devices (Xwin, TK, etc.) go into a wait state after a call to plend or other functions which trigger the end of a plot page. To avoid this, use the <b>plspause</b>(3plplot) function.</p>
<p>Redacted form: <b>plend()</b></p>
<p>This function is used in all of the examples.</p> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
