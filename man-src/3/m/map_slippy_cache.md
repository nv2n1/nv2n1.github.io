---
title: "map_slippy_cache(3)"
name: "map_slippy_cache"
section: "3"
letter: "m"
url: "/docs/linux/man/3-map_slippy_cache/"
description: "map::slippy::cache – Management of a tile cache in the local filesystem"
---

<p>map::slippy::cache – Management of a tile cache in the local filesystem</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require Tk 8.6</p><p>package require map::slippy</p><p>package require map::slippy::cache ?0.5?</p><p>::map::slippy::cache cacheName cachedir provider</p><p>cacheName valid tile ?msgvar?</p><p>cacheName exists tile</p><p>cacheName get tile donecmd</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class for managing a cache of tiles for slippy-based maps in the local filesystem.</p>
<p><i>BEWARE</i>, <i>Attention</i> Version <i>0.5</i> is <i>NOT backward compatible</i> with version 0.3 and earlier. This is due to switching this package's internals to the use of version 0.8 of <b>map::slippy</b>.</p> <h2>API</h2>
<dl> 
<dt><b>::map::slippy::cache</b> <i>cacheName</i> <i>cachedir</i> <i>provider</i></dt> 
<dd>Creates the cache <i>cacheName</i> and configures it with both the path to the directory contaiing the locally cached tiles (<i>cachedir</i>), and the command prefix from which it will pull tiles asked for and not yet known to the cache itself (<i>provider</i>). <p>The result of the command is <i>cacheName</i>.</p> </dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt><i>cacheName</i> <b>valid</b> <i>tile</i> ?<i>msgvar</i>?</dt> 
<dd>This method checks the validity of a the given <i>tile</i> identifier. This is a convenience wrapper to <b>::map::slippy tile valid</b> and has the same interface.</dd> 
<dt><i>cacheName</i> <b>exists</b> <i>tile</i></dt> 
<dd>This methods tests whether the cache contains the specified <i>tile</i> or not. The result is a boolean value, <b>true</b> if the tile is known, and <b>false</b> otherwise. The tile is identified by a list containing three elements, zoom level, row, and column number, in this order.</dd> 
<dt><i>cacheName</i> <b>get</b> <i>tile</i> <i>donecmd</i></dt> 
<dd>This is the main method of the cache, retrieving the image for the specified <i>tile</i> from the cache. The tile identifier is a list containing three elements, the zoom level, row, and column number of the tile, in this order. <p>The command refix <i>donecmd</i> will be invoked when the cache either knows the image for the tile or that no image will forthcoming. It will be invoked with either 2 or 3 arguments, i.e.</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The string <b>set</b>, the <i>tile</i>, and the image.</dd> 
<dt>[2]</dt> 
<dd>The string <b>unset</b>, and the <i>tile</i>.</dd>
<dd>These two possibilities are used to either signal the image for the <i>tile</i>, or that the <i>tile</i> has no image defined for it. <p>When the cache has no information about the tile it will invoke the <i>provider</i> command prefix specified during its construction, adding three arguments: The string <b>get</b>, the <i>tile</i>, and a callback into the cache. The latter will be invoked by the provider to either transfer the image to the cache, or signal that the tile has no image.</p> <p>When multiple requests for the same tile are made only one request will be issued to the provider.</p> </dd></dl> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>http://wiki.openstreetmap.org/wiki/Main_Page</i></dd>
</dl> <h2>KEYWORDS</h2>
<p>cache, filesystem, location, map, slippy, tile, zoom</p>
