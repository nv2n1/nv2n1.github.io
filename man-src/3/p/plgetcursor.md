---
title: "plGetCursor(3)"
name: "plgetcursor"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgetcursor/"
description: "plGetCursor – Wait for graphics input event and translate to world coordinates."
---

<p><b>plGetCursor</b> - Wait for graphics input event and translate to world coordinates.</p> <h2>SYNOPSIS</h2>
<pre><code>PLINT plGetCursor(gin)</code></pre><h2>DESCRIPTION</h2>
<p>Wait for graphics input event and translate to world coordinates. Returns 0 if no translation to world coordinates is possible.</p>
<p>This function returns 1 on success and 0 if no translation to world coordinates is possible.</p>
<p>Redacted form: <b>plGetCursor(gin)</b></p>
<p>This function is used in examples 1 and 20.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>gin</i> (PLGraphicsIn(3plplot) *, output)</dt> 
<dd>Pointer to PLGraphicsIn(3plplot) structure which will contain the output. The structure is not allocated by the routine and must exist before the function is called.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
