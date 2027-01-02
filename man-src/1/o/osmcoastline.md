---
title: "osmcoastline(1)"
name: "osmcoastline"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmcoastline/"
description: "osmcoastline – extract coastline from OpenStreetMap data"
---

<p>osmcoastline – extract coastline from OpenStreetMap data</p> <h2>SYNOPSIS</h2>
<pre><code>osmcoastline [OPTIONS] --output-database=OUTPUT-DB INPUT-FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>osmcoastline</b> extracts the coastline data from the <i>INPUT-FILE</i>, usually a planet file (or the output of the <b>osmcoastline_filter</b> program, see below) and assembles all the pieces into polygons for use in map renderers etc.</p>
<p>The output is written to the Spatialite database <i>OUTPUT-DB</i>. Depending on the options it will contain the coastlines in different formats. See the description of the options below and the README.md for details.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Display usage information.</dd> 
<dt>-b, --bbox-overlap=OVERLAP</dt> 
<dd>Polygons that are too large are split into two halves (recursively if need be). Where the polygons touch the OVERLAP is added, because two polygons just touching often lead to rendering problems. The value is given in the units used for the projection (for WGS84 (EPSG: 4326) this is in degrees, for Mercator (EPSG: 3857) this is in meters). If this is set too small you might get rendering artefacts where polygons touch. The larger you set this the larger the output polygons will be. The best values depend on the map scale or zoom level you are preparing the data for. Disable the overlap by setting it to 0. Default is 0.0001 for WGS84 and 10 for Mercator.</dd> 
<dt>-c, --close-distance=DISTANCE</dt> 
<dd><b>osmcoastline</b> assembles ways tagged natural=coastline into rings. Sometimes there is a gap in the coastline in the OSM data. <b>osmcoastline</b> will close this gap if it is smaller than DISTANCE. Use 0 to disable this feature.</dd> 
<dt>-d, --debug</dt> 
<dd>Enable debugging output.</dd> 
<dt>-e, --exit-ignore-warnings</dt> 
<dd>Return with exit code 0 even if there are warnings.</dd> 
<dt>-f, --overwrite</dt> 
<dd>Overwrite output file if it already exists.</dd> 
<dt>-g, --gdal-driver=DRIVER</dt> 
<dd>Allows user to select any GDAL driver. Only “SQLite”, “GPKG” and “ESRI Shapefile” GDAL drivers have been tested. The default is “SQLite”.</dd> 
<dt>-i, --no-index</dt> 
<dd>Do not create spatial indexes in output db. The default is to create those indexes. This makes the database larger, but data access is faster.</dd> 
<dt>-l, --output-lines</dt> 
<dd>Output coastlines as lines to database file.</dd> 
<dt>-m, --max-points=NUM</dt> 
<dd>Set this to 0 to prevent splitting of large polygons and linestrings. If set to any other positive integer <b>osmcoastline</b> will try to split polygons/linestrings to not have more than this many points. Depending on the overlap defined with <b>-b</b> and the shape of the polygons it is sometimes not possible to get the polygons small enough. <b>osmcoastline</b> will warn you on STDERR if this is the case. Default is 1000.</dd> 
<dt>-o, --output-database=FILE</dt> 
<dd>Spatialite database file for output. This option must be set.</dd> 
<dt>-p, --output-polygons=land|water|both|none</dt> 
<dd>Which polygons to write out (default: land).</dd> 
<dt>-r, --output-rings</dt> 
<dd>Output rings to database file. This is used for debugging.</dd> 
<dt>-s, --srs=EPSGCODE</dt> 
<dd>Set spatial reference system/projection. Use 4326 for WGS84 or 3857 for “Web Mercator”. If you want to use the data for the usual tiled web maps, 3857 is probably right. For other uses, especially if you want to re-project to some other projection, 4326 is probably right. Other projections are currently not supported. Default is 4326.</dd> 
<dt>-S, --write-segments=FILENAME</dt> 
<dd>Write out all coastline segments to the specified file. Segments are connections between two points. The segments are written in an internal format intended for use with the <b>osmcoastline_segments</b> program only. The file includes all segments actually in the OSM data and only those. Gaps are (possibly) closed in a later stage of running <b>osmcoastline</b>, but those closing segments will not be included.</dd> 
<dt>-v, --verbose</dt> 
<dd>Gives you detailed information on what <b>osmcoastline</b> is doing, including timing.</dd> 
<dt>-V, --version</dt> 
<dd>Display program version and license information.</dd>
</dl> <h2>NOTES</h2>
<p>To speed up processing you might want to run the <b>osmcoastline_filter</b> program first. See its man page for details.</p> <h2>DIAGNOSTICS</h2>
<p><b>osmcoastline</b> exits with exit code</p>
<dl> 
<dt>0</dt> 
<dd>if everything was okay</dd> 
<dt>1</dt> 
<dd>if there were warnings while processing the coastline (unless -e is set)</dd> 
<dt>2</dt> 
<dd>if there were errors while processing the coastline</dd> 
<dt>3</dt> 
<dd>if there was a fatal error when running the program</dd> 
<dt>4</dt> 
<dd>if there was a problem with the command line arguments.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Run <b>osmcoastline</b> on a planet file using default options:</p>
<dl> 
 
<dd> <pre>osmcoastline -o coastline.db planet.osm.pbf
    </pre> </dd>
</dl>
<p>Running <b>osmcoastline_filter</b> first:</p>
<dl> 
 
<dd> <pre>osmcoastline_filter -o coastline.osm.pbf planet.osm.pbf
osmcoastline -o coastline.db coastline.osm.pbf
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>README.md</li> <li><b>osmcoastline_filter</b>(1), <b>osmcoastline_readmeta</b>(1), <b>osmcoastline_segments</b>(1), <b>osmcoastline_ways</b>(1)</li> <li><a href="https://osmcode.org/osmcoastline/">Project page</a></li> <li><a href="https://wiki.openstreetmap.org/wiki/OSMCoastline">OSMCoastline in OSM wiki</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012-2026 Jochen Topf &lt;jochen@topf.org&gt;. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
