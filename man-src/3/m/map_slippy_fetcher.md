---
title: "map_slippy_fetcher(3)"
name: "map_slippy_fetcher"
section: "3"
letter: "m"
url: "/docs/linux/man/3-map_slippy_fetcher/"
description: "map::slippy::fetcher – Accessing a server providing tiles for slippy-based maps"
---

<p>map::slippy::fetcher – Accessing a server providing tiles for slippy-based maps</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require Tk 8.6</p><p>package require map::slippy</p><p>package require map::slippy::fetcher ?0.7?</p><p>::map::slippy::fetcher fetcherName levels url</p><p>fetcherName levels</p><p>fetcherName tileheight</p><p>fetcherName tilewidth</p><p>fetcherName get tile donecmd</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class for accessing http servers providing tiles for slippy-based maps.</p>
<p><i>BEWARE</i>, <i>Attention</i> Version <i>0.7</i> is <i>NOT backward compatible</i> with version 0.5 and earlier. This is due to switching this package's internals to the use of version 0.8 of <b>map::slippy</b>.</p> <h2>API</h2>
<dl> 
<dt><b>::map::slippy::fetcher</b> <i>fetcherName</i> <i>levels</i> <i>url</i></dt> 
<dd>Creates the fetcher <i>fetcherName</i> and configures it with the number of zoom <i>levels</i> supported by the tile server, and the <i>url</i> it is listening on for tile requests. <p>The result of the command is <i>fetcherName</i>.</p> </dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt><i>fetcherName</i> <b>levels</b></dt> 
<dd>This method returns the number of zoom levels supported by the fetcher object, and the tile server it is accessing.</dd> 
<dt><i>fetcherName</i> <b>tileheight</b></dt> 
<dd>This method returns the height of tiles served, in pixels.</dd> 
<dt><i>fetcherName</i> <b>tilewidth</b></dt> 
<dd>This method returns the width of tiles served, in pixels.</dd> 
<dt><i>fetcherName</i> <b>get</b> <i>tile</i> <i>donecmd</i></dt> 
<dd>This is the main method of the fetcher, retrieving the image for the specified <i>tile</i>. The tile identifier is a list containing three elements, the zoom level, row, and column number of the tile, in this order. <p>The command refix <i>donecmd</i> will be invoked when the fetcher either knows the image for the tile or that no image will forthcoming. It will be invoked with either 2 or 3 arguments, i.e.</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The string <b>set</b>, the <i>tile</i>, and the image.</dd> 
<dt>[2]</dt> 
<dd>The string <b>unset</b>, and the <i>tile</i>.</dd>
<dd>These two possibilities are used to either signal the image for the <i>tile</i>, or that the <i>tile</i> has no image defined for it.</dd></dl> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>http://wiki.openstreetmap.org/wiki/Main_Page</i></dd>
</dl> <h2>KEYWORDS</h2>
<p>http, location, map, server, slippy, tile, url, zoom</p>
