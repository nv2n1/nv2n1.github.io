---
title: "r.series.interp(1)"
name: "r-series-interp"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-series-interp/"
description: "r.series.interp – Interpolates raster maps located (temporal or spatial) in between input raster maps at specific sampling positions."
---

<p><i></i><b>r.series.interp</b> - Interpolates raster maps located (temporal or spatial) in between input raster maps at specific sampling positions.</p> <h2>KEYWORDS</h2>
<p>raster, series, interpolation</p> <h2>SYNOPSIS</h2>
<p>r.series.interp r.series.interp --help r.series.interp [input=name[,name,...]] [datapos=float[,float,...]] [infile=name] [output=name[,name,...]] [samplingpos=float[,float,...]] [outfile=name] [method=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>input</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of input raster map(s)</dd> 
<dt><b>datapos</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Data point position for each input map</dd> 
<dt><b>infile</b>=<i>name</i></dt> 
<dd>Input file with one input raster map name and data point position per line, field separator between name and sample point is |</dd> 
<dt><b>output</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name for output raster map</dd> 
<dt><b>samplingpos</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Sampling point position for each output map</dd> 
<dt><b>outfile</b>=<i>name</i></dt> 
<dd>Input file with one output raster map name and sample point position per line, field separator between name and sample point is |</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Interpolation method, currently only linear interpolation is supported <br/> Options: <i>linear</i> <br/> Default: <i>linear</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.series.interp</i> interpolates new raster maps located temporal or spatial in between existing raster maps. The interpolation is performed at specific sampling positions. The sampling position for each output map must be specified, as well as the data position of the input maps. The following interpolation methods are supported.</p> <dl> 
<dt>•</dt> 
<dd>linear: Linear interpolation. At least two input maps and data positions are required.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Interpolate linear three new maps at 3 sampling positions in the interval (0.0;1.0) <br/> First prepare the input maps: <br/>
</p>
<pre>g.region s=0 n=80 w=0 e=120 b=0 t=50 res=10 res3=10 -p3
r.mapcalc expr=&quot;prec_1 = 100&quot;
r.mapcalc expr=&quot;prec_5 = 500&quot;
</pre>
<p>Interpolate <br/>
</p>
<pre>r.series.interp --v input=prec_1,prec_5 datapos=0.0,1.0 \
                  output=prec_2,prec_3,prec_4 samplingpos=0.25,0.5,0.75 \
                  method=linear
</pre>
<p>Interpolate using the file option. First prepare the input file: <br/>
</p>
<pre>echo &quot;prec_2|0.25
prec_3|0.5
prec_4|0.75&quot; &gt;&gt; outfile.txt
</pre>
<p>Interpolate: <br/>
</p>
<pre>r.series.interp --v input=prec_1,prec_5 datapos=0.0,1.0 file=outfile.txt method=linear
</pre>
<p>The resulting maps will have the values 200, 300 and 400.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.series,</i> <i>r.series.accumulate</i> <i></i></p>
<p>Hints for large raster data processing</p> <h2>AUTHOR</h2>
<p>Sören Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: r.series.interp source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
