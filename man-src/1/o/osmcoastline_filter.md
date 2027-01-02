---
title: "osmcoastline_filter(1)"
name: "osmcoastline_filter"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmcoastline_filter/"
description: "osmcoastline_filter – filter coastline data from OpenStreetMap file"
---

<p>osmcoastline_filter – filter coastline data from OpenStreetMap file</p> <h2>SYNOPSIS</h2>
<p>osmcoastline_filter --output=OUTPUT_FILE INPUT-FILE</p><p>osmcoastline_filter --help</p><h2>DESCRIPTION</h2>
<p><b>osmcoastline_filter</b> is used to filter all nodes and ways needed for building the coastlines from an OSM planet. The data is written to the output file in PBF format.</p>
<p>This output file will be a lot smaller (less than 1%) than the original planet file, but it contains everything needed to assemble the coastline and land or water polygons.</p>
<p>If you are playing around or want to run <b>osmcoastline</b> several times with different parameters, run <b>osmcoastline_filter</b> once first and use its output as the input for <b>osmcoastline</b>.</p>
<p><b>osmcoastline_filter</b> can read any file format supported by libosmium (in particular this is PBF, XML, and OPL files), but write only PBF files. PBF files are much smaller and faster to read and write than XML files. The output file will first contain all ways tagged “natural=coastline”, then all nodes used for those ways (and all nodes tagged “natural=coastline”). Having the ways first and the nodes later in the file is unusual for OSM files, but the <b>osmcoastline</b> and <b>osmcoastline_ways</b> programs work fine with it.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-f, --format</dt> 
<dd>Set output format options (default: pbf).</dd> 
<dt>-h, --help</dt> 
<dd>Display usage information and exit.</dd> 
<dt>-o, --output=OSMFILE</dt> 
<dd>Where to write output (default: none).</dd> 
<dt>-v, --verbose</dt> 
<dd>Enable verbose output.</dd> 
<dt>-V, --version</dt> 
<dd>Display program version and license information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Run it as follows:</p>
<dl> 
 
<dd> <pre>osmcoastline_filter -o coastline-data.osm.pbf planet.osm.pbf
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b>osmcoastline</b>(1), <b>osmcoastline_ways</b>(1)</li> <li><a href="https://osmcode.org/osmcoastline/">Project page</a></li> <li><a href="https://wiki.openstreetmap.org/wiki/OSMCoastline">OSMCoastline in OSM wiki</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012-2026 Jochen Topf &lt;jochen@topf.org&gt;. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
