---
title: "canvas::mvg(3)"
name: "canvas-mvg"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvas-mvg/"
description: "canvas::mvg – Canvas to ImageMagick MVG vector format"
---

<p>canvas::mvg – Canvas to ImageMagick MVG vector format</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require canvas::mvg ?1?</p><p>::canvas::mvg pathName</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a command to convert a canvas' contents to ImageMagick's MVG vector format.</p> <h2>API</h2>
<dl> 
<dt><b>::canvas::mvg</b> <i>pathName</i></dt> 
<dd>Dump the contents of the canvas <i>pathName</i>. The result is a string in ImageMagick's MVG vector format.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>canvas</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>canvas, graphics, imagemagick, magick vector graphics, mvg, print screen, serialization, vector graphics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2010 Wolf-Dieter Busch (http://wiki.tcl.tk/15505)
Copyright (c) 2010 Documentation, Andreas Kupries
</pre>
