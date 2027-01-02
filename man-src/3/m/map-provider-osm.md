---
title: "map::provider::osm(3)"
name: "map-provider-osm"
section: "3"
letter: "m"
url: "/docs/linux/man/3-map-provider-osm/"
description: "map::provider::osm – Tile provider using OpenStreetMap Mapnik as origin"
---

<p>map::provider::osm – Tile provider using OpenStreetMap Mapnik as origin</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6-</p><p>package require debug</p><p>package require debug::caller</p><p>package require map::slippy 0.8</p><p>package require map::slippy::cache</p><p>package require map::slippy::fetcher</p><p>package require snit</p><p>package require map::provider::osm ?0.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a tile provider suitable for use with <b>map::display</b>. It uses OpenStreetMap Mapnik as origin and caches fetched tiles in the local filesystem.</p>   <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>map</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>map, mapnik, openstreetmap, provider, tiles, tile provider</p> <h2>CATEGORY</h2>
<p>Map Display and Supporting Utilities</p>
