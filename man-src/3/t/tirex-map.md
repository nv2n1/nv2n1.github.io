---
title: "Tirex::Map(3)"
name: "tirex-map"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-map/"
description: "Tirex::Map – A Tirex map configuration"
---

<p>Tirex::Map – A Tirex map configuration</p> <h2>SYNOPSIS</h2>
<pre><code>my $map = Tirex::Map-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>A Tirex map configuration. It always contains the name, tile directory and zoom range for this map. Depending on the backend there can be more options.</p> <h2>METHODS</h2> <h3>Tirex::Map-&gt;get('foo')</h3>
<p>Get map by name.</p> <h3>Tirex::Map-&gt;<b>clear()</b>;</h3>
<p>Clear list of maps.</p> <h3>Tirex::Map-&gt;get_map_for_metatile($metatile)</h3>
<p>Get map for a metatile.</p>
<p>Will croak if the map named in the metatile does not exist. Will also croak if the zoom given in the metatile is out of range.</p> <h3>Tirex::Map-&gt;new( ... )</h3>
<p>Create new map configuration.</p>
<p>Default values for minimum zoom (minz) is 0, for maximum zoom (maxz) it's 17.</p> <h3>Tirex::Map-&gt;new_from_configfile($filename, $renderer)</h3>
<p>Create new map config from a file for a given renderer.</p>
<p>Croaks if the file does not exist.</p> <h3>$map-&gt;<b>get_name()</b></h3>
<p>Get name of this map.</p> <h3>$map-&gt;<b>get_renderer()</b></h3>
<p>Get renderer of this map.</p> <h3>$map-&gt;<b>get_filename()</b></h3>
<p>Get filename of config file for this map. This only works if the map was created from a config file. Otherwise it will return undef.</p> <h3>$map-&gt;<b>get_tiledir()</b></h3>
<p>Get tile directory of this map.</p> <h3>$map-&gt;<b>get_minz()</b></h3>
<p>Get minimum zoom value of this map.</p> <h3>$map-&gt;<b>get_maxz()</b></h3>
<p>Get maximum zoom of this map.</p> <h3>$map-&gt;<b>to_s()</b>;</h3>
<p>Return human readable description of this map.</p> <h3>$map-&gt;<b>to_hash()</b>;</h3>
<p>Return parameters of this map as hash.</p> <h3>Tirex::Map-&gt;<b>status()</b>;</h3>
<p>Return status of all configured maps.</p>
