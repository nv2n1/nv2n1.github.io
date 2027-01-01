---
title: "v.in.wfs(1)"
name: "v-in-wfs"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-in-wfs/"
description: "v.in.wfs – Imports GetFeature from a WFS server."
---

<p><i></i><b>v.in.wfs</b> - Imports GetFeature from a WFS server.</p> <h2>KEYWORDS</h2>
<p>vector, import, OGC web services, OGC WFS</p> <h2>SYNOPSIS</h2>
<p>v.in.wfs v.in.wfs --help v.in.wfs [-lr] url=string output=name [name=string[,string,...]] [layer=string[,string,...]] [srs=string] [maximum_features=integer] [start_index=integer] [version=string] [username=string] [password=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-l</b></dt> 
<dd>Download server capabilities to ’wms_capabilities.xml’ in the current directory and exit</dd> 
<dt><b>-r</b></dt> 
<dd>Restrict fetch to features which touch the current region</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>url</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Base URL starting with ’http’ and ending in ’?’</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>name</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Comma separated names of data layers to download</dd> 
<dt><b>layer</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Name of data layers to import</dd> 
<dt><b>srs</b>=<i>string</i></dt> 
<dd>Specify alternate spatial reference system (example: EPSG:4326) <br/> The given code must be supported by the server, consult the capabilities file</dd> 
<dt><b>maximum_features</b>=<i>integer</i></dt> 
<dd>Maximum number of features to download <br/> (default: unlimited)</dd> 
<dt><b>start_index</b>=<i>integer</i></dt> 
<dd>Skip earlier feature IDs and start downloading at this one <br/> (default: start with the first feature)</dd> 
<dt><b>version</b>=<i>string</i></dt> 
<dd>version of WFS, e.g.:1.0.0 or 2.0.0 <br/> Default: <i>1.0.0</i></dd> 
<dt><b>username</b>=<i>string</i></dt> 
<dd>Username or file with username or environment variable name with username</dd> 
<dt><b>password</b>=<i>string</i></dt> 
<dd>Password or file with password or environment variable name with password</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.in.wfs</i> imports OGC WFS maps (Web Feature Service) from external servers.</p> <h2>EXAMPLES</h2> <h3>WFS import without credentials</h3>
<p>Import of Copernicus Sentinel-2 satellite scene footprints:</p>

<pre># run in Latitude-Longitude project (EPGS code 4326):
# download &quot;sentinel:mgrs&quot; layer:
v.in.wfs url=&quot;https://geoserver.mundialis.de/geoserver/sentinel/wfs?&quot; name=&quot;sentinel:mgrs&quot; output=sentinel2_mgrs
# download NRW ALKIS &quot;ave:Flurstueck&quot; attribute:
# set the AOI beforehand with g.region and limit import to current region with -r flag
v.in.wfs url=&quot;https://www.wfs.nrw.de/geobasis/wfs_nw_alkis_vereinfacht?&quot; -r output=wfs_alkis_vereinfacht srs=25832
name=&quot;ave:Flurstueck&quot; version=&quot;2.0.0&quot; layer=&quot;Flurstueck&quot;
</pre> <h3>WFS import with API key</h3>
<p>Download 25 ship wrecks from LINZ data service: <br/> (first create yourself a free API key at http://data.linz.govt.nz/p/web-services/)</p>

<pre># run in LatLong project:
URL=’http://wfs.data.linz.govt.nz/&lt;PUT YOUR API KEY HERE&gt;/wfs?’
# download list of available layers to wms_capabilities.xml
v.in.wfs -l url=&quot;$URL&quot;
</pre><p>From that file we learn that the shipwreck layer is called &quot;v:x633&quot; and that EPSG code 4326 (LatLong WGS84) is a supported SRS for this data layer.
</p><pre>v.in.wfs url=&quot;$URL&quot; output=linz_hydro_25_wrecks name=&quot;v:x633&quot; srs=&quot;EPSG:4326&quot; max=25
</pre> <h2>REQUIREMENTS</h2>
<p>The OGR library on the system needs to be compiled with Xerces C++ XML Parser support (for GML).</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.in.wms,</i> <i>v.import,</i> <i>v.in.ogr</i> <i></i></p> <h2>AUTHORS</h2>
<p>Markus Neteler, Hamish Bowman</p> <h2>SOURCE CODE</h2>
<p>Available at: v.in.wfs source code (history)</p>
<p>Latest change: Thursday Nov 06 22:27:54 2025 in commit: 298b38614712934179355ea767403d6bfea8f5f9</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
