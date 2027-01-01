---
title: "v.profile(1)"
name: "v-profile"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-profile/"
description: "v.profile – Vector map profiling tool"
---

<p><i></i><b>v.profile</b> - Vector map profiling tool</p> <h2>KEYWORDS</h2>
<p>vector, profile, transect</p> <h2>SYNOPSIS</h2>
<p>v.profile v.profile --help v.profile [-cz] input=name [type=string[,string,...]] [where=sql_query] [layer=string] [output=string] [separator=character] [dp=integer] [format=name] buffer=float [map_output=name] [coordinates=east,north[,east,north,...]] [profile_map=name] [profile_where=sql_query] [profile_layer=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Do not print column names</dd> 
<dt><b>-z</b></dt> 
<dd>Do not print 3D vector data (z values) <br/> Only affects 3D vectors</dd> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line</i> <br/> Default: <i>point,line</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Use features only from specified layer <br/> Default: <i>1</i></dd> 
<dt><b>output</b>=<i>string</i></dt> 
<dd>Path to output text file or - for stdout <br/> Default: <i>-</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>dp</b>=<i>integer</i></dt> 
<dd>Number of significant digits <br/> Options: <i>0-32</i> <br/> Default: <i>2</i></dd> 
<dt><b>format</b>=<i>name</i></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text with pipe separator <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd> 
<dt><b>buffer</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Buffer (tolerance) for points in map units <br/> How far points can be from sampling line <br/> Default: <i>10</i></dd> 
<dt><b>map_output</b>=<i>name</i></dt> 
<dd>Name for profile line and buffer output map <br/> Profile line and buffer around it will be written</dd> 
<dt><b>coordinates</b>=<i>east,north[,</i><i>east,north</i>,...]</dt> 
<dd>Coordinates for profiling line nodes <br/> Specify profiling line vertices and nodes</dd> 
<dt><b>profile_map</b>=<i>name</i></dt> 
<dd>Profiling line map <br/> Vector map containing profiling line</dd> 
<dt><b>profile_where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions for input profile line map <br/> Use to select only one line from profiling line map</dd> 
<dt><b>profile_layer</b>=<i>integer</i></dt> 
<dd>Profiling line map layer <br/> Default: <i>1</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.profile</i> prints out distance and attributes of points/lines along a profiling line. Distance is calculated from the first profiling line coordinate pair or from the beginning of vector line. <br/> The <i>buffer</i> (tolerance) parameter sets how far point can be located from a profiling line and still be included in the output data set. <br/> The <i>output</i> map option can be used to visually check which points are profiled. The <i>buffer</i> (tolerance) setting does not affect lines. Lines are sampled at their crossing point with profiling line.</p>
<p>By default Z values are printed if input vector is a 3D map. It can be disabled with the <b>-z</b> flag. <br/> The profiling line can be provided as N,E coordinate pairs or from an input vector map. As a profiling line must be a single line, the user should use the <i>profile_where</i> parameter to select a single line from a profile input map if it contains multiple vector features.</p> <h2>NOTES</h2>
<p>Currently the module can profile only points and lines (including 3D ones). Areas and other complex features are not supported. If in future users can provide reasonable examples how area sampling should work and why it is important, area (or any other feature type) sampling can be added.</p>
<p>Due to bugs in GRASS native buffering algorithms, this module for now depends on GEOS and will not function if GRASS is compiled without GEOS. This restriction will be removed as soon as GRASS native buffer generation is fixed.</p> <h2>EXAMPLES</h2>
<p>List all geonames along part of road NC-96 (NC Basic dataset). The output will be stored in a file for later usage. We will use comma as delimiter and three numbers after decimal separator for distance. Output file will contain data for all points, that are within 500 m range to profiling line. <br/>
</p>
<pre>v.profile input=geonames@PERMANENT output=/home/user/NC_96_geonames.csv\
  separator=comma dp=3 buffer=500 profile_map=roadsmajor@PERMANENT profile_where=cat=56
# Now lets see the output:
cat NC_96_geonames.csv
Number,Distance,cat,GEONAMEID,NAME,ASCIINAME,ALTERNATEN,FEATURECLA,FEATURECOD,COUNTRYCOD,CC2,ADMIN1,POPULATION,ELEVATION,GTOPO30,TIMEZONE,MODIFICATI,PPLKEY,SRC_ID,MAINT_ID
1,360.719,26881,4482019,&quot;New Zebulon Elementary School&quot;,&quot;New Zebulon Elementary School&quot;,&quot;&quot;,&quot;S&quot;,&quot;SCH&quot;,&quot;US&quot;,&quot;&quot;,&quot;NC&quot;,0,106,91,&quot;America/Iqaluit&quot;,&quot;2006-01-15 00:00:00&quot;,0,0,0
2,846.806,22026,4476596,&quot;Little River, Township of&quot;,&quot;Little River, Township of&quot;,&quot;&quot;,&quot;A&quot;,&quot;ADMD&quot;,&quot;US&quot;,&quot;&quot;,&quot;NC&quot;,0,0,91,&quot;America/Iqaluit&quot;,&quot;2006-01-15 00:00:00&quot;,0,0,0
3,2027.918,16681,4470608,&quot;Hendricks Pond&quot;,&quot;Hendricks Pond&quot;,&quot;&quot;,&quot;H&quot;,&quot;RSV&quot;,&quot;US&quot;,&quot;&quot;,&quot;NC&quot;,0,0,91,&quot;America/Iqaluit&quot;,&quot;2006-01-15 00:00:00&quot;,0,0,0
4,2027.918,16690,4470622,&quot;Hendricks Dam&quot;,&quot;Hendricks Dam&quot;,&quot;&quot;,&quot;S&quot;,&quot;DAM&quot;,&quot;US&quot;,&quot;&quot;,&quot;NC&quot;,0,0,91,&quot;America/Iqaluit&quot;,&quot;2006-01-15 00:00:00&quot;,0,0,0
5,2999.214,39338,4496159,&quot;Union Chapel&quot;,&quot;Union Chapel&quot;,&quot;&quot;,&quot;&quot;,&quot;&quot;,&quot;US&quot;,&quot;&quot;,&quot;NC&quot;,0,0,96,&quot;America/Iqaluit&quot;,&quot;2006-01-15 00:00:00&quot;,0,0,0
6,3784.992,43034,4500325,&quot;Zebulon Airport&quot;,&quot;Zebulon Airport&quot;,&quot;&quot;,&quot;S&quot;,&quot;AIRP&quot;,&quot;US&quot;,&quot;&quot;,&quot;NC&quot;,0,108,98,&quot;America/Iqaluit&quot;,&quot;2006-01-15 00:00:00&quot;,0,0,0
</pre>
<p>Create river valley crossection and provide river marker (Spearfish dataset): <br/>
</p>
<pre># Take elevation samples
r.profile input=elevation.dem@PERMANENT output=/home/user/elevation.profile \
  profile=600570.27364,4920613.41838,600348.034348,4920840.38617
# Now get distance to place where river marker should be set
v.profile input=streams@PERMANENT output=/home/user/river_profile.csv \
  east_north=600570.27364,4920613.41838,600348.034348,4920840.38617
</pre> <h2>BUGS</h2>
<p>Strings are enclosed in double quotes &quot;, still quotes within string are not escaped.</p>
<p>Output does not contain Vector CAT values. Only way how to get CAT value is from the attribute table.</p>
<p>If sampled feature (point, line) contains multiple attribute entries (has multiple CAT values), only the first one is reported. If this is a limitation in some practical use case, a feature request in GRASS issue tracker should be opened.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.profile,</i> <i>Linear Referencing System</i> <i></i></p> <h2>AUTHOR</h2>
<p>Maris Nartiss</p> <h2>SOURCE CODE</h2>
<p>Available at: v.profile source code (history)</p>
<p>Latest change: Sunday Jan 25 10:11:34 2026 in commit: 662eb2196d98b7b68c137e7ec02380a16b8eea64</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
