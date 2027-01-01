---
title: "r.in.wms(1)"
name: "r-in-wms"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-in-wms/"
description: "r.in.wms – Downloads and imports data from OGC WMS and OGC WMTS web mapping servers."
---

<p><i></i><b>r.in.wms</b> - Downloads and imports data from OGC WMS and OGC WMTS web mapping servers.</p> <h2>KEYWORDS</h2>
<p>raster, import, OGC web services, OGC WMS, OGC WMTS</p> <h2>SYNOPSIS</h2>
<p>r.in.wms r.in.wms --help r.in.wms [-cob] url=string output=name layers=string[,string,...] [styles=string[,string,...]] [format=string] [srs=integer] [driver=string] [wms_version=string] [maxcols=integer] [maxrows=integer] [urlparams=string] [username=string] [password=string] [method=string] [gdal_createopt=string[,string,...]] [region=string] [bgcolor=string] [proxy=string] [proxy_user_pw=string] [capfile=name] [capfile_output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Get the server capabilities, print them out, then exit</dd> 
<dt><b>-o</b></dt> 
<dd>Do not request transparent data</dd> 
<dt><b>-b</b></dt> 
<dd>Keep original bands (default: create composite)</dd> 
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
<dd>Typically starts with &quot;http://&quot;</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>layers</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Layer(s) to request from the map server</dd> 
<dt><b>styles</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Layer style(s) to request from the map server</dd> 
<dt><b>format</b>=<i>string</i></dt> 
<dd>Image format requested from the server <br/> Options: <i>geotiff, tiff, jpeg, gif, png, png8</i> <br/> Default: <i>png</i></dd> 
<dt><b>srs</b>=<i>integer</i></dt> 
<dd>EPSG code of requested source projection <br/> Default: <i>4326</i></dd> 
<dt><b>driver</b>=<i>string</i></dt> 
<dd>Driver used for communication with the server <br/> Options: <i>WMS_GDAL, WMS_GRASS, WMTS_GRASS, OnEarth_GRASS</i> <br/> Default: <i>WMS_GRASS</i> <br/> <b>WMS_GDAL</b>: Download data using GDAL WMS driver <br/> <b>WMS_GRASS</b>: Download data using native GRASS-WMS driver <br/> <b>WMTS_GRASS</b>: Download data using native GRASS-WMTS driver <br/> <b>OnEarth_GRASS</b>: Download data using native GRASS-OnEarth driver</dd> 
<dt><b>wms_version</b>=<i>string</i></dt> 
<dd>WMS standard version <br/> Options: <i>1.1.0, 1.1.1, 1.3.0</i> <br/> Default: <i>1.1.1</i></dd> 
<dt><b>maxcols</b>=<i>integer</i></dt> 
<dd>Maximum columns to request at a time <br/> Default: <i>512</i></dd> 
<dt><b>maxrows</b>=<i>integer</i></dt> 
<dd>Maximum rows to request at a time <br/> Default: <i>512</i></dd> 
<dt><b>urlparams</b>=<i>string</i></dt> 
<dd>Additional query parameters to pass to the server</dd> 
<dt><b>username</b>=<i>string</i></dt> 
<dd>Username for server connection</dd> 
<dt><b>password</b>=<i>string</i></dt> 
<dd>Password for server connection</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Interpolation method to use in reprojection <br/> Options: <i>nearest, linear, cubic, cubicspline</i> <br/> Default: <i>nearest</i></dd> 
<dt><b>gdal_createopt</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>GDAL creation option(s) to pass to the output format driver <br/> In the form of &quot;NAME=VALUE&quot;, separate multiple entries with a comma</dd> 
<dt><b>region</b>=<i>string</i></dt> 
<dd>Request data for this named region instead of the current region bounds</dd> 
<dt><b>bgcolor</b>=<i>string</i></dt> 
<dd>Background color <br/> Format: 0xRRGGBB</dd> 
<dt><b>proxy</b>=<i>string</i></dt> 
<dd>HTTP proxy only GDAL driver (GDAL_HTTP_PROXY) <br/> HTTP proxy</dd> 
<dt><b>proxy_user_pw</b>=<i>string</i></dt> 
<dd>User and password for HTTP proxy only for GDAL driver (GDAL_HTTP_PROXYUSERPWD). Must be in the form of [user name]:[password]. <br/> User and password for HTTP proxy</dd> 
<dt><b>capfile</b>=<i>name</i></dt> 
<dd>Capabilities file to parse (input). It is relevant for WMTS_GRASS and OnEarth_GRASS drivers</dd> 
<dt><b>capfile_output</b>=<i>name</i></dt> 
<dd>File where the server capabilities will be saved (’c’ flag)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.in.wms</i> handles all of downloading and importing raster data from OGC WMS and OGC WMTS web mapping servers. It only needs be told the desired data to collect (bounds and resolution) via a region, the server to get the data from, and the layer or layers to get. It downloads the data in tiles, reprojects it, imports it, and patches it back together.</p> <h2>NOTES</h2>
<p>To understand the data you are getting it is necessary to look at the capabilities of the WMS server. This should be available via a capabilities request (see examples)</p>
<p>If possible, the EPSG code of the current project should be used with the <b>srs</b> option to avoid unnecessary reprojection.</p>
<p>When using GDAL WMS driver (<b>driver=WMS_GDAL</b>), the GDAL library needs to be built with WMS support, see GDAL WMS manual page for details.</p> <h3>Tiled WMS</h3>
<p>Into the parameter <b>layers</b> the name of the <i>TiledGroup</i> need to be inserted from Tile Service file. Time variable can be specified in <b>urlparams</b> parameter, e.g: urlparams=’time=2012-1-1’.</p> <h2>EXAMPLES</h2> <h3>General Get Capabilities Request</h3>
<pre># Topographic WMS with OpenStreetMap by mundialis
r.in.wms -c url=&quot;https://ows.mundialis.de/services/service?&quot;
r.in.wms -c url=&quot;https://ows.mundialis.de/services/service?&quot; | grep Name
# Czech WMS
r.in.wms -c url=&quot;https://wms.cuzk.cz/wms.asp&quot;
</pre> <h3>Download raster data from WMS server (GetMap request)</h3> <h3>Open Street Map</h3>
<pre># OSM, using WMS_GRASS driver
g.region n=90 s=-90 w=-180 e=180 res=0:10:00 -p
r.in.wms url=&quot;http://watzmann-geog.urz.uni-heidelberg.de/cached/osm&quot; layers=osm_auto:all output=osm format=png
r.info osm
</pre><pre># OSM Overlay WMS (can be used as an overlay for other maps)
r.in.wms url=&quot;http://ows.mundialis.de/services/service?&quot; layer=OSM-Overlay-WMS output=osm_overlay format=png
# TOPO-OSM-WMS
r.in.wms url=&quot;http://ows.mundialis.de/services/service?&quot; layer=TOPO-OSM-WMS output=topo_osm format=png
r.info topo_osm
# TOPO-WMS
r.in.wms url=&quot;http://ows.mundialis.de/services/service?&quot; layer=TOPO-WMS output=topo format=png
r.info topo
</pre>
<p>More OSM WMS servers can be found online, e.g. on the OSM wiki in a OSM WMS Servers list and on the WORLD_OSM_WMS page.</p> <h3>Countries and coastlines</h3>
<pre># using WMS_GRASS driver
r.in.wms url=&quot;http://www2.demis.nl/WMS/wms.asp&quot; layers=Countries,Borders,Coastline output=countries srs=4326 format=png
r.info countries
</pre> <h3>Sentinel-2 satellite cloud free global coverage</h3>
<pre># North Carolina sample data
g.region raster=elevation -p
# using WMS_GRASS driver
r.in.wms url=&quot;https://tiles.maps.eox.at/wms?&quot; layers=s2cloudless output=sentinel2 format=png
r.info sentinel2
</pre><p><i>Figure: Raleigh (NC, USA) seen by Sentinel-2 (10m resolution; image courtesy: EOX)</i></p> <h3>OGC WMTS Example</h3>
<pre># using WMTS_GRASS driver
r.in.wms url=&quot;http://gpp3-wxs.ign.fr/yourAPIkey/geoportail/wmts&quot; layers=ORTHOIMAGERY.ORTHOPHOTOS \
         output=orthophoto srs=3857 format=jpeg driver=WMTS_GRASS style=normal password=&quot;*&quot; username=&quot;*&quot;
r.info orthophoto
</pre>
<p>Note: username, password and API key can be obtained from IGN API website</p> <h3>Data covering the Czech Republic</h3>
<pre># using WMS_GRASS driver
r.in.wms url=&quot;http://wms.cuzk.cz/wms.asp&quot; layers=prehledka_kraju-linie srs=4326 output=kn format=png
</pre><pre># using WMTS_GRASS driver
r.in.wms url=&quot;http://geoportal.cuzk.cz/WMTS_ORTOFOTO/WMTService.aspx&quot; layers=orto output=orthophoto \
         srs=3857 format=jpeg driver=WMTS_GRASS style=default
r.info orthophoto
</pre>
<p>Note: data are provided by Czech office for surveying, mapping and cadastre.</p> <h3>Satellite data covering Europe</h3>
<p>Copernicus Core003 View Services - Optical VHR2 coverage over EU 2011-2013 (provided by JRC; usage is restricted to non-commercial activities): <br/>
</p>
<pre># get WMS layer list
r.in.wms -c url=&quot;http://cidportal.jrc.ec.europa.eu/copernicus/services/ows/wms/public/core003?&quot;
r.in.wms -c url=&quot;http://cidportal.jrc.ec.europa.eu/copernicus/services/ows/wms/public/core003?&quot; | grep Name
# spatial subset of Europe
# enlarging maxcols and maxrows in order to minimize impact of copyright notice in map
g.region n=56 s=47 w=5 e=16 res=0:00:10 -pa
# using WMS_GRASS driver
r.in.wms url=&quot;http://cidportal.jrc.ec.europa.eu/copernicus/services/ows/wms/public/core003?&quot; \
         layer=&quot;OI.Mosaic.NaturalColor.Feathering&quot; output=&quot;jrc_copernicus_core003_mosaik&quot; \
         maxcols=3400 maxrows=3400
r.info jrc_copernicus_core003_mosaik
# Alternatively, using WMS_GDAL driver with BIGTIFF and compression enabled
r.in.wms url=&quot;http://cidportal.jrc.ec.europa.eu/copernicus/services/ows/wms/public/core003?&quot; \
         layer=&quot;OI.Mosaic.NaturalColor.Feathering&quot; output=&quot;jrc_copernicus_core003_mosaik2&quot; \
         maxcols=3400 maxrows=3400 driver=WMS_GDAL gdal_createopt=&quot;BIGTIFF=YES,COMPRESS=DEFLATE&quot;
r.info jrc_copernicus_core003_mosaik2
</pre> <h2>REQUIREMENTS</h2>
<p><i>r.in.wms</i> requires the gdalwarp utility from the GDAL/OGR library.</p> <h2>REFERENCES</h2> <ul> <li>OGC WMS</li> <li>OGC WMTS</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.in.gdal,</i> <i>r.patch,</i> <i>r.colors,</i> <i>r.composite,</i> <i>v.in.wfs</i> <i></i></p>
<p>See also WMS support in wxGUI.</p> <h2>AUTHOR</h2>
<p>Stepan Turek, Czech Technical University in Prague, Czech Republic <br/> (bachelor’s final project 2012, mentor: Martin Landa)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.in.wms source code (history)</p>
<p>Latest change: Sunday Nov 30 23:32:48 2025 in commit: 0faf765812ccb97fe84aa60a308abc7ee40d4077</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
