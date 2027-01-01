---
title: "r.in.bin(1)"
name: "r-in-bin"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-in-bin/"
description: "r.in.bin – Import a binary raster file into a GRASS raster map layer."
---

<p><i></i><b>r.in.bin</b> - Import a binary raster file into a GRASS raster map layer.</p> <h2>KEYWORDS</h2>
<p>raster, import</p> <h2>SYNOPSIS</h2>
<p>r.in.bin r.in.bin --help r.in.bin [-fdsbh] input=name output=name [title=phrase] [bytes=integer] [header=integer] [bands=integer] [order=string] [north=float] [south=float] [east=float] [west=float] [rows=integer] [cols=integer] [anull=float] [flip=string[,string,...]] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Import as floating-point data (default: integer)</dd> 
<dt><b>-d</b></dt> 
<dd>Import as double-precision floating-point data (default: integer)</dd> 
<dt><b>-s</b></dt> 
<dd>Signed data (two’s complement)</dd> 
<dt><b>-b</b></dt> 
<dd>Byte swap the data during import</dd> 
<dt><b>-h</b></dt> 
<dd>Get region info from GMT style header</dd> 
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
<dd>Name of binary raster file to be imported</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output name or prefix if several bands are imported</dd> 
<dt><b>title</b>=<i>phrase</i></dt> 
<dd>Title for resultant raster map</dd> 
<dt><b>bytes</b>=<i>integer</i></dt> 
<dd>Number of bytes per cell <br/> Options: <i>1, 2, 4, 8</i></dd> 
<dt><b>header</b>=<i>integer</i></dt> 
<dd>Header size in bytes <br/> Default: <i>0</i></dd> 
<dt><b>bands</b>=<i>integer</i></dt> 
<dd>Number of bands in input file <br/> Bands must be in band-sequential order <br/> Default: <i>1</i></dd> 
<dt><b>order</b>=<i>string</i></dt> 
<dd>Output byte order <br/> Options: <i>big, little, native, swap</i> <br/> Default: <i>native</i></dd> 
<dt><b>north</b>=<i>float</i></dt> 
<dd>Northern limit of geographic region (outer edge)</dd> 
<dt><b>south</b>=<i>float</i></dt> 
<dd>Southern limit of geographic region (outer edge)</dd> 
<dt><b>east</b>=<i>float</i></dt> 
<dd>Eastern limit of geographic region (outer edge)</dd> 
<dt><b>west</b>=<i>float</i></dt> 
<dd>Western limit of geographic region (outer edge)</dd> 
<dt><b>rows</b>=<i>integer</i></dt> 
<dd>Number of rows</dd> 
<dt><b>cols</b>=<i>integer</i></dt> 
<dd>Number of columns</dd> 
<dt><b>anull</b>=<i>float</i></dt> 
<dd>Set Value to NULL</dd> 
<dt><b>flip</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Flip input horizontal and/or vertical <br/> Options: <i>h, v</i> <br/> <b>h</b>: Flip input horizontal (East - West) <br/> <b>v</b>: Flip input vertical (North - South)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.in.bin</i> allows the user to create a (binary) GRASS raster map layer from a variety of binary raster data formats.</p>
<p>The <b> -s</b> flag is used for importing two’s-complement signed data.</p>
<p>The <b> -h</b> flag is used to read region information from a Generic Mapping Tools (GMT) type binary header. It is compatible with GMT binary grid types 1 and 2.</p>
<p>The north, south, east, and west field values are the coordinates of the edges of the geographic region. The rows and cols values describe the dimensions of the matrix of data to follow. If the input is a GMT binary array (-h flag), the six dimension fields (north, south, east, west, rows and cols) are obtained from the GMT header. If the bytes field is entered incorrectly an error will be generated suggesting a closer bytes value.</p>
<p><i>r.in.bin</i> can be used to import numerous binary arrays including: ETOPO30, ETOPO-5, ETOPO-2, Globe DEM, BIL, AVHRR and GMT binary arrays (ID 1 &amp; 2).</p> <h2>NOTES</h2>
<p>If optional parameters are not supplied, <b>r.in.bin</b> attempts to calculate them. For example if the rows and columns parameters are not entered, <b>r.in.bin</b> automatically calculates them by subtracting south from north and west from east. This will only produce correct results if the raster resolution equals 1. Also, if the north, south, east, and west parameters are not entered, <b>r.in.bin</b> assigns them from the rows and columns parameters. In the AVHRR example (see below), the raster would be assigned a north=128, south=0, east=128, west=0.</p>
<p>The geographic coordinates north, south, east, and west describe the outer edges of the geographic region. They run along the edges of the cells at the edge of the geographic region and <i>not</i> through the center of the cells at the edges.</p>
<p>Eastern limit of geographic region (in projected coordinates must be east of the west parameter value, but in geographical coordinates will wrap around the globe; user errors can be detected by comparing the <i>ewres</i> and <i>nsres</i> values of the imported map layer carefully). <br/> Western limit of geographic region (in projected coordinates must be west of the east parameter value, but in geographical coordinates will wrap around the globe; user errors can be detected by comparing the <i>ewres</i> and <i>nsres</i> values of the imported map layer carefully).</p>
<p>Notes on (non)signed data:</p>
<p>If you use the <b>-s</b> flag, the highest bit is the sign bit. If this is 1, the data is negative, and the data interval is half of the unsigned (not exactly).</p>
<p>This flag is only used if <b>bytes=</b> 1. If <b>bytes</b> is greater than 1, the flag is ignored.</p> <h2>EXAMPLES</h2> <h3>GTOPO30 DEM</h3>
<p>The following is a sample call of <i>r.in.bin</i> to import GTOPO30 DEM data:</p>

<pre>r.in.bin -sb input=E020N90.DEM output=gtopo30 bytes=2 north=90 south=40
east=60 west=20 r=6000 c=4800
</pre>
<p>(you can add &quot;anull=-9999&quot; if you want sea level to have a NULL value)</p> <h3>GMT</h3>
<p>The following is a sample call of <i>r.in.bin</i> to import a GMT type 1 (float) binary array:</p>

<pre>r.in.bin -hf input=sample.grd output=sample.grass
</pre>
<p>(-b could be used to swap bytes if required)</p> <h3>AVHRR</h3>
<p>The following is a sample call of <i>r.in.bin</i> to import an AVHRR image:</p>

<pre>r.in.bin in=p07_b6.dat out=avhrr c=128 r=128
</pre> <h3>ETOPO2</h3>
<p>The following is a sample call of <i>r.in.bin</i> to import ETOPO2 DEM data (here full data set):</p>

<pre>r.in.bin ETOPO2.dos.bin out=ETOPO2min r=5400 c=10800 n=90 s=-90 w=-180 e=180 bytes=2
r.colors ETOPO2min rules=terrain
</pre> <h3>TOPEX/SRTM30 PLUS</h3>
<p>The following is a sample call of <i>r.in.bin</i> to import SRTM30 PLUS data:</p>

<pre>r.in.bin -sb input=e020n40.Bathymetry.srtm output=e020n40_topex \
         bytes=2 north=40 south=-10 east=60 west=20 r=6000 c=4800
r.colors e020n40_topex rules=etopo2
</pre> <h3>GPCP</h3>
<p>The following is a sample call of <i>r.in.bin</i> to import GPCP 1DD v1.2 data:</p>

<pre>YEAR=&quot;2000&quot;
MONTH=&quot;01&quot;
# number of days of this month
MDAYS=`date -d&quot;${YEAR}-${MONTH}-01 + 1 month - 1 day&quot; +%d`
r.in.bin in=gpcp_1dd_v1.2_p1d.${YEAR}${MONTH} out=gpcp_${YEAR}.${MONTH}. \
         order=big bytes=4 -f header=1440 anull=-99999 \
         n=90 s=-90 w=0 e=360 rows=180 cols=360 bands=$MDAYS
</pre>
<p>The following is a sample call of <i>r.in.bin</i> to import GPCP v2.2 data:</p>

<pre>r.in.bin in=gpcp_v2.2_psg.1979 out=gpcp_1979. \
         order=big bytes=4 -f header=576 anull=-99999 \
         n=90 s=-90 w=0 e=360 rows=72 cols=144 bands=12
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.import,</i> <i>r.out.bin,</i> <i>r.in.ascii,</i> <i>r.out.ascii,</i> <i>r.in.gdal,</i> <i>r.out.gdal,</i> <i>r.in.srtm</i> <i></i></p> <h2>AUTHORS</h2>
<p>Jacques Bouchard, France (bouchard@onera.fr) <br/> Bob Covill, Canada (bcovill@tekmap.ns.ca) <br/> Markus Metz <br/> Man page: Zsolt Felker (felker@c160.pki.matav.hu)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.in.bin source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
