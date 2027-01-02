---
title: "osmcoastline_ways(1)"
name: "osmcoastline_ways"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmcoastline_ways/"
description: "osmcoastline_ways – extract coastline ways from OpenStreetMap data"
---

<p>osmcoastline_ways – extract coastline ways from OpenStreetMap data</p> <h2>SYNOPSIS</h2>
<pre><code>osmcoastline_ways INPUT-FILE [OUTPUT-DB]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Display usage information.</dd> 
<dt>-V, --version</dt> 
<dd>Display program version and license information.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>osmcoastline_ways</b> extracts coastline ways from OSM data and writes them into a Spatialite database. The output data is meant for debugging and statistics. Use the <b>osmcoastline</b> program to assemble coastlines for “real” use.</p>
<p>You have to run <b>osmcoastline_ways</b> on the output of the <b>osmcoastline_filter</b> program, otherwise it will not work correctly!</p>
<p>The data is written to the Spatialite database <i>OUTPUT-DB</i>. If <i>OUTPUT-DB</i> is not set, the default “coastline-ways.db” is used. A single table “ways” is written. It contains the IDs of all ways, their geometries, and the contents of their “name” and “source” tags.</p>
<p><b>osmcoastline_ways</b> outputs the sum of all way lengths.</p> <h2>SEE ALSO</h2>
<ul> <li><b>osmcoastline</b>(1), <b>osmcoastline_filter</b>(1)</li> <li><a href="https://osmcode.org/osmcoastline/">Project page</a></li> <li><a href="https://wiki.openstreetmap.org/wiki/OSMCoastline">OSMCoastline in OSM wiki</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012-2026 Jochen Topf &lt;jochen@topf.org&gt;. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
