---
title: "map::box::store::memory(3)"
name: "map-box-store-memory"
section: "3"
letter: "m"
url: "/docs/linux/man/3-map-box-store-memory/"
description: "map::box::store::memory – In-memory store for geo/box definitions"
---

<p>map::box::store::memory – In-memory store for geo/box definitions</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6-</p><p>package require debug</p><p>package require debug::caller</p><p>package require map::slippy 0.8</p><p>package require snit</p><p>package require map::box::store::memory ?0.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides an in-memory store for <i>geo/box</i> definitions, with memoized calculation of extended attributes.</p>
<p>The base data is pulled from a backing store. A <b>map::box::store::fs</b> or anything API-compatible to it.</p>   <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>map</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>center, geo/box, diameter, geo/box, geo/box pixels, zoom, geo/box, center, geo/box, diameter, geo/box, memory store, geo/box, perimeter length, length, geo/box, perimeter, map, memory store, geo/box, perimeter length, geo/box, pixels, zoom, geo/box, store, geo/box, memory, zoom, geo/box pixels</p> <h2>CATEGORY</h2>
<p>Map Display and Supporting Utilities</p>
