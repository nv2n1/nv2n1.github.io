---
title: "projinfo(1)"
name: "projinfo"
section: "1"
letter: "p"
url: "/docs/linux/man/1-projinfo/"
description: "projinfo – Geodetic object and coordinate operation queries"
---

<p>projinfo – Geodetic object and coordinate operation queries</p> <h2>SYNOPSIS</h2>
<pre><code>projinfo
[-o formats] [-k crs|operation|datum|ensemble|ellipsoid] [--summary] [-q]
[[--area name_or_code] | [--bbox west_long,south_lat,east_long,north_lat]]
[--spatial-test contains|intersects]
[--crs-extent-use none|both|intersection|smallest]
[--grid-check none|discard_missing|sort|known_available]
[--pivot-crs always|if_no_direct_transformation|never|{auth:code[,auth:code]*}]
[--show-superseded] [--hide-ballpark] [--accuracy {accuracy}]
[--allow-ellipsoidal-height-as-vertical-crs]
[--boundcrs-to-wgs84]
[--authority name]
[--main-db-path path] [--aux-db-path path]*
[--dump-db-structure]
[--identify] [--3d]
[--output-id AUTH:CODE]
[--c-ify] [--single-line]
--searchpaths | --remote-data |
--list-crs [list-crs-filter] |
--dump-db-structure [{object_definition} | {object_reference}] |
{object_definition} | {object_reference} |
(-s {srs_def} [--s_epoch {epoch}] -t {srs_def} [--t_epoch {epoch}]) |
({srs_def} {srs_def})</code></pre><p>where {object_definition} or {srs_def} is one of the possibilities accepted by proj_create()</p><ul> <li>a proj-string,</li> <li>a WKT string,</li> <li>an object code (like &quot;EPSG:4326&quot;, &quot;urn:ogc:def:crs:EPSG::4326&quot;, &quot;urn:ogc:def:coordinateOperation:EPSG::1671&quot;),</li> <li>an Object name. e.g &quot;WGS 84&quot;, &quot;WGS 84 / UTM zone 31N&quot;. In that case as uniqueness is not guaranteed, heuristics are applied to determine the appropriate best match.</li> <li>a CRS name and a coordinate epoch, separated with '@'. For example &quot;&lt;ITRF2014@2025.0&gt;&quot;. (<i>added in 9.2</i>)</li> <li>a OGC URN combining references for compound coordinate reference systems (e.g &quot;&lt;urn:ogc:def:crs,crs:EPSG::2393,crs:EPSG::5717&gt;&quot; or custom abbreviated syntax &quot;EPSG:2393+5717&quot;),</li> <li>a OGC URN combining references for references for projected or derived CRSs e.g. for Projected 3D CRS &quot;UTM zone 31N / WGS 84 (3D)&quot;: &quot;&lt;urn:ogc:def:crs,crs:EPSG::4979,cs:PROJ::ENh,coordinateOperation:EPSG::16031&gt;&quot; (<i>added in 6.2</i>)</li> <li>Extension of OGC URN for CoordinateMetadata. e.g. &quot;&lt;urn:ogc:def:CoordinateMetadata:NRCAN::NAD83_CSRS_1997_MTM11_HT2_1997&gt;&quot;</li> <li>a OGC URN combining references for concatenated operations (e.g. &quot;&lt;urn:ogc:def:coordinateOperation,coordinateOperation:EPSG::3895,coordinateOperation:EPSG::1618&gt;&quot;)</li> <li>a PROJJSON string. The jsonschema is at &lt;https://proj.org/schemas/v0.4/projjson.schema.json&gt; (<i>added in 6.2</i>)</li> <li>a compound CRS made from two object names separated with &quot; + &quot;. e.g. &quot;WGS 84 + EGM96 height&quot; (<i>added in 7.1</i>)</li>
</ul><p>{object_reference} is a filename preceded by the '@' character. The file referenced by the {object_reference} must contain a valid {object_definition}.</p><p>The usage of "{srs_def} {srs_def}" is equivalent to "-s {srs_def} -t {srs_def}" (added in 9.5).</p><h2>DESCRIPTION</h2>
<p>projinfo is a program that can query information on a geodetic object, coordinate reference system (CRS) or coordinate operation, when the <b>-s</b> and <b>-t</b> options are specified, and display it under different formats (PROJ string, WKT string or PROJJSON string).</p>
<p>It can also be used to query coordinate operations available between two CRS.</p>
<p>The program is named with some reference to the GDAL gdalsrsinfo &lt;https://gdal.org/programs/gdalsrsinfo.html&gt; utility that offers partly similar services.</p>
<p>The following control parameters can appear in any order:</p> <dl> 
<dt><b>-o formats</b></dt> 
<dd>formats is a comma separated combination of: <b>all</b>, <b>default</b>, <b>PROJ</b>, <b>WKT_ALL</b>, <b>WKT2:2015</b>, <b>WKT2:2019</b>, <b>WKT1:GDAL</b>, <b>WKT1:ESRI</b>, <b>PROJJSON</b>, <b>SQL</b>. <p>Except <b>all</b> and <b>default</b>, other formats can be preceded by <b>-</b> to disable them.</p> <p><b>Note:</b></p> </dd>
</dl> <p>WKT2_2019 was previously called WKT2_2018.</p><p><b>Note:</b></p> <p>Before PROJ 6.3.0, WKT1:GDAL was implicitly calling --boundcrs-to-wgs84. This is no longer the case.</p><p><b>Note:</b></p> <p>When SQL is specified, <b>--output-id</b> must be specified.</p><dl> 
<dt><b>-k crs|operation|datum|ensemble|ellipsoid</b></dt> 
<dd>When used to query a single object with a AUTHORITY:CODE, determines the (k)ind of the object in case there are CRS, coordinate operations or ellipsoids with the same CODE. The default is crs.</dd>
</dl><dl> 
<dt><b>--summary</b></dt> 
<dd>When listing coordinate operations available between 2 CRS, return the result in a summary format, mentioning only the name of the coordinate operation, its accuracy and its area of use. <p><b>Note:</b></p> </dd>
</dl> <p>only used for coordinate operation computation</p><dl> 
<dt><b>-q</b></dt> 
<dd>Turn on quiet mode. Quiet mode is only available for queries on single objects, and only one output format is selected. In that mode, only the PROJ, WKT or PROJJSON string is displayed, without other introduction output. The output is then potentially compatible of being piped in other utilities.</dd>
</dl><dl> 
<dt><b>--area name_or_code</b></dt> 
<dd>Specify an area of interest to restrict the results when researching coordinate operations between 2 CRS. The area of interest can be specified either as a name (e.g &quot;Denmark - onshore&quot;) or a AUTHORITY:CODE (EPSG:3237) This option is exclusive of <b>--bbox</b>. <p><b>Note:</b></p> </dd>
</dl> <p>only used for coordinate operation computation</p><dl> 
<dt><b>--bbox west_long,south_lat,east_long,north_lat</b></dt> 
<dd>Specify an area of interest to restrict the results when researching coordinate operations between 2 CRS. The area of interest is specified as a bounding box with geographic coordinates, expressed in degrees in a unspecified geographic CRS. <i>west_long</i> and <i>east_long</i> should be in the [-180,180] range, and <i>south_lat</i> and <i>north_lat</i> in the [-90,90]. <i>west_long</i> is generally lower than <i>east_long</i>, except in the case where the area of interest crosses the antimeridian. <p><b>Note:</b></p> </dd>
</dl> <p>only used for coordinate operation computation</p><dl> 
<dt><b>--spatial-test contains|intersects</b></dt> 
<dd>Specify how the area of use of coordinate operations found in the database are compared to the area of use specified explicitly with <b>--area</b> or <b>--bbox</b>, or derived implicitly from the area of use of the source and target CRS. By default, projinfo will only keep coordinate operations whose are of use is strictly within the area of interest (<b>contains</b> strategy). If using the <b>intersects</b> strategy, the spatial test is relaxed, and any coordinate operation whose area of use at least partly intersects the area of interest is listed. <p><b>Note:</b></p> </dd>
</dl> <p>only used for coordinate operation computation</p><dl> 
<dt><b>--crs-extent-use none|both|intersection|smallest</b></dt> 
<dd>Specify which area of interest to consider when no explicit one is specified with <b>--area</b> or <b>--bbox</b> options. By default (<b>smallest</b> strategy), the area of use of the source or target CRS will be looked, and the one that is the smallest one in terms of area will be used as the area of interest. If using <b>none</b>, no area of interest is used. If using <b>both</b>, only coordinate operations that relate (contain or intersect depending of the <b>--spatial-test</b> strategy) to the area of use of both CRS are selected. If using <b>intersection</b>, the area of interest is the intersection of the bounding box of the area of use of the source and target CRS <p><b>Note:</b></p> </dd>
</dl> <p>only used for coordinate operation computation</p><dl> 
<dt><b>--grid-check none|discard_missing|sort|known_available</b></dt> 
<dd>Specify how the presence or absence of a horizontal or vertical shift grid required for a coordinate operation affects the results returned when researching coordinate operations between 2 CRS. The default strategy is <b>sort</b> (if <b>PROJ_NETWORK</b> is not defined). In that case, all candidate operations are returned, but the actual availability of the grids is used to determine the sorting order. That is, if a coordinate operation involves using a grid that is not available in the PROJ resource directories (determined by the <b>PROJ_DATA</b> environment variable), it will be listed in the bottom of the results. The <b>none</b> strategy completely disables the checks of presence of grids and this returns the results as if all the grids where available. The <b>discard_missing</b> strategy discards results that involve grids not present in the PROJ resource directories. The <b>known_available</b> strategy discards results that involve grids not present in the PROJ resource directories and that are not known of the CDN. This is the default strategy is <b>PROJ_NETWORK</b> is set to <b>ON</b>. <p><b>Note:</b></p> </dd>
</dl> <p>only used for coordinate operation computation</p><dl> 
<dt><b>--pivot-crs always|if_no_direct_transformation|never|{auth:code[,auth:code]*}</b></dt> 
<dd>Determine if intermediate (pivot) CRS can be used when researching coordinate operation between 2 CRS. A typical example is the WGS84 pivot. By default, projinfo will consider any potential pivot if there is no direct transformation ( <b>if_no_direct_transformation</b>). If using the <b>never</b> strategy, only direct transformations between the source and target CRS will be used. If using the <b>always</b> strategy, intermediate CRS will be considered even if there are direct transformations. It is also possible to restrict the pivot CRS to consider by specifying one or several CRS by their AUTHORITY:CODE. <p><b>Note:</b></p> </dd>
</dl> <p>only used for coordinate operation computation</p><dl> 
<dt><b>--show-superseded</b></dt> 
<dd>When enabled, coordinate operations that are superseded by others will be listed. Note that supersession is not equivalent to deprecation: superseded operations are still considered valid although they have a better equivalent, whereas deprecated operations have been determined to be erroneous and are not considered at all. <p><b>Note:</b></p> </dd>
</dl> <p>only used for coordinate operation computation</p><dl> 
<dt><b>--hide-ballpark</b></dt> 
<dd>Added in version 7.1.  <p>Hides any coordinate operation that is, or contains, a Ballpark transformation</p> <p><b>Note:</b></p> </dd>
</dl> <p>only used for coordinate operation computation</p><dl> 
<dt><b>--accuracy {accuracy}</b></dt> 
<dd>Added in version 8.0.  <p>Sets the minimum desired accuracy for returned coordinate operations.</p> <p><b>Note:</b></p> </dd>
</dl> <p>only used for coordinate operation computation</p><dl> 
<dt><b>--allow-ellipsoidal-height-as-vertical-crs</b></dt> 
<dd>Added in version 8.0.  <p>Allows exporting a geographic or projected 3D CRS as a compound CRS whose vertical CRS represents the ellipsoidal height.</p> <p><b>Note:</b></p> </dd>
</dl> <p>only used for CRS, and with WKT1:GDAL output format</p><dl> 
<dt><b>--boundcrs-to-wgs84</b></dt> 
<dd>When specified, this option researches a coordinate operation from the base geographic CRS of the single CRS, source or target CRS to the WGS84 geographic CRS, and if found, wraps those CRS into a BoundCRS object. This is mostly to be used for early-binding approaches.</dd>
</dl><dl> 
<dt><b>--authority name</b></dt> 
<dd>Specify the name of the authority into which to restrict looks up for objects, when specifying an object by name or when coordinate operations are computed. The default is to allow all authorities. <p>When used with SQL output, this restricts the authorities to which intermediate objects can belong to (the default is EPSG and PROJ). Note that the authority of the <b>--output-id</b> option will also be implicitly added.</p> </dd>
</dl><dl> 
<dt><b>--main-db-path path</b></dt> 
<dd>Specify the name and path of the database to be used by projinfo. The default is <b>proj.db</b> in the PROJ resource directories.</dd>
</dl><dl> 
<dt><b>--aux-db-path path</b></dt> 
<dd>Specify the name and path of auxiliary databases, that are to be combined with the main database. Those auxiliary databases must have a table structure that is identical to the main database, but can be partly filled and their entries can refer to entries of the main database. The option may be repeated to specify several auxiliary databases.</dd>
</dl><dl> 
<dt><b>--identify</b></dt> 
<dd>When used with an object definition, this queries the PROJ database to find known objects, typically CRS, that are close or identical to the object. Each candidate object is associated with an approximate likelihood percentage. This is useful when used with a WKT string that lacks a EPSG identifier, such as ESRI WKT1. This might also be used with PROJ strings. For example, <i>+proj=utm +zone=31 +datum=WGS84 +type=crs</i> will be identified with a likelihood of 70% to EPSG:32631</dd>
</dl><dl> 
<dt><b>--dump-db-structure</b></dt> 
<dd>Added in version 8.1.  <p>Outputs the sequence of SQL statements to create a new empty valid auxiliary database. This option can be specified as the only switch of the utility. If also specifying a CRS object and the <b>--output-id</b> option, the definition of the object as SQL statements will be appended.</p> </dd>
</dl><dl> 
<dt><b>--list-crs [list-crs-filter]</b></dt> 
<dd>Added in version 8.1.  <p>Outputs a list (authority name:code and CRS name) of the filtered CRSs from the database. If no filter is provided all authority names and types of non deprecated CRSs are dumped. list-crs-filter is a comma separated combination of: allow_deprecated,geodetic,geocentric, geographic,geographic_2d,geographic_3d,vertical,projected,compound. Affected by options <b>--authority</b>, <b>--area</b>, <b>--bbox</b> and <b>--spatial-test</b></p> <p>A visual alternative is the webpage CRS Explorer &lt;https://crs-explorer.proj.org/?all=true&gt; .</p> </dd>
</dl><dl> 
<dt><b>--3d</b></dt> 
<dd>Added in version 6.3.  <p>&quot;Promote&quot; 2D CRS(s) to their 3D version, where the vertical axis is the ellipsoidal height in metres, using the ellipsoid of the base geodetic CRS. Depending on PROJ versions and the exact nature of the CRS involved, especially before PROJ 9.1, a mix of 2D and 3D CRS could lead to 2D or 3D transformations. Starting with PROJ 9.1, both CRS need to be 3D for vertical transformation to possibly happen.</p> </dd>
</dl><dl> 
<dt><b>--output-id=AUTH:NAME</b></dt> 
<dd>Added in version 8.1.  <p>Identifier to assign to the object (for SQL output).</p> <p>It is strongly recommended that new objects should not be added in common registries, such as <b>EPSG</b>, <b>ESRI</b>, <b>IAU</b>, etc. Users should use a custom authority name instead. If a new object should be added to the official EPSG registry, users are invited to follow the procedure explained at &lt;https://epsg.org/dataset-change-requests.html&gt;.</p> <p>Combined with <b>--dump-db-structure</b>, users can create auxiliary databases, instead of directly modifying the main <b>proj.db</b> database. See the example how to export to an auxiliary database.</p> <p>Those auxiliary databases can be specified through <b>proj_context_set_database_path()</b> or the <b>PROJ_AUX_DB</b> environment variable.</p> </dd>
</dl><dl> 
<dt><b>--c-ify</b></dt> 
<dd>For developers only. Modify the string output of the utility so that it is easy to put those strings in C/C++ code</dd>
</dl><dl> 
<dt><b>--single-line</b></dt> 
<dd>Output PROJ, WKT or PROJJSON strings on a single line, instead of multiple indented lines by default.</dd>
</dl><dl> 
<dt><b>--searchpaths</b></dt> 
<dd>Added in version 7.0.  <p>Output the directories into which PROJ resources will be looked for (if not using C API such as <b>proj_context_set_search_paths()</b> that will override them.</p> </dd>
</dl><dl> 
<dt><b>--remote-data</b></dt> 
<dd>Added in version 7.0.  <p>Display information regarding if Network capabilities is enabled, and the related URL.</p> </dd>
</dl><dl> 
<dt><b>--s_epoch</b></dt> 
<dd>Added in version 9.4.  <p>Epoch of coordinates in the source CRS, as decimal year. Only applies to a dynamic CRS.</p> </dd>
</dl><dl> 
<dt><b>--t_epoch</b></dt> 
<dd>Added in version 9.4.  <p>Epoch of coordinates in the target CRS, as decimal year. Only applies to a dynamic CRS.</p> </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt>1.</dt> 
<dd>Query the CRS object corresponding to EPSG:4326</dd>
</dl>
<pre>projinfo EPSG:4326
</pre>
<p>Output:</p> 
<pre>PROJ.4 string:
+proj=longlat +datum=WGS84 +no_defs +type=crs
WKT2:2019 string:
GEOGCRS[&quot;WGS 84&quot;,
    DATUM[&quot;World Geodetic System 1984&quot;,
        ELLIPSOID[&quot;WGS 84&quot;,6378137,298.257223563,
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
        SCOPE[&quot;unknown&quot;],
        AREA[&quot;World&quot;],
        BBOX[-90,-180,90,180]],
    ID[&quot;EPSG&quot;,4326]]
</pre>
<dl> 
<dt>2.</dt> 
<dd>List the coordinate operations between NAD27 (designed with its CRS name) and NAD83 (designed with its EPSG code 4269) within an area of interest</dd>
</dl>
<pre>projinfo -s NAD27 -t EPSG:4269 --area &quot;USA - Missouri&quot;
</pre>
<p>Output:</p> 
<pre>DERIVED_FROM(EPSG):1241, NAD27 to NAD83 (1), 0.15 m, USA - CONUS including EEZ
PROJ string:
+proj=pipeline +step +proj=axisswap +order=2,1 +step +proj=unitconvert \
+xy_in=deg +xy_out=rad +step +proj=hgridshift +grids=conus \
+step +proj=unitconvert +xy_in=rad +xy_out=deg +step +proj=axisswap +order=2,1
WKT2:2019 string:
COORDINATEOPERATION[&quot;NAD27 to NAD83 (1)&quot;,
    SOURCECRS[
        GEOGCRS[&quot;NAD27&quot;,
            DATUM[&quot;North American Datum 1927&quot;,
                ELLIPSOID[&quot;Clarke 1866&quot;,6378206.4,294.978698213898,
                    LENGTHUNIT[&quot;metre&quot;,1]]],
            PRIMEM[&quot;Greenwich&quot;,0,
                ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
            CS[ellipsoidal,2],
                AXIS[&quot;geodetic latitude (Lat)&quot;,north,
                    ORDER[1],
                    ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
                AXIS[&quot;geodetic longitude (Lon)&quot;,east,
                    ORDER[2],
                    ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]]]],
    TARGETCRS[
        GEOGCRS[&quot;NAD83&quot;,
            DATUM[&quot;North American Datum 1983&quot;,
                ELLIPSOID[&quot;GRS 1980&quot;,6378137,298.257222101,
                    LENGTHUNIT[&quot;metre&quot;,1]]],
            PRIMEM[&quot;Greenwich&quot;,0,
                ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
            CS[ellipsoidal,2],
                AXIS[&quot;geodetic latitude (Lat)&quot;,north,
                    ORDER[1],
                    ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
                AXIS[&quot;geodetic longitude (Lon)&quot;,east,
                    ORDER[2],
                    ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]]]],
    METHOD[&quot;CTABLE2&quot;],
    PARAMETERFILE[&quot;Latitude and longitude difference file&quot;,&quot;conus&quot;],
    OPERATIONACCURACY[0.15],
    USAGE[
        SCOPE[&quot;unknown&quot;],
        AREA[&quot;USA - CONUS including EEZ&quot;],
        BBOX[23.81,-129.17,49.38,-65.69]],
    ID[&quot;DERIVED_FROM(EPSG)&quot;,1241]]
</pre>
<dl> 
<dt>3.</dt> 
<dd>Export an object as a PROJJSON string</dd>
</dl>
<pre>projinfo GDA94 -o PROJJSON -q
</pre>
<p>Output:</p> 
<pre>{
    &quot;type&quot;: &quot;GeographicCRS&quot;,
    &quot;name&quot;: &quot;GDA94&quot;,
    &quot;datum&quot;: {
        &quot;type&quot;: &quot;GeodeticReferenceFrame&quot;,
        &quot;name&quot;: &quot;Geocentric Datum of Australia 1994&quot;,
        &quot;ellipsoid&quot;: {
            &quot;name&quot;: &quot;GRS 1980&quot;,
            &quot;semi_major_axis&quot;: 6378137,
            &quot;inverse_flattening&quot;: 298.257222101
        }
    },
    &quot;coordinate_system&quot;: {
        &quot;subtype&quot;: &quot;ellipsoidal&quot;,
        &quot;axis&quot;: [
        {
            &quot;name&quot;: &quot;Geodetic latitude&quot;,
            &quot;abbreviation&quot;: &quot;Lat&quot;,
            &quot;direction&quot;: &quot;north&quot;,
            &quot;unit&quot;: &quot;degree&quot;
        },
        {
            &quot;name&quot;: &quot;Geodetic longitude&quot;,
            &quot;abbreviation&quot;: &quot;Lon&quot;,
            &quot;direction&quot;: &quot;east&quot;,
            &quot;unit&quot;: &quot;degree&quot;
        }
        ]
    },
    &quot;area&quot;: &quot;Australia - GDA&quot;,
    &quot;bbox&quot;: {
        &quot;south_latitude&quot;: -60.56,
        &quot;west_longitude&quot;: 93.41,
        &quot;north_latitude&quot;: -8.47,
        &quot;east_longitude&quot;: 173.35
    },
    &quot;id&quot;: {
        &quot;authority&quot;: &quot;EPSG&quot;,
        &quot;code&quot;: 4283
    }
}
</pre>
<dl> 
<dt>4.</dt> 
<dd>Exporting the SQL statements to insert a new CRS in an auxiliary database.</dd>
</dl>
<pre># Get the SQL statements for a custom CRS
projinfo &quot;+proj=merc +lat_ts=5 +datum=WGS84 +type=crs +title=my_crs&quot; --output-id HOBU:MY_CRS -o SQL -q &gt; my_crs.sql
cat my_crs.sql
# Initialize an auxiliary database with the schema of the reference database
echo &quot;.schema&quot; | sqlite3 /path/to/proj.db | sqlite3 aux.db
# Append the content of the definition of HOBU:MY_CRS
sqlite3 aux.db &lt; my_crs.db
# Check that everything works OK
projinfo --aux-db-path aux.db HOBU:MY_CRS
</pre>
<p>or more simply:</p> 
<pre># Create an auxiliary database with the definition of a custom CRS.
projinfo &quot;+proj=merc +lat_ts=5 +datum=WGS84 +type=crs +title=my_crs&quot; --output-id HOBU:MY_CRS --dump-db-structure | sqlite3 aux.db
# Check that everything works OK
projinfo --aux-db-path aux.db HOBU:MY_CRS
</pre>
<p>Output:</p> 
<pre>INSERT INTO geodetic_crs VALUES('HOBU','GEODETIC_CRS_MY_CRS','unknown','','geographic 2D','EPSG','6424','EPSG','6326',NULL,0);
INSERT INTO usage VALUES('HOBU','USAGE_GEODETIC_CRS_MY_CRS','geodetic_crs','HOBU','GEODETIC_CRS_MY_CRS','PROJ','EXTENT_UNKNOWN','PROJ','SCOPE_UNKNOWN');
INSERT INTO conversion VALUES('HOBU','CONVERSION_MY_CRS','unknown','','EPSG','9805','Mercator (variant B)','EPSG','8823','Latitude of 1st standard parallel',5,'EPSG','9122','EPSG','8802','Longitude of natural origin',0,'EPSG','9122','EPSG','8806','False easting',0,'EPSG','9001','EPSG','8807','False northing',0,'EPSG','9001',NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,0);
INSERT INTO usage VALUES('HOBU','USAGE_CONVERSION_MY_CRS','conversion','HOBU','CONVERSION_MY_CRS','PROJ','EXTENT_UNKNOWN','PROJ','SCOPE_UNKNOWN');
INSERT INTO projected_crs VALUES('HOBU','MY_CRS','my_crs','','EPSG','4400','HOBU','GEODETIC_CRS_MY_CRS','HOBU','CONVERSION_MY_CRS',NULL,0);
INSERT INTO usage VALUES('HOBU','USAGE_PROJECTED_CRS_MY_CRS','projected_crs','HOBU','MY_CRS','PROJ','EXTENT_UNKNOWN','PROJ','SCOPE_UNKNOWN');
</pre>

<pre>PROJ.4 string:
+proj=merc +lat_ts=5 +lon_0=0 +x_0=0 +y_0=0 +datum=WGS84 +units=m +no_defs +type=crs
WKT2:2019 string:
PROJCRS[&quot;my_crs&quot;,
    BASEGEOGCRS[&quot;unknown&quot;,
        ENSEMBLE[&quot;World Geodetic System 1984 ensemble&quot;,
            MEMBER[&quot;World Geodetic System 1984 (Transit)&quot;],
            MEMBER[&quot;World Geodetic System 1984 (G730)&quot;],
            MEMBER[&quot;World Geodetic System 1984 (G873)&quot;],
            MEMBER[&quot;World Geodetic System 1984 (G1150)&quot;],
            MEMBER[&quot;World Geodetic System 1984 (G1674)&quot;],
            MEMBER[&quot;World Geodetic System 1984 (G1762)&quot;],
            ELLIPSOID[&quot;WGS 84&quot;,6378137,298.257223563,
                LENGTHUNIT[&quot;metre&quot;,1]],
            ENSEMBLEACCURACY[2.0]],
        PRIMEM[&quot;Greenwich&quot;,0,
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433]],
        ID[&quot;HOBU&quot;,&quot;GEODETIC_CRS_MY_CRS&quot;]],
    CONVERSION[&quot;unknown&quot;,
        METHOD[&quot;Mercator (variant B)&quot;,
            ID[&quot;EPSG&quot;,9805]],
        PARAMETER[&quot;Latitude of 1st standard parallel&quot;,5,
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433],
            ID[&quot;EPSG&quot;,8823]],
        PARAMETER[&quot;Longitude of natural origin&quot;,0,
            ANGLEUNIT[&quot;degree&quot;,0.0174532925199433],
            ID[&quot;EPSG&quot;,8802]],
        PARAMETER[&quot;False easting&quot;,0,
            LENGTHUNIT[&quot;metre&quot;,1],
            ID[&quot;EPSG&quot;,8806]],
        PARAMETER[&quot;False northing&quot;,0,
            LENGTHUNIT[&quot;metre&quot;,1],
            ID[&quot;EPSG&quot;,8807]]],
    CS[Cartesian,2],
        AXIS[&quot;(E)&quot;,east,
            ORDER[1],
            LENGTHUNIT[&quot;metre&quot;,1]],
        AXIS[&quot;(N)&quot;,north,
            ORDER[2],
            LENGTHUNIT[&quot;metre&quot;,1]],
    ID[&quot;HOBU&quot;,&quot;MY_CRS&quot;]]
</pre>
<dl> 
<dt>5.</dt> 
<dd>Get the WKT representation of EPSG:25832 in the WKT1:GDAL output format and on a single line</dd>
</dl>
<pre>projinfo -o WKT1:GDAL --single-line EPSG:25832
</pre>
<p>Output:</p> 
<pre>WKT1:GDAL string:
PROJCS[&quot;ETRS89 / UTM zone 32N&quot;,GEOGCS[&quot;ETRS89&quot;,DATUM[&quot;European_Terrestrial_Reference_System_1989&quot;,SPHEROID[&quot;GRS 1980&quot;,6378137,298.257222101,AUTHORITY[&quot;EPSG&quot;,&quot;7019&quot;]],AUTHORITY[&quot;EPSG&quot;,&quot;6258&quot;]],PRIMEM[&quot;Greenwich&quot;,0,AUTHORITY[&quot;EPSG&quot;,&quot;8901&quot;]],UNIT[&quot;degree&quot;,0.0174532925199433,AUTHORITY[&quot;EPSG&quot;,&quot;9122&quot;]],AUTHORITY[&quot;EPSG&quot;,&quot;4258&quot;]],PROJECTION[&quot;Transverse_Mercator&quot;],PARAMETER[&quot;latitude_of_origin&quot;,0],PARAMETER[&quot;central_meridian&quot;,9],PARAMETER[&quot;scale_factor&quot;,0.9996],PARAMETER[&quot;false_easting&quot;,500000],PARAMETER[&quot;false_northing&quot;,0],UNIT[&quot;metre&quot;,1,AUTHORITY[&quot;EPSG&quot;,&quot;9001&quot;]],AXIS[&quot;Easting&quot;,EAST],AXIS[&quot;Northing&quot;,NORTH],AUTHORITY[&quot;EPSG&quot;,&quot;25832&quot;]]
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cs2cs/">cs2cs</a>(1)</b>, <b>cct(1)</b>, <b><a href="/docs/linux/man/1-geod/">geod</a>(1)</b>, <b>gie(1)</b>, <b><a href="/docs/linux/man/1-proj/">proj</a>(1)</b>, <b>projsync(1)</b></p> <h2>BUGS</h2>
<p>A list of known bugs can be found at &lt;https://github.com/OSGeo/PROJ/issues&gt; where new bug reports can be submitted to.</p> <h2>HOME PAGE</h2>
<p>&lt;https://proj.org/&gt;</p> <h2>Author</h2>
<p>Even Rouault</p> <h2>Copyright</h2>
<p>1983-2026, PROJ contributors</p>
