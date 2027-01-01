---
title: "plvasp(3)"
name: "plvasp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plvasp/"
description: "plvasp – Specify viewport using aspect ratio only"
---

<p><b>plvasp</b> - Specify viewport using aspect ratio only</p> <h2>SYNOPSIS</h2>
<pre><code>plvasp(aspect)</code></pre><h2>DESCRIPTION</h2>
<p>Selects the largest viewport with the given aspect ratio within the subpage that leaves a standard margin (left-hand margin of eight character heights, and a margin around the other three sides of five character heights).</p>
<p>Redacted form: <b>plvasp(aspect)</b></p>
<p>This function is used in example 13.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>aspect</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Ratio of length of y axis to length of x axis of resulting viewport.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
