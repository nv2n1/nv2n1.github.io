---
title: "map::area::store::memory(3)"
name: "map-area-store-memory"
section: "3"
letter: "m"
url: "/docs/linux/man/3-map-area-store-memory/"
description: "map::area::store::memory – In-memory store for geo/area definitions"
---

<p>map::area::store::memory – In-memory store for geo/area definitions</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6-</p><p>package require debug</p><p>package require debug::caller</p><p>package require map::slippy 0.8</p><p>package require snit</p><p>package require map::area::store::memory ?0.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides an in-memory store for <i>geo/area</i> definitions, with memoized calculation of extended attributes.</p>
<p>The base data is pulled from a backing store. A <b>map::area::store::fs</b> or anything API-compatible to it.</p>   <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>map</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>center, geo/area, diameter, geo/area, geo/area pixels, zoom, geo/area, center, geo/area, diameter, geo/area, memory store, geo/area, perimeter length, length, geo/area, perimeter, map, memory store, geo/area, perimeter length, geo/area, pixels, zoom, geo/area, store, geo/area, memory, zoom, geo/area pixels</p> <h2>CATEGORY</h2>
<p>Map Display and Supporting Utilities</p>
