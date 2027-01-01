---
title: "v.out.ascii(1)"
name: "v-out-ascii"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-out-ascii/"
description: "v.out.ascii – Exports a vector map to a GRASS ASCII vector representation. By default only features with category are exported. To export all features use ’layer=-1’."
---

<p><i></i><b>v.out.ascii</b> - Exports a vector map to a GRASS ASCII vector representation. <br/> By default only features with category are exported. To export all features use ’layer=-1’.</p> <h2>KEYWORDS</h2>
<p>vector, export, output, ASCII</p> <h2>SYNOPSIS</h2>
<p>v.out.ascii v.out.ascii --help v.out.ascii [-ocr] input=name [layer=string] [type=string[,string,...]] [output=name] [columns=name[,name,...]] [cats=range] [where=sql_query] format=string [separator=character] [precision=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-o</b></dt> 
<dd>Create old (version 4) ASCII file</dd> 
<dt><b>-c</b></dt> 
<dd>Include column names in output (points mode)</dd> 
<dt><b>-r</b></dt> 
<dd>Only export points falling within current 3D region (points mode)</dd> 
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
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>point, line, boundary, centroid, area, face, kernel</i> <br/> Default: <i>point,line,boundary,centroid,area,face,kernel</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output ASCII file or ASCII vector name if ’-o’ is defined <br/> If not given or ’-’ then standard output</dd> 
<dt><b>columns</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of attribute column(s) to be exported (point mode) <br/> &quot;*&quot; for all columns</dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>format</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>point, standard, wkt</i> <br/> Default: <i>point</i> <br/> <b>point</b>: Simple point format (point per row) <br/> <b>standard</b>: GRASS ASCII vector format <br/> <b>wkt</b>: OGC well-known text</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Field separator (points mode) <br/> Default: <i>pipe</i></dd> 
<dt><b>precision</b>=<i>integer</i></dt> 
<dd>Number of significant digits (floating point only) <br/> Options: <i>0-32</i> <br/> Default: <i>8</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.out.ascii</i> converts a GRASS vector map in binary format to a GRASS vector map in ASCII format. Using flag <b>-o</b> <i>v.out.ascii</i> output will be in old (version 4) ASCII format.</p>
<p>If the <b>output</b> parameter is not given then the data is sent to standard output.</p> <h2>NOTES</h2>
<p>The <i>v.in.ascii</i> module performs the function of <i>v.out.ascii</i> in reverse; i.e. it converts vector maps in ASCII format to their binary format. These two companion modules are useful both for importing and exporting vector maps between GRASS and other software, and for transferring data between machines.</p>
<p>If old version is requested, the <b>output</b> files from <i>v.out.ascii</i> is placed in the $LOCATION/$MAPSET/dig_ascii/ and $LOCATION/$MAPSET/dig_att directory.</p>
<p>If <b>layer &gt; 0</b> then only features with a category number will be exported. Use <i>v.category</i> to add them if needed or define <b>layer=-1</b> to export also features without category.</p>
<p><i>v.out.ascii</i> in the old version mode (<b>-o</b>) does not copy the dig_cats file associated with the binary vector <b>input</b> map to the new <b>output</b> file name. The user must copy the dig_cats file to the new <b>output</b> name if this is desired (e.g. using the UNIX <i>cp</i> command).</p>
<p>It is possible to output the coordinates of vertices in a non-points vector feature by first converting the vector feature to a points map with <i>v.to.points</i> and then exporting with <i>v.out.ascii</i> in <b>points</b> mode.</p> <h2>EXAMPLES</h2> <h3>Standard mode</h3>
<p>See ASCII format specification.</p>

<pre>v.out.ascii input=quads format=standard
ORGANIZATION: US Army Const. Eng. Rsch. Lab
DIGIT DATE:   May 1987
DIGIT NAME:   grass
MAP NAME:     Quads
MAP DATE:     May 1987
MAP SCALE:    24000
OTHER INFO:
ZONE:         13
MAP THRESH:   18.288000
VERTI:
B  4
 599587.1820962 4914067.53414294
 589639.15126831 4913922.5687301
 589440.96838162 4927803.62500018
 599375.87959179 4927959.83330436
B  2
 599375.87959179 4927959.83330436
 599587.1820962 4914067.53414294
B  4
 599587.1820962 4914067.53414294
 609541.5508239 4914236.0597482
 609316.10665227 4928116.8490555
 599375.87959179 4927959.83330436
C  1 1
 594125.63    4921115.58
 1     1
C  1 1
 604433.84    4921087.1
 1     2
</pre> <h3>Point mode</h3>
<pre>v.out.ascii input=quads format=point
594125.63|4921115.58|1
604433.84|4921087.1|2
</pre>
<p>Print also selected attributes: <br/>
</p>
<pre>v.out.ascii input=geodetic_pts format=point where=&quot;cat &gt; 5 and cat &lt;= 8&quot; columns=GEOD_NAME
573638.06289275|271623.25042595|6|27 WC 6
574416.81289275|274116.65542595|7|27 WC 7
575301.31189275|275303.81342595|8|27 WC 8
</pre>
<p>To print all attributes type <b>columns=*</b>: <br/>
</p>
<pre>v.out.ascii input=geodetic_pts format=point where=&quot;cat &gt; 5 and cat &lt;= 8&quot; columns=*
573638.06289275|271623.25042595|6|6|0.00000000|0.00000000|6|6|27 WC 6|573638.09200000|271623.24100000|0.00|0|1.00000000|1.00000000
574416.81289275|274116.65542595|7|7|0.00000000|0.00000000|7|7|27 WC 7|574416.84100000|274116.64900000|0.00|0|1.00000000|1.00000000
575301.31189275|275303.81342595|8|8|0.00000000|0.00000000|8|8|27 WC 8|575301.30600000|275303.82600000|0.00|0|1.00000000|1.00000000
</pre> <h3>WKT mode</h3>
<p>WKT is abbreviation for Well-known text. <br/>
</p>
<pre>v.out.ascii input=quads format=wkt
POLYGON((599587.18209620 4914067.53414294, 589639.15126831 4913922.56873010,
         589440.96838162 4927803.62500018, 599375.87959179 4927959.83330436,
         599587.18209620 4914067.53414294))
POLYGON((599587.18209620 4914067.53414294, 599375.87959179 4927959.83330436,
         609316.10665227 4928116.84905550, 609541.55082390 4914236.05974820,
         599587.18209620 4914067.53414294))
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.category,</i> <i>v.in.ascii,</i> <i>v.to.points</i> <i></i></p>
<p>GRASS ASCII vector format specification <br/> GRASS SQL interface</p> <h2>AUTHORS</h2>
<p>Michael Higgins, U.S. Army Construction Engineering Research Laboratory <br/> James Westervelt, U.S. Army Construction Engineering Research Laboratory <br/> Radim Blazek, ITC-Irst, Trento, Italy <br/> Attribute selection added by Martin Landa, Czech Technical University in Prague, Czech Republic (2008/12)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.out.ascii source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
