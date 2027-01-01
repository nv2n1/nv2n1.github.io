---
title: "t.vect.what.strds(1)"
name: "t-vect-what-strds"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-vect-what-strds/"
description: "t.vect.what.strds – Stores raster map values at spatial and temporal positions of vector points as vector attributes."
---

<p><i></i><b>t.vect.what.strds</b> - Stores raster map values at spatial and temporal positions of vector points as vector attributes.</p> <h2>KEYWORDS</h2>
<p>temporal, sampling, vector, time</p> <h2>SYNOPSIS</h2>
<p>t.vect.what.strds t.vect.what.strds --help t.vect.what.strds input=name strds=name [column=string] method=string [where=sql_query] [t_where=sql_query] [sampling=name[,name,...]] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of the input space time vector dataset</dd> 
<dt><b>strds</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the input space time raster dataset</dd> 
<dt><b>column</b>=<i>string</i></dt> 
<dd>Name of the vector column to be created and to store sampled raster values <br/> The use of a column name forces t.vect.what.rast to sample only values from the first map found in an interval. Otherwise the raster map names are used as column names</dd> 
<dt><b>method</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Aggregate operation to be performed on the raster maps <br/> Options: <i>disabled, average, count, median, mode, minimum, min_raster, maximum, max_raster, stddev, range, sum, variance, diversity, slope, offset, detcoeff, quart1, quart3, perc90, quantile, skewness, kurtosis</i> <br/> Default: <i>disabled</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>t_where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd> 
<dt><b>sampling</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>The method to be used for sampling the input dataset <br/> Options: <i>start, during, overlap, contain, equal, follows, precedes</i> <br/> Default: <i>start</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>The module <i>t.vect.what.strds</i> samples a space time raster dataset (STRDS) at the spatio-temporal locations of a space time vector dataset (STVDS).</p> <h2>EXAMPLE</h2>
<p>The example is based on the space time vector dataset &quot;precip_stations@climate_2009_2012&quot; created in the t.vect.observe.strds example. In the example below, the module fills the new column &quot;new_temp&quot; with values extracted from the &quot;tempmean_monthly&quot; space time raster dataset: <br/>
</p>
<pre>t.vect.what.strds input=precip_stations@climate_2009_2012 \
                  strds=tempmean_monthly@climate_2009_2012 \
                  column=new_temp method=average
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.univar,</i> <i>v.univar,</i> <i>v.what.rast,</i> <i>v.what.rast3,</i> <i>v.what.strds,</i> <i>v.what.vect,</i> <i>t.create,</i> <i>t.info</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.vect.what.strds source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
