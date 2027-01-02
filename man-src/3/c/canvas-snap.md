---
title: "canvas::snap(3)"
name: "canvas-snap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvas-snap/"
description: "canvas::snap – Canvas snapshot to Tk photo image"
---

<p>canvas::snap – Canvas snapshot to Tk photo image</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require canvas::snap ?1.0.1?</p><p>package require img::window</p><p>::canvas::snap pathName</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a command to take snapshots of arbitrary canvases.</p> <h2>API</h2>
<dl> 
<dt><b>::canvas::snap</b> <i>pathName</i></dt> 
<dd>Takes a snapshot of the canvas <i>pathName</i>. The result is the name of a new Tk photo image containing the snapshot. <p><i>Note</i> that this command has a side-effect. To avoid having white rectangles where other windows may overlap the canvas this command forces the toplevel window the canvas is in to the top of the stacking order.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>canvas</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>canvas, image, photo, print screen, snapshot</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004 George Petasis (http://wiki.tcl.tk/1404)
Copyright (c) 2010 Documentation, Andreas Kupries
</pre>
