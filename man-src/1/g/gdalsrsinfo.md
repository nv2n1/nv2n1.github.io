---

title: "gdalsrsinfo(1)"
name: "gdalsrsinfo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdalsrsinfo/"
description: "gdalsrsinfo – Lists info about a given SRS in number of formats (WKT, PROJ.4, etc.)"
---

<p>gdalsrsinfo – Lists info about a given SRS in number of formats (WKT, PROJ.4, etc.)</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdalsrsinfo [--help] [--help-general]
                   [--single-line] [-V] [-e][-o &lt;out_type&gt;] &lt;srs_def&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdalsrsinfo</b> utility reports information about a given SRS from one of the following:</p> <ul> <li>The filename of a dataset supported by GDAL/OGR which contains SRS information</li> <li>Any of the usual GDAL/OGR forms (complete WKT, PROJ.4, EPSG:n or a file containing the SRS)</li>
</ul><dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>--single-line</b></dt> 
<dd>Print WKT on single line</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>Validate SRS</dd>
</dl><dl> 
<dt><b>-e</b></dt> 
<dd>Search for EPSG number(s) corresponding to SRS</dd>
</dl><dl> 
<dt><b>-o &lt;out_type&gt;</b></dt> 
<dd>Output types:</dd>
</dl> <ul> <li><b>default</b>: proj4 and wkt (default option)</li> <li><b>all</b>: all options available</li> <li><b>wkt_all</b>: all wkt options available</li> <li><b>PROJJSON</b>: PROJJSON string (GDAL &gt;= 3.1 and PROJ &gt;= 6.2)</li> <li><b>proj4</b>: PROJ.4 string</li> <li><b>wkt1</b>: OGC WKT format (full)</li> <li><b>wkt_simple</b>: OGC WKT 1 (simplified)</li> <li><b>wkt_noct</b>: OGC WKT 1 (without OGC CT params)</li> <li><b>wkt_esri</b>: ESRI WKT format</li> <li><b>wkt</b>: Latest WKT version supported, currently wkt2_2019</li> <li><b>wkt2</b>: Latest WKT2 version supported, currently wkt2_2019</li> <li><b>wkt2_2015</b>: OGC WKT2:2015</li> <li><b>wkt2_2019</b>: OGC WKT2:2019 (for GDAL &lt; 3.6, use <b>wkt2_2018</b>)</li> <li><b>mapinfo</b>: Mapinfo style CoordSys format</li> <li><b>xml</b>: XML format (GML based)</li>
</ul>
<dl> 
<dt><b>&lt;srs_def&gt;</b></dt> 
<dd>may be the filename of a dataset supported by GDAL/OGR from which to extract SRS information OR any of the usual GDAL/OGR forms (complete WKT, PROJ.4, EPSG:n or a file containing the SRS)</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLE</h2> <h3>Example 1</h3>
<p>Default output</p> 
<pre>$ gdalsrsinfo EPSG:4326
PROJ.4 : +proj=longlat +datum=WGS84 +no_defs
OGC WKT2:2019 :
GEOGCRS[&quot;WGS 84&quot;,
    ENSEMBLE[&quot;World Geodetic System 1984 ensemble&quot;,
        MEMBER[&quot;World Geodetic System 1984 (Transit)&quot;],
        MEMBER[&quot;World Geodetic System 1984 (G730)&quot;],
        MEMBER[&quot;World Geodetic System 1984 (G873)&quot;],
        MEMBER[&quot;World Geodetic System 1984 (G1150)&quot;],
        MEMBER[&quot;World Geodetic System 1984 (G1674)&quot;],
        MEMBER[&quot;World Geodetic System 1984 (G1762)&quot;],
        MEMBER[&quot;World Geodetic System 1984 (G2139)&quot;],
        ELLIPSOID[&quot;WGS 84&quot;,6378137,298.257223563,
            LENGTHUNIT[&quot;metre&quot;,1]],
        ENSEMBLEACCURACY[2.0]],
    PRIMEM[&quot;Greenwich&quot;,0,
        ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
    CS[ellipsoidal,2],
        AXIS[&quot;geodetic latitude (Lat)&quot;,north,
            ORDER[1],
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
        AXIS[&quot;geodetic longitude (Lon)&quot;,east,
            ORDER[2],
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
    USAGE[
        SCOPE[&quot;Horizontal component of 3D system.&quot;],
        AREA[&quot;World.&quot;],
        BBOX[-90,-180,90,180]],
    ID[&quot;EPSG&quot;,4326]]
</pre>
<h3>Example 2: PROJ.4 output</h3> 
<pre>$ gdalsrsinfo -o proj4 lcc_esri.prj
+proj=lcc +lat_0=33.75 +lon_0=-79 +lat_1=36.1666666666667 +lat_2=34.3333333333333 +x_0=609601.22 +y_0=0 +datum=NAD83 +units=m +no_defs
</pre>

<pre>$ gdalsrsinfo -o proj4 landsat.tif
PROJ.4 : '+proj=utm +zone=19 +south +datum=WGS84 +units=m +no_defs '
</pre>
<h3>Example 3: WKT output, latest version</h3> 
<pre>$ gdalsrsinfo  -o wkt &quot;EPSG:32722&quot;
PROJCRS[&quot;WGS 84 / UTM zone 22S&quot;,
    BASEGEOGCRS[&quot;WGS 84&quot;,
        ENSEMBLE[&quot;World Geodetic System 1984 ensemble&quot;,
            MEMBER[&quot;World Geodetic System 1984 (Transit)&quot;],
            MEMBER[&quot;World Geodetic System 1984 (G730)&quot;],
            MEMBER[&quot;World Geodetic System 1984 (G873)&quot;],
            MEMBER[&quot;World Geodetic System 1984 (G1150)&quot;],
            MEMBER[&quot;World Geodetic System 1984 (G1674)&quot;],
            MEMBER[&quot;World Geodetic System 1984 (G1762)&quot;],
            MEMBER[&quot;World Geodetic System 1984 (G2139)&quot;],
            ELLIPSOID[&quot;WGS 84&quot;,6378137,298.257223563,
                LENGTHUNIT[&quot;metre&quot;,1]],
            ENSEMBLEACCURACY[2.0]],
        PRIMEM[&quot;Greenwich&quot;,0,
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
        ID[&quot;EPSG&quot;,4326]],
    CONVERSION[&quot;UTM zone 22S&quot;,
        METHOD[&quot;Transverse Mercator&quot;,
            ID[&quot;EPSG&quot;,9807]],
        PARAMETER[&quot;Latitude of natural origin&quot;,0,
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433],
            ID[&quot;EPSG&quot;,8801]],
        PARAMETER[&quot;Longitude of natural origin&quot;,-51,
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433],
            ID[&quot;EPSG&quot;,8802]],
        PARAMETER[&quot;Scale factor at natural origin&quot;,0.9996,
            SCALEUNIT[&quot;unity&quot;,1],
            ID[&quot;EPSG&quot;,8805]],
        PARAMETER[&quot;False easting&quot;,500000,
            LENGTHUNIT[&quot;metre&quot;,1],
            ID[&quot;EPSG&quot;,8806]],
        PARAMETER[&quot;False northing&quot;,10000000,
            LENGTHUNIT[&quot;metre&quot;,1],
            ID[&quot;EPSG&quot;,8807]]],
    CS[Cartesian,2],
        AXIS[&quot;(E)&quot;,east,
            ORDER[1],
            LENGTHUNIT[&quot;metre&quot;,1]],
        AXIS[&quot;(N)&quot;,north,
            ORDER[2],
            LENGTHUNIT[&quot;metre&quot;,1]],
    USAGE[
        SCOPE[&quot;Navigation and medium accuracy spatial referencing.&quot;],
        AREA[&quot;Between 54°W and 48°W, southern hemisphere between 80°S and equator, onshore and offshore. Brazil. Uruguay.&quot;],
        BBOX[-80,-54,0,-48]],
    ID[&quot;EPSG&quot;,32722]]
</pre>
<h3>Example 4: WKT output, all versions</h3> 
<pre>$ gdalsrsinfo -o wkt_all &quot;EPSG:4322&quot;
OGC WKT1 :
GEOGCS[&quot;WGS 72&quot;,
    DATUM[&quot;World_Geodetic_System_1972&quot;,
        SPHEROID[&quot;WGS 72&quot;,6378135,298.26,
            AUTHORITY[&quot;EPSG&quot;,&quot;7043&quot;]],
        AUTHORITY[&quot;EPSG&quot;,&quot;6322&quot;]],
    PRIMEM[&quot;Greenwich&quot;,0,
        AUTHORITY[&quot;EPSG&quot;,&quot;8901&quot;]],
    UNIT[&quot;degree&quot;,0.0174532925199433,
        AUTHORITY[&quot;EPSG&quot;,&quot;9122&quot;]],
    AXIS[&quot;Latitude&quot;,NORTH],
    AXIS[&quot;Longitude&quot;,EAST],
    AUTHORITY[&quot;EPSG&quot;,&quot;4322&quot;]]
OGC WKT2:2015 :
GEODCRS[&quot;WGS 72&quot;,
    DATUM[&quot;World Geodetic System 1972&quot;,
        ELLIPSOID[&quot;WGS 72&quot;,6378135,298.26,
            LENGTHUNIT[&quot;metre&quot;,1]]],
    PRIMEM[&quot;Greenwich&quot;,0,
        ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
    CS[ellipsoidal,2],
        AXIS[&quot;geodetic latitude (Lat)&quot;,north,
            ORDER[1],
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
        AXIS[&quot;geodetic longitude (Lon)&quot;,east,
            ORDER[2],
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
    SCOPE[&quot;Horizontal component of 3D system.&quot;],
    AREA[&quot;World.&quot;],
    BBOX[-90,-180,90,180],
    ID[&quot;EPSG&quot;,4322]]
OGC WKT2:2019 :
GEOGCRS[&quot;WGS 72&quot;,
    DYNAMIC[
        FRAMEEPOCH[1972]],
    DATUM[&quot;World Geodetic System 1972&quot;,
        ELLIPSOID[&quot;WGS 72&quot;,6378135,298.26,
            LENGTHUNIT[&quot;metre&quot;,1]]],
    PRIMEM[&quot;Greenwich&quot;,0,
        ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
    CS[ellipsoidal,2],
        AXIS[&quot;geodetic latitude (Lat)&quot;,north,
            ORDER[1],
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
        AXIS[&quot;geodetic longitude (Lon)&quot;,east,
            ORDER[2],
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
    USAGE[
        SCOPE[&quot;Horizontal component of 3D system.&quot;],
        AREA[&quot;World.&quot;],
        BBOX[-90,-180,90,180]],
    ID[&quot;EPSG&quot;,4322]]
OGC WKT1 (simple) :
GEOGCS[&quot;WGS 72&quot;,
    DATUM[&quot;World_Geodetic_System_1972&quot;,
        SPHEROID[&quot;WGS 72&quot;,6378135,298.26]],
    PRIMEM[&quot;Greenwich&quot;,0],
    UNIT[&quot;degree&quot;,0.0174532925199433]]
OGC WKT1 (no CT) :
GEOGCS[&quot;WGS 72&quot;,
    DATUM[&quot;World_Geodetic_System_1972&quot;,
        SPHEROID[&quot;WGS 72&quot;,6378135,298.26]],
    PRIMEM[&quot;Greenwich&quot;,0],
    UNIT[&quot;degree&quot;,0.0174532925199433]]
ESRI WKT :
GEOGCS[&quot;GCS_WGS_1972&quot;,
    DATUM[&quot;D_WGS_1972&quot;,
        SPHEROID[&quot;WGS_1972&quot;,6378135.0,298.26]],
    PRIMEM[&quot;Greenwich&quot;,0.0],
    UNIT[&quot;Degree&quot;,0.0174532925199433]]
</pre>
<h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;, Etienne Tourigny &lt;etourigny.dev-at-gmail-dot-com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
