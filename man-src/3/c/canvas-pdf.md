---
title: "canvas::pdf(3)"
name: "canvas-pdf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvas-pdf/"
description: "canvas::pdf – Canvas to PDF"
---

<p>canvas::pdf – Canvas to PDF</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require canvas::pdf ?1?</p><p>package require pdf4tcl</p><p>::canvas::pdf pathName</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a command to convert a canvas' contents to Adobe's PDF vector format.</p> <h2>API</h2>
<dl> 
<dt><b>::canvas::pdf</b> <i>pathName</i></dt> 
<dd>Dump the contents of the canvas <i>pathName</i>. The result is a string in Adobe's PDF.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>canvas</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>canvas, graphics, imagemagick, pdf, portable document format, print screen, serialization, vector graphics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2014 Andreas Kupries, Arjen Markus
Copyright (c) 2014 Documentation, Andreas Kupries
</pre>
