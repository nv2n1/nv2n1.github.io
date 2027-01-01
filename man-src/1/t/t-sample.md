---
title: "t.sample(1)"
name: "t-sample"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-sample/"
description: "t.sample – Samples the input space time dataset(s) with a sample space time dataset and print the result to stdout."
---

<p><i></i><b>t.sample</b> - Samples the input space time dataset(s) with a sample space time dataset and print the result to stdout.</p> <h2>KEYWORDS</h2>
<p>temporal, sampling, time</p> <h2>SYNOPSIS</h2>
<p>t.sample t.sample --help t.sample [-cs] inputs=name[,name,...] sample=name [intype=name] [samtype=name] [method=name[,name,...]] [separator=character] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Print the column names as first row</dd> 
<dt><b>-s</b></dt> 
<dd>Check for spatial topological overlap</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>inputs</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of the input space time datasets</dd> 
<dt><b>sample</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the sample space time dataset</dd> 
<dt><b>intype</b>=<i>name</i></dt> 
<dd>Type of the input space time dataset <br/> Options: <i>strds, stvds, str3ds</i> <br/> Default: <i>strds</i></dd> 
<dt><b>samtype</b>=<i>name</i></dt> 
<dd>Type of the sample space time dataset <br/> Options: <i>strds, stvds, str3ds</i> <br/> Default: <i>strds</i></dd> 
<dt><b>method</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>The method to be used for sampling the input dataset <br/> Options: <i>start, during, overlap, contain, equal, follows, precedes</i> <br/> Default: <i>during,overlap,contain,equal</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Do not use &quot;,&quot; as this char is reserved to list several map ids in a sample granule <br/> Field separator between output columns, default is tabular &quot; | &quot; <br/> Default: <i>pipe</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The purpose of <i>t.sample</i> is to compute and to show spatio-temporal relations between space time datasets of different type. Several input space time datasets are sampled by a <i>sample</i> space time dataset using temporal topological relations. The types of the input space time datasets and the type of the sample space time dataset can be different.</p>
<p>This module is useful to analyze temporal relationships between space time datasets using temporal topology. The flag <i>-s</i> enables a spatio-temporal topology, so that only spatio-temporal related map layers of space time datasets are considered in the analysis.</p> <h2>NOTES</h2>
<p>The temporal relation <i>start</i> means that the start time of an input map layer is temporally located in an interval of a sample map layer.</p>
<p>The textual output at the command line shows the names of the maps, start and end time as well as the <i>interval length</i> in days and the temporal <i>distance from begin</i> in days.</p>
<p>The default <i>separator</i> is the pipe symbol.</p>
<p>Temporal gaps, if present, in the input and sampling space time datasets will be used in the sampling process. Gaps have no map name, instead <i>None</i> is printed.</p> <h2>EXAMPLE</h2>
<p>In the examples below we create a space time raster dataset <i>A</i> and a space time vector dataset <i>P</i> that have different temporal layouts and number of map layers. The space time vector dataset contains a gap, that will be used in the sampling process.</p>
<p>We use <i>t.sample</i> to inspect the topological relations between the time stamped map layers in <i>A</i> and <i>P</i>.</p>

<pre># Set an appropriate region
g.region s=0 n=80 w=0 e=120 b=0 t=50 res=10 res3=10 -p3
# Generate the raster map layer
r.mapcalc expression=&quot;a1 = rand(0, 550)&quot;
r.mapcalc expression=&quot;a2 = rand(0, 450)&quot;
r.mapcalc expression=&quot;a3 = rand(0, 320)&quot;
r.mapcalc expression=&quot;a4 = rand(0, 510)&quot;
r.mapcalc expression=&quot;a5 = rand(0, 300)&quot;
r.mapcalc expression=&quot;a6 = rand(0, 650)&quot;
# Generate the vector map layer
v.random -z output=pnts1 n=20 zmin=0 zmax=100 column=height
v.random -z output=pnts2 n=20 zmin=0 zmax=100 column=height
n1=`g.tempfile pid=1 -d`
n2=`g.tempfile pid=2 -d`
cat &gt; &quot;${n1}&quot; &lt;&lt; EOF
a1
a2
a3
a4
a5
a6
EOF
cat &gt; &quot;${n2}&quot; &lt;&lt; EOF
pnts1|2001-01-01|2001-03-01
pnts2|2001-05-01|2001-07-01
EOF
# Register the maps in new space time datasets
t.create type=strds temporaltype=absolute output=A \
    title=&quot;A test with raster input files&quot; descr=&quot;A test with raster input files&quot;
t.create type=stvds temporaltype=absolute output=P \
    title=&quot;A test with vector input files&quot; descr=&quot;A test with vector input files&quot;
t.register type=raster -i input=A file=&quot;${n1}&quot; start=&quot;2001-01-01&quot; increment=&quot;1 months&quot;
# Raster map layer in A
t.rast.list A
name|mapset|start_time|end_time
a1|PERMANENT|2001-01-01 00:00:00|2001-02-01 00:00:00
a2|PERMANENT|2001-02-01 00:00:00|2001-03-01 00:00:00
a3|PERMANENT|2001-03-01 00:00:00|2001-04-01 00:00:00
a4|PERMANENT|2001-04-01 00:00:00|2001-05-01 00:00:00
a5|PERMANENT|2001-05-01 00:00:00|2001-06-01 00:00:00
a6|PERMANENT|2001-06-01 00:00:00|2001-07-01 00:00:00
t.register type=vector input=P file=&quot;${n2}&quot;
# Vector map layer in P
t.vect.list P
name|layer|mapset|start_time|end_time
pnts1|None|PERMANENT|2001-01-01 00:00:00|2001-03-01 00:00:00
pnts2|None|PERMANENT|2001-05-01 00:00:00|2001-07-01 00:00:00
# Start time of maps in A located in maps in P
t.sample method=start input=A samtype=stvds sample=P -c
P@PERMANENT|A@PERMANENT|start_time|end_time|interval_length|distance_from_begin
pnts1@PERMANENT|a1@PERMANENT,a2@PERMANENT|2001-01-01 00:00:00|2001-03-01 00:00:00|59.0|0.0
None|a3@PERMANENT,a4@PERMANENT|2001-03-01 00:00:00|2001-05-01 00:00:00|61.0|59.0
pnts2@PERMANENT|a5@PERMANENT,a6@PERMANENT|2001-05-01 00:00:00|2001-07-01 00:00:00|61.0|120.0
# P contains A
t.sample method=contain input=A samtype=stvds sample=P -c
P@PERMANENT|A@PERMANENT|start_time|end_time|interval_length|distance_from_begin
pnts1@PERMANENT|a1@PERMANENT,a2@PERMANENT|2001-01-01 00:00:00|2001-03-01 00:00:00|59.0|0.0
None|a3@PERMANENT,a4@PERMANENT|2001-03-01 00:00:00|2001-05-01 00:00:00|61.0|59.0
pnts2@PERMANENT|a5@PERMANENT,a6@PERMANENT|2001-05-01 00:00:00|2001-07-01 00:00:00|61.0|120.0
# A during P
t.sample method=during intype=stvds input=P samtype=strds sample=A -c
A@PERMANENT|P@PERMANENT|start_time|end_time|interval_length|distance_from_begin
a1@PERMANENT|pnts1@PERMANENT|2001-01-01 00:00:00|2001-02-01 00:00:00|31.0|0.0
a2@PERMANENT|pnts1@PERMANENT|2001-02-01 00:00:00|2001-03-01 00:00:00|28.0|31.0
a3@PERMANENT|None|2001-03-01 00:00:00|2001-04-01 00:00:00|31.0|59.0
a4@PERMANENT|None|2001-04-01 00:00:00|2001-05-01 00:00:00|30.0|90.0
a5@PERMANENT|pnts2@PERMANENT|2001-05-01 00:00:00|2001-06-01 00:00:00|31.0|120.0
a6@PERMANENT|pnts2@PERMANENT|2001-06-01 00:00:00|2001-07-01 00:00:00|30.0|151.0
# No Overlapping
t.sample method=overlap input=A samtype=stvds sample=P -cs
P@PERMANENT|A@PERMANENT|start_time|end_time|interval_length|distance_from_begin
pnts1@PERMANENT|None|2001-01-01 00:00:00|2001-03-01 00:00:00|59.0|0.0
None|None|2001-03-01 00:00:00|2001-05-01 00:00:00|61.0|59.0
pnts2@PERMANENT|None|2001-05-01 00:00:00|2001-07-01 00:00:00|61.0|120.0
t.sample method=precedes input=A samtype=stvds sample=P -c
P@PERMANENT|A@PERMANENT|start_time|end_time|interval_length|distance_from_begin
pnts1@PERMANENT|a3@PERMANENT|2001-01-01 00:00:00|2001-03-01 00:00:00|59.0|0.0
None|a5@PERMANENT|2001-03-01 00:00:00|2001-05-01 00:00:00|61.0|59.0
pnts2@PERMANENT|None|2001-05-01 00:00:00|2001-07-01 00:00:00|61.0|120.0
t.sample method=follows  input=A samtype=stvds sample=P -c
P@PERMANENT|A@PERMANENT|start_time|end_time|interval_length|distance_from_begin
pnts1@PERMANENT|None|2001-01-01 00:00:00|2001-03-01 00:00:00|59.0|0.0
None|a2@PERMANENT|2001-03-01 00:00:00|2001-05-01 00:00:00|61.0|59.0
pnts2@PERMANENT|a4@PERMANENT|2001-05-01 00:00:00|2001-07-01 00:00:00|61.0|120.0
t.sample method=precedes,follows input=A samtype=stvds sample=P -c
P@PERMANENT|A@PERMANENT|start_time|end_time|interval_length|distance_from_begin
pnts1@PERMANENT|a3@PERMANENT|2001-01-01 00:00:00|2001-03-01 00:00:00|59.0|0.0
None|a5@PERMANENT,a2@PERMANENT|2001-03-01 00:00:00|2001-05-01 00:00:00|61.0|59.0
pnts2@PERMANENT|a4@PERMANENT|2001-05-01 00:00:00|2001-07-01 00:00:00|61.0|120.0
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.create,</i> <i>t.info</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.sample source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
