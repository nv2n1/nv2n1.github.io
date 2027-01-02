---
title: "Tirex::Metatile(3)"
name: "tirex-metatile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-metatile/"
description: "Tirex::Metatile – A Metatile"
---

<p>Tirex::Metatile – A Metatile</p> <h2>SYNOPSIS</h2>
<pre><code>my $mt = Tirex::Metatile-&gt;new( map =&gt; 'osm', x =&gt; 16, y =&gt; 12, z=&gt; 12 );</code></pre><h2>DESCRIPTION</h2>
<p>A metatile.</p> <h2>METHODS</h2> <h3>Tirex::Metatile-&gt;new( ... )</h3>
<p>Create new metatile object.</p>
<p>A metatile always needs the following parameters:</p>

<pre> map  the map config to use for rendering
 x    metatile x coordinate
 y    metatile y coordinate
 z    zoom level
</pre>
<p>You can give any x and y coordinate in the range 0 .. 2^z-1. It will be rounded down to the next tile coordinate.</p>
<p>Croaks if there is a problem with the parameters.</p> <h3>Tirex::Metatile-&gt;new_from_filename_and_map($filename, $map)</h3>
<p>Create metatile from filename. The first directory element must be the zoom level.</p>
<p>Optionally, the filename can start with '/' or './'.</p> <h3>Tirex::Metatile-&gt;new_from_lon_lat(map =&gt; $map, lon =&gt; $lon, lat =&gt; $lat, z =&gt; $z)</h3>
<p>Create metatile from zoom, longitude, and latitude.</p> <h3>$mt-&gt;<b>get_x()</b></h3>
<p>Get x coordinate.</p> <h3>$mt-&gt;<b>get_y()</b></h3>
<p>Get y coordinate.</p> <h3>$mt-&gt;<b>get_x()</b></h3>
<p>Get zoom.</p> <h3>$mt-&gt;<b>get_map()</b></h3>
<p>Get map.</p> <h3>$mt-&gt;<b>to_s()</b></h3>
<p>Return string describing this metatile in the format 'map=MAP z=Z x=X y=Y'</p> <h3>$mt-&gt;equals($other_metatile)</h3>
<p>Returns true if both metatiles are the same, false otherwise.</p>
<p>The same tile means: same map, same x and y coordinates and same zoom level.</p> <h3>$mt-&gt;<b>up()</b></h3>
<p>Return the metatile one zoom level above this metatile that contains this metatile.</p> <h3>$mt-&gt;<b>get_filename()</b></h3>
<p>Return filename for this metatile.</p>
<p>Format is something like: <br/> [zoom]/[path].meta</p>

<pre>  zoom          zoom level
  path          path with 4 directory elements and a filename
                based on x and y coordinates
</pre> <h3>$mt-&gt;<b>exists()</b></h3>
<p>Does the metatile file for this metatile exist?</p> <h3>$mt-&gt;older($time)</h3>
<p>Is the metatile file older than the given time?</p>
<p>Returns 2 if the file doesn't exist.</p> <h3>$mt-&gt;newer($time)</h3>
<p>Is the metatile file newer than the given time?</p>
<p>Returns 2 if the file doesn't exist.</p> <h3>$mt-&gt;<b>size()</b></h3>
<p>Return size of the metatile file.</p>
