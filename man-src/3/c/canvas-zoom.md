---
title: "canvas::zoom(3)"
name: "canvas-zoom"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvas-zoom/"
description: "canvas::zoom – Zoom control for canvas::sqmap"
---

<p>canvas::zoom – Zoom control for canvas::sqmap</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.4</p><p>package require Tk 8.4</p><p>package require snit</p><p>package require uevent::onidle</p><p>package require canvas::zoom ?0.2.1?</p><p>::canvas::zoom pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a widget to enable the user of a map display to control the zoom level.</p> <h2>API</h2>
<dl> 
<dt><b>::canvas::zoom</b> <i>pathName</i> ?options?</dt> 
<dd>Creates the zoom control widget <i>pathName</i> and configures it. The methods and options supported by the new widget are described in the following sections. <p>The result of the command is <i>pathName</i>.</p> </dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt><b>-orient</b></dt> 
<dd>The value for this option is either <b>vertical</b>, or <b>horizontal</b>, specifying the orientation of the major axis of the widget. The default is <b>vertical</b>.</dd> 
<dt><b>-levels</b></dt> 
<dd>The value for this option is a non-negative integer. It specifies the number of zoom levels to support.</dd> 
<dt><b>-variable</b></dt> 
<dd>The value for this option is the name of a global or namespaced variable which is connected with the widget. changes to the zoom level made the widget are propagated to this variable, and in turn changes to the variable are imported into the widget.</dd> 
<dt><b>-command</b></dt> 
<dd>This option specifies a command prefix. This callback will be invoked whenever the zoom level is changed. It is called with two additional arguments, the zoom control widget, and the new zoom level, in this order.</dd>
</dl> <h3>METHODS</h3>
<p>The widget supports no methods beyond the standard (<b>configure</b>, <b>cget</b>, etc.).</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>canvas</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>zoom</p>
