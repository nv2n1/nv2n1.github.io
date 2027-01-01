---
title: "plfontld(3)"
name: "plfontld"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plfontld/"
description: "plfontld – Load Hershey fonts"
---

<p><b>plfontld</b> - Load Hershey fonts</p> <h2>SYNOPSIS</h2>
<pre><code>plfontld(fnt)</code></pre><h2>DESCRIPTION</h2>
<p>Loads the Hershey fonts used for text and symbols. This routine may be called before or after initializing PLplot. If not explicitly called before PLplot initialization, then by default that initialization loads Hershey fonts with the extended character set. This routine only has a practical effect for devices that still use Hershey fonts (as opposed to modern devices that use unicode-aware system fonts instead of Hershey fonts).</p>
<p>Redacted form: <b>plfontld(fnt)</b></p>
<p>This function is used in examples 1 and 7.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>fnt</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Specifies the type of Hershey fonts to load. A zero value specifies Hershey fonts with the standard character set and a non-zero value (the default assumed if <b>plfontld</b>(3plplot) is never called) specifies Hershey fonts with the extended character set.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
