---
title: "g.proj(1)"
name: "g-proj"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-proj/"
description: "g.proj – Prints or modifies GRASS projection information files (in various co-ordinate system descriptions). Can also be used to create new GRASS projects."
---

<p><i></i><b>g.proj</b> - Prints or modifies GRASS projection information files (in various co-ordinate system descriptions). <br/> Can also be used to create new GRASS projects.</p> <h2>KEYWORDS</h2>
<p>general, projection, create project</p> <h2>SYNOPSIS</h2>
<p>g.proj g.proj --help g.proj [-pgdjfwetc] [georef=file] [wkt=file] [srid=params] [proj4=params] [epsg=code] [list_codes=string] [datum=name] [datum_trans=index] [project=name] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Print projection information</dd> 
<dt><b>-g</b></dt> 
<dd>Print projection information in shell script style [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
<dt><b>-d</b></dt> 
<dd>Verify datum information and print transformation parameters</dd> 
<dt><b>-j</b></dt> 
<dd>Print projection information in PROJ.4 format [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=proj4 instead.</dd> 
<dt><b>-f</b></dt> 
<dd>Print ’flat’ output with no linebreaks (applies to WKT and PROJ.4 output)</dd> 
<dt><b>-w</b></dt> 
<dd>Print projection information in WKT format [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=wkt instead.</dd> 
<dt><b>-e</b></dt> 
<dd>Use ESRI-style format (applies to WKT output only)</dd> 
<dt><b>-t</b></dt> 
<dd>Force override of datum transformation information in input co-ordinate system</dd> 
<dt><b>-c</b></dt> 
<dd>Modify current project’s projection files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>georef</b>=<i>file</i></dt> 
<dd>Name of georeferenced data file to read projection information from</dd> 
<dt><b>wkt</b>=<i>file</i></dt> 
<dd>Name of ASCII file containing a WKT projection description <br/> ’-’ for standard input</dd> 
<dt><b>srid</b>=<i>params</i></dt> 
<dd>Spatial reference ID with authority name and code <br/> E.g. EPSG:4326 or urn:ogc:def:crs:EPSG::4326</dd> 
<dt><b>proj4</b>=<i>params</i></dt> 
<dd>PROJ.4 projection description <br/> ’-’ for standard input</dd> 
<dt><b>epsg</b>=<i>code</i></dt> 
<dd>EPSG projection code <br/> Options: <i>1-1000000</i></dd> 
<dt><b>list_codes</b>=<i>string</i></dt> 
<dd>List codes for given authority, e.g. EPSG, and exit <br/> Options: <i>EPSG, ESRI, IAU_2015, IGNF, NKG, NRCAN, OGC, PROJ</i></dd> 
<dt><b>datum</b>=<i>name</i></dt> 
<dd>Datum (overrides any datum specified in input co-ordinate system) <br/> Accepts standard GRASS datum codes, or &quot;list&quot; to list and exit</dd> 
<dt><b>datum_trans</b>=<i>index</i></dt> 
<dd>Index number of datum transform parameters <br/> &quot;0&quot; for unspecified or &quot;-1&quot; to list and exit <br/> Options: <i>-1-100</i> <br/> Default: <i>0</i></dd> 
<dt><b>project</b>=<i>name</i></dt> 
<dd>Name of new project (location) to create</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, shell, wkt, projjson, proj4</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>shell</b>: shell script style text output <br/> <b>wkt</b>: Well-known text output <br/> <b>projjson</b>: JSON (JavaScript Object Notation) version of WKT <br/> <b>proj4</b>: PROJ.4 style text output</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.proj</i> provides a means of converting a coordinate reference system (CRS) description between various formats.</p>
<p>For an introduction to map projections (with PROJ),see the manual page of r.proj.</p>
<p>If compiled without OGR present, the functionality is limited to:</p> <ul> <li>Reporting the CRS information for the current project (previously called location), either in conventional GRASS (<b>-p</b> flag) or PROJ (<b>-j</b> flag) format</li> <li>Changing the datum, or reporting and modifying the datum transformation parameters, for the current project</li>
</ul> <p>When compiled with OGR, functionality is increased and allows output of the CRS information in the Well-Known Text (WKT) format popularised by PROJ and GDAL. In addition, if one of the parameters <i>georef</i>, <i>wkt</i>, <i>proj4</i> or <i>epsg</i> is specified, rather than being read from the current project, the CRS information is imported from an external source as follows:</p>
<dl> 
<dt>georef=<i>filename</i></dt> 
<dd><i>g.proj</i> attempts to invoke GDAL and OGR in turn to read a georeferenced file <i>filename</i>. The CRS information will be read from this file. If the file is not georeferenced or cannot be read, XY (unprojected) will be used.</dd> 
<dt>wkt=<i>filename</i> or <b>-</b></dt> 
<dd>The file <i>filename</i> should contain a CRS description in WKT format with or without line-breaks (e.g. a ’.prj’ file). If <b>-</b> is given for the filename, the WKT description will be read from stdin rather than a file.</dd> 
<dt>proj4=<i>description</i> or <b>-</b></dt> 
<dd><i>description</i> should be a CRS description in PROJ format, enclosed in quotation marks if there are any spaces. If <b>-</b> is given for <i>description</i>, the PROJ description will be read from stdin rather than as a directly-supplied command-line parameter.</dd> 
<dt>epsg=<i>number</i></dt> 
<dd><i>number</i> should correspond to the index number of a valid co-ordinate system in the EPSG database. EPSG code support is based upon a local copy of the GDAL CSV co-ordinate system and datum information files, stored in the directory $GISBASE/etc/proj/ogr_csv. These can be updated if necessary to support future revisions of the EPSG database.</dd>
</dl>
<p>If datum information is incorrect or missing in the input co-ordinate system definition (e.g. PROJ descriptions have very limited support for specifying datum names), a GRASS datum abbreviation can instead be supplied using the <i>datum</i> parameter. This will override any datum contained in the input co-ordinate system, and discard any datum transformation parameters. Enter datum=<i>list</i> to return a list of all the datums supported by GRASS. Since any existing datum transformation parameters will have been discarded, the <i>datumtrans</i> parameter should in general always be used in conjunction with <i>datum</i>.</p>
<p>The <b>-p</b>, <b>-j</b>, <b>-w</b>, etc. flags are all functional when importing CRS information from an external source, meaning that <i>g.proj</i> can be used to convert between representations of the information. It is not required that either the input or output be in GRASS format.</p>
<p>In addition however, if the <b>-c</b> flag is specified, <i>g.proj</i> will create new GRASS CRS files (PROJ_INFO, PROJ_UNITS, WIND and DEFAULT_WIND) based on the imported information. If the <i>project</i> parameter is specified in addition to <b>-c</b>, then a new project will be created. Otherwise the CRS information files in the current project will be overwritten. The program will not warn before doing this.</p>
<p>The final mode of operation of <i>g.proj</i> is to report on the datum information and datum transformation parameters associated with the co-ordinate system. The <b>-d</b> flag will report a human-readable summary of this.</p> <h2>NOTES</h2>
<p>If the input co-ordinate system contains a datum name but no transformation parameters, and there is more than one suitable parameter set available (according to the files datum.table and datumtransform.table in $GISBASE/etc/proj), <i>g.proj</i> will check the value of the <i>datumtrans</i> option and act according to the following:</p> <ul> <li>-1: List available parameter sets in a GUI-parsable (but also human-readable) format and exit.</li> <li>0 (default): Continue without specifying parameters - if used when creating a project, other GRASS modules will use the &quot;default&quot; (likely non-optimum) parameters for this datum if necessary in the future.</li> <li>Any other number less than or equal to the number of parameter sets available for this datum: Choose this parameter set and add it to the co-ordinate system description.</li>
</ul><p>If the <b>-t</b> flag is specified, the module will attempt to change the datum transformation parameters using one of the above two methods even if a valid parameter set is already specified in the input co-ordinate system. This can be useful to change the datum information for an existing project.</p><p>Output is simply based on the input CRS information. g.proj does not attempt to verify that the co-ordinate system thus described matches a pre-defined existing system in use in the world. In particular, this means there may be no authority names and codes in the WKT output.</p>
<p>WKT format shows the false eastings and northings in the projected unit (e.g. meters, feet) but in PROJ format it should always be given in meters.</p>
<p>PROJJSON format is a JSON version of the WKT format, see the PROJJSON specification</p>
<p>The maximum size of input WKT or PROJ CRS descriptions is limited to 8000 bytes.</p> <h2>EXAMPLES</h2> <h3>Print information</h3>
<p>Print the CRS information for the current project: <br/>
</p>
<pre>g.proj -p
</pre>
<p>List the possible datum transformation parameters for the current project: <br/>
</p>
<pre>g.proj -t datumtrans=-1
</pre> <h3>Create projection (PRJ) file</h3>
<p>Create a ’.prj’ file in ESRI format corresponding to the current project: <br/>
</p>
<pre>g.proj -wef &gt; irish_grid.prj
</pre> <h3>Read CRS from file</h3>
<p>Read the CRS information from a GeoTIFF file and print it in PROJ format: <br/>
</p>
<pre>g.proj -jf georef=ASTER_DEM20020508161837.tif
</pre>
<p>Convert the PROJ CRS description contained in a text file to WKT format: <br/>
</p>
<pre>cat proj4.description | g.proj -w proj4=-
</pre> <h3>Create new project</h3>
<p>Create a new project with the coordinate system referred to by EPSG code 4326 (Latitude-Longitude/WGS84), without explicitly specifying datum transformation parameters: <br/>
</p>
<pre>g.proj -c epsg=4326 project=latlong
</pre>
<p>Create a new project with the coordinate system referred to by EPSG code 3857 (Pseudo-Mercator Projection) <br/>
</p>
<pre>g.proj -c epsg=3857 project=google
</pre>
<p>Create a new project with the coordinate system referred to by EPSG code 29900 (Irish Grid), selecting datum transformation parameter set no. 2: <br/>
</p>
<pre># list available datums for EPSG code 29900
g.proj -t datumtrans=-1 epsg=29900
g.proj -c epsg=29900 datumtrans=2 project=irish_grid
</pre>
<p>Create a new project with the same coordinate system as the current project, but forcing a change to datum transformation parameter set no. 1: <br/>
</p>
<pre>g.proj -c project=newloc -t datumtrans=1
</pre>
<p>Create a new project with the coordinate system from a WKT definition stored in a text file: <br/>
</p>
<pre>g.proj -c wkt=irish_grid.prj project=irish_grid
</pre>
<p>Create a new project from a PROJ description, explicitly specifying a datum and using the default datum transformation parameters: <br/>
</p>
<pre>g.proj -c project=spain proj4=&quot;+proj=utm +zone=30 +ellps=intl&quot; datum=eur50 datumtrans=0
</pre> <h3>Using g.proj output for GDAL/OGR tools</h3>
<p>Reproject external raster map to current GRASS project (does not always make sense!) using the GDAL ’gdalwarp’ tool. We recommend to use the ERDAS/Img format and not to use the ESRI style of WKT: <br/>
</p>
<pre># example for 30x30 pixel resolution (enforce with -tr to avoid odd values)
gdalwarp -of HFA -tr 30 30 -t_srs &quot;`g.proj -wf`&quot; aster.img aster_tmerc.img
</pre>
<p>Reproject external vector map to current GRASS project using the OGR ’ogr2ogr’ tool: <br/>
</p>
<pre>ogr2ogr -t_srs &quot;`g.proj -wf`&quot; polbnda_italy_GB_ovest.shp polbnda_italy_LL.shp
</pre> <h2>REFERENCES</h2>
<p>PROJ: Projection/datum support library <br/> GDAL raster library and toolset <br/> OGR vector library and toolset</p>
<p><b>Further reading</b></p> <ul> <li>ASPRS Grids and Datum</li> <li>MapRef - The Collection of Map Projections and Reference Systems for Europe</li> <li>Projections Transform List (PROJ)</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>m.proj,</i> <i>r.proj,</i> <i>v.proj,</i> <i>r.import,</i> <i>r.in.gdal,</i> <i>v.import,</i> <i>v.in.ogr</i> <i></i></p> <h2>AUTHOR</h2>
<p>Paul Kelly</p> <h2>SOURCE CODE</h2>
<p>Available at: g.proj source code (history)</p>
<p>Latest change: Monday Dec 08 21:47:55 2025 in commit: d3c6479bef77a58e3b5d85259303dbfb9c1babe8</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
