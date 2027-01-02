---
title: "map::display(3)"
name: "map-display"
section: "3"
letter: "m"
url: "/docs/linux/man/3-map-display/"
description: "map::display – Map Display Widget"
---

<p>map::display – Map Display Widget</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6-</p><p>package require Tk 8.6-</p><p>package require canvas::sqmap</p><p>package require canvas::zoom</p><p>package require crosshair</p><p>package require debug</p><p>package require debug::caller</p><p>package require snit</p><p>package require widget::scrolledwindow</p><p>package require map::display ?0.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a map display widget with basic behaviour (Drag, Center, Zoom +/-). The map tiles are fetched from a configurable provider like <b>map::provider::osm</b> or anything API compatible. The widget is extensible with attachable engines providing additional behaviours, like the display of geo/* resources, and/or editing of geo/* resources.</p>   <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>map</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>display, map, map, map display</p> <h2>CATEGORY</h2>
<p>Map Display and Supporting Utilities</p>
