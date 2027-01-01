---
title: "v.in.ascii(1)"
name: "v-in-ascii"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-in-ascii/"
description: "v.in.ascii – Creates a vector map from an ASCII points file or ASCII vector file."
---

<p><i></i><b>v.in.ascii</b> - Creates a vector map from an ASCII points file or ASCII vector file.</p> <h2>KEYWORDS</h2>
<p>vector, import, ASCII, level1, area, line, point</p> <h2>SYNOPSIS</h2>
<p>v.in.ascii v.in.ascii --help v.in.ascii [-zentbri] input=name output=name [format=string] [separator=character] [text=character] [skip=integer] [columns=string] [x=integer] [y=integer] [z=integer] [cat=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-z</b></dt> 
<dd>Create 3D vector map</dd> 
<dt><b>-e</b></dt> 
<dd>Create a new empty vector map and exit. Nothing is read from input.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not expect a header when reading in standard format</dd> 
<dt><b>-t</b></dt> 
<dd>Do not create table in points mode</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build topology <br/> Do not build topology in points mode</dd> 
<dt><b>-r</b></dt> 
<dd>Only import points falling within current region (points mode)</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore broken line(s) in points mode</dd> 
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
<dd>Name of input file to be imported <br/> ’-’ for standard input</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>format</b>=<i>string</i></dt> 
<dd>Input file format <br/> Options: <i>point, standard</i> <br/> Default: <i>point</i> <br/> <b>point</b>: simple x,y[,z] list <br/> <b>standard</b>: GRASS vector ASCII format</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>pipe</i></dd> 
<dt><b>text</b>=<i>character</i></dt> 
<dd>Text delimiter <br/> Special characters: doublequote, singlequote, none</dd> 
<dt><b>skip</b>=<i>integer</i></dt> 
<dd>Number of header lines to skip at top of input file (points mode) <br/> Default: <i>0</i></dd> 
<dt><b>columns</b>=<i>string</i></dt> 
<dd>Column definition in SQL style (points mode) <br/> For example: ’x double precision, y double precision, cat int, name varchar(10)’</dd> 
<dt><b>x</b>=<i>integer</i></dt> 
<dd>Number of column used as x coordinate (points mode) <br/> First column is 1 <br/> Default: <i>1</i></dd> 
<dt><b>y</b>=<i>integer</i></dt> 
<dd>Number of column used as y coordinate (points mode) <br/> First column is 1 <br/> Default: <i>2</i></dd> 
<dt><b>z</b>=<i>integer</i></dt> 
<dd>Number of column used as z coordinate (points mode) <br/> First column is 1. If 0, z coordinate is not used <br/> Default: <i>0</i></dd> 
<dt><b>cat</b>=<i>integer</i></dt> 
<dd>Number of column used as category (points mode) <br/> First column is 1. If 0, unique category is assigned to each row and written to new column ’cat’ <br/> Default: <i>0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.in.ascii</i> converts a vector map in GRASS ASCII vector format to a vector map in binary format. The module may import two formats:</p> <ul> <li><b>standard</b> contains all data types, each coordinate on one row</li> <li><b>point</b> (default) reads only points, each point defined on one row. Values are separated by a user-definable delimiter. If the <b>columns</b> option is not defined, default names are used. It is possible to specify the column order for the x,y,z coordinates and category values.</li>
</ul> <p><i>v.out.ascii</i> performs the function of <i>v.in.ascii</i> in reverse; i.e., it converts vector maps in binary format to GRASS ASCII vector format. These two companion programs are useful both for importing and exporting vector maps between GRASS and other software, and for transferring data between machines.</p> <h2>NOTES</h2>
<p>The input is read from the file specified by the <b>input</b> option or from standard input.</p>
<p>The field separator may be a character, the word ’tab’ (or ’\t’) for tab, ’space’ (or ’ ’) for a blank, or ’comma’ (or ’,’) for a comma.</p>
<p>An attribute table is only created if it is needed, i.e. when at least one attribute column is present in the input file besides geometry columns. The attribute column will be auto-scanned for type, but may be explicitly declared along with the geometry columns using the <b>columns</b> parameter.</p>
<p>Use the <b>-z</b> flag to convert ASCII data into a 3D vector map.</p>
<p>In special cases of data import, such as the import of large LIDAR datasets (millions of data points), it may be necessary to disable topology support (vector level 1) due to memory constraints. This is done with the <b>-b</b> flag. As only very few vector modules support points data processing at vector level 1, usually topology is required (vector level 2). Therefore it is recommended that the user first try to import the data without creating a database (the <b>-t</b> flag) or within a subregion (the <b>-r</b> flag) before resorting to the disabling of topology.</p>
<p>If old version is requested, the <b>output</b> files from <i>v.out.ascii</i> is placed in the $LOCATION/$MAPSET/dig_ascii/ and $LOCATION/$MAPSET/dig_att directory.</p> <h3>Import of files without category column</h3>
<p>If the input file does not contain a category column, there is the possibility to auto-generate these IDs (categories). To automatically add an additional column named ’cat’, the <b>cat</b> parameter must be set to the virtual column number 0 (cat=0). This is the default action if the <b>cat</b> parameter is not set.</p> <h3>Importing from a spreadsheet</h3>
<p>Data may be imported from many spreadsheet programs by saving the spreadsheet as a comma separated variable (.csv) text file, and then using the <b>separator=’,’</b> or <b>separator=comma</b> option with <i>v.in.ascii</i> in <b>points</b> mode. If the input file contains any header lines, such as column headings, the <b>skip</b> parameter should be used. These skipped header lines will be written to the map’s history file for later reference (read with v.info -h). The skip option only works in <b>points</b> mode.</p>
<p>Any line starting with the hash character (’#’) will be treated as a comment and skipped completely if located in the main data file. If located in the header, as defined by the <b>skip</b> parameter, it will be treated as a header line and written to the history file.</p> <h3>Import of sexagesimal degree (degree, minutes, seconds, DMS)</h3>
<p>The import of DMS formatted degrees is supported (in this case no sign but N/S, E/W characters are used to indicate the hemispheres). While the positions are internally translated into decimal degrees during the import, the original DMS values are maintained in the attribute table. This requires both the latitude and the longitude columns to be defined as varchar(), not as numbers. A warning will be issued which can be ignored. See GRASS ASCII vector format specification for details.</p> <h3>Importing only selected columns</h3>
<p>Although <i>v.in.ascii</i> doesn’t have an option to specify which columns should be imported, you can use a shell filter to achieve the same effect, e.g.: <br/>
</p>
<pre># Print out the column number for each field, supposing the file has a header
head -1 input_file | tr ’&lt;the_field_separator_character&gt;’ ’\n’ | cat -n
# From the listing, select the columns you want and feed them to v.in.ascii
# use input=- to read from stdin
cut -d&lt;the_field_separator_character&gt; -f&lt;comma-separated_list_of_columns&gt; input_file | v.in.ascii in=- &lt;your_options&gt;
</pre> <h2>EXAMPLES</h2> <h3>Example 1a) - standard format mode</h3>
<p>Sample ASCII polygon vector map for ’standard’ format mode. The two areas will be assigned categories 20 and 21. For details on the structure of standard format data files see the second reference at the bottom of this page.</p>

<pre>echo &quot;ORGANIZATION: GRASS Development Team
DIGIT DATE:   1/9/2005
DIGIT NAME:   -
MAP NAME:     test
MAP DATE:     2005
MAP SCALE:    10000
OTHER INFO:   Test polygons
ZONE:  0
MAP THRESH:   0.500000
VERTI:
B  6
 5958812.48844435 3400828.84221011
 5958957.29887089 3400877.11235229
 5959021.65906046 3400930.7458436
 5959048.47580612 3400973.65263665
 5959069.92920264 3401032.64947709
 5958812.48844435 3400828.84221011
C  1 1
 5958952.42189184 3400918.23126419
 1 20
B  4
 5959010.9323622 3401338.36037757
 5959096.7459483 3401370.54047235
 5959091.38259917 3401450.99070932
 5959010.9323622 3401338.36037757
C  1 1
 5959063.08352122 3401386.98533277
 1 21&quot; | v.in.ascii in=- format=standard output=test_polygons
</pre> <h3>Example 1b) - standard format mode</h3>
<p>Sample ASCII 3D line vector map for ’standard’ format mode with simplified input (note the space field separator). Note the <b>-z</b> flag indicating 3D vector input, and the <b>-n</b> flag indicating no vector header should be expected from the input file. The first line in this example specifies that the line (L) has 5 vertices and 1 category. The last line specifies the layer (1) and the category value (321). <br/>
</p>
<pre>echo &quot;L 5 1
591336 4927369 1224
594317 4925341 1292
599356 4925162 1469
602396 4926653 1235
607524 4925431 1216
1 321 &quot; | v.in.ascii -zn in=- out=line3d format=standard
</pre>
<p>This can be used to create a vector line of a GPS track: the GPS points have to be stored into a file with a preceding ’L’ and the number of points (per line).</p> <h3>Example 2 - point format mode</h3>
<p>Generate a 2D points vector map ’coords.txt’ as ASCII file: <br/>
</p>
<pre>1664619|5103481
1664473|5095782
1664273|5101919
1663427|5105234
1663709|5102614
</pre>
<p>Import into GRASS: <br/>
</p>
<pre>v.in.ascii input=coords.txt output=mymap
</pre>
<p>As the <b>cat</b> option is set to 0 by default, an extra column ’cat’ containing the category numbers will be auto-generated.</p> <h3>Example 3 - point format mode</h3>
<p>Generate a 2D points vector map ’points.dat’ as ASCII file: <br/>
</p>
<pre>1|1664619|5103481|studna
2|1664473|5095782|kadibudka
3|1664273|5101919|hruska
4|1663427|5105234|mysi dira
5|1663709|5102614|mineralni pramen
</pre>
<p>Import into GRASS: <br/>
</p>
<pre>cat points.dat | v.in.ascii in=- out=mypoints x=2 y=3 cat=1 \
    columns=’cat int, x double precision, y double precision, label varchar(20)’
</pre>
<p>The module is reading from standard input, using the default ’|’ (pipe) delimiter.</p> <h3>Example 4 - point format mode - CSV table</h3>
<p>Import of a 3D points CSV table (’points3d.csv’) with attributes: <br/>
</p>
<pre>&quot;num&quot;,&quot;X&quot;,&quot;Y&quot;,&quot;Z&quot;,&quot;T&quot;
1,2487491.643,5112118.33,120.5,18.62
2,2481985.459,5109162.78,123.9,18.46
3,2478284.289,5105331.04,98.3,19.61
</pre>
<p>Import into GRASS: <br/>
</p>
<pre># import: skipping the header line, categories generated automatically,
# column names defined with type:
v.in.ascii -z in=points3d.csv out=mypoints3D separator=comma \
  columns=&quot;num integer, x double precision, y double precision, z double precision, temp double precision&quot; \
  x=2 y=3 z=4 skip=1
# verify column types
v.info -c mypoints3D
# verify table content
v.db.select mypoints3D
</pre> <h3>Example 5 - point format mode</h3>
<p>Generating a 3D points vector map from DBMS (idcol must be an integer column): <br/>
</p>
<pre>echo &quot;select east,north,elev,idcol from mytable&quot; | db.select -c | v.in.ascii in=- -z out=mymap
</pre>
<p>With <b>in=-</b>, the module is reading from standard input, using the default ’|’ (pipe) delimiter. <br/> The import works for 2D maps as well (no elev column and no ’-z’ flag).</p> <h3>Example 6 - point format mode</h3>
<p>Generate a 3D points vector map ’points3d.dat’ with attributes as ASCII file: <br/>
</p>
<pre>593493.1|4914730.2|123.1|studna|well
591950.2|4923000.5|222.3|kadibudka|outhouse
589860.5|4922000.0|232.3|hruska|pear
590400.5|4922820.8|143.2|mysi dira|mouse hole
593549.3|4925500.7|442.6|mineralni pramen|mineral spring
600375.7|4925235.6|342.2|kozi stezka|goat path
</pre>
<p>Import into GRASS: <br/>
</p>
<pre>#As the ’cat’ option is set to 0 by default, an extra column ’cat’
#containing the IDs will be auto-generated (no need to define that):
cat points3d.dat | v.in.ascii in=- -z z=3 cat=0 out=mypoints3D \
    columns=’x double precision, y double precision, z double precision, \
    label_cz varchar(20), label_en varchar(20)’
v.info -c mypoints3D
v.info mypoints3D
</pre> <h3>Example 7 - point format mode</h3>
<p>Generate points file by clicking onto the map: <br/>
</p>
<pre>#For LatLong projects:
d.where -d -l | awk ’{printf &quot;%f|%f|point\n&quot;, $1, $2}’ | v.in.ascii in=- out=points \
    columns=’x double precision, y double precision, label varchar(20)’
#For other projections:
d.where | awk ’{printf &quot;%f|%f|point\n&quot;, $1, $2}’ | v.in.ascii in=- out=points \
    columns=’x double precision, y double precision, label varchar(20)’
</pre>
<p>The ’point’ string (or some similar entry) is required to generate a database table. When simply piping the coordinates (and optionally height) without additional column(s) into <i>v.in.ascii</i>, only the vector map geometry will be generated.</p> <h3>Example 8 - point format mode</h3>
<p>Convert ground control points into vector points: <br/>
</p>
<pre>cat $MAPSET/group/$GROUP/POINTS | v.in.ascii in=- out=$GROUP_gcp separator=space skip=3 \
    col=’x double precision, y double precision, x_target double precision, \
    y_target double precision, ok int’
</pre> <h2>REFERENCES</h2>
<p>SQL command notes for creating databases, <br/> GRASS ASCII vector format specification</p> <h2>SEE ALSO</h2>
<p><i></i> <i>db.execute,</i> <i>r.in.ascii,</i> <i>r.in.poly,</i> <i>r.in.xyz,</i> <i>v.build,</i> <i>v.build.polylines,</i> <i>v.centroids,</i> <i>v.clean,</i> <i>v.db.connect,</i> <i>v.import,</i> <i>v.info,</i> <i>v.in.lines,</i> <i>v.in.mapgen,</i> <i>v.out.ascii</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Higgins, U.S.Army Construction Engineering Research Laboratory <br/> James Westervelt, U.S.Army Construction Engineering Research Laboratory <br/> Radim Blazek, ITC-Irst, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: v.in.ascii source code (history)</p>
<p>Latest change: Sunday Jul 27 05:53:30 2025 in commit: da409580ef15011f3bac379c76d41101c9e36347</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
