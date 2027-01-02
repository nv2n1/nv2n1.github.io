---
title: "osmcoastline_segments(1)"
name: "osmcoastline_segments"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmcoastline_segments/"
description: "osmcoastline_segments – analyze OpenStreetMap coastline changes from segment files"
---

<p>osmcoastline_segments – analyze OpenStreetMap coastline changes from segment files</p> <h2>SYNOPSIS</h2>
<pre><code>osmcoastline_segments [OPTIONS] SEGMENT-FILE1 SEGMENT-FILE2</code></pre><h2>DESCRIPTION</h2>
<p>The <b>osmcoastline</b> program can write out all segments of the coastline into a file (when started with the <b>-S,</b> <b>--write-segments=FILE</b> option). This program can be used to compare two of those segment files in various ways to detect coastline changes between different runs of the <b>osmcoastline</b> program.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Display usage information.</dd> 
<dt>-d, --dump</dt> 
<dd>Dump segment list to stdout in plain text format.</dd> 
<dt>-g, --geom=FILENAME</dt> 
<dd>Write segments to geometry file or database using OGR.</dd> 
<dt>-f, --format=FORMAT</dt> 
<dd>OGR format for writing out geometries.</dd> 
<dt>-V, --version</dt> 
<dd>Display program version and license information.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p><b>osmcoastline_segments</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if the segment files are the same</dd> 
<dt>1</dt> 
<dd>if the segment files are different</dd> 
<dt>3</dt> 
<dd>if there was a fatal error when running the program</dd> 
<dt>4</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Just return 0 or 1 depending on whether the segments are the same in both files:</p>
<dl> 
 
<dd> <pre>osmcoastline_segments old.segments new.segments
    </pre> </dd>
</dl>
<p>Dump the list of removed and added segments to stdout:</p>
<dl> 
 
<dd> <pre>osmcoastline_segments --dump old.segments new.segments
    </pre> </dd>
</dl>
<p>Create a shapefile with the differences:</p>
<dl> 
 
<dd> <pre>osmcoastline_segments --geom=diff.shp old.segments new.segments
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>README.md</li> <li><b>osmcoastline</b>(1)</li> <li><a href="https://osmcode.org/osmcoastline/">Project page</a></li> <li><a href="https://wiki.openstreetmap.org/wiki/OSMCoastline">OSMCoastline in OSM wiki</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012-2026 Jochen Topf &lt;jochen@topf.org&gt;. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
