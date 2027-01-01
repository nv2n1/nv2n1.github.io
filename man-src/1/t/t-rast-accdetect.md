---
title: "t.rast.accdetect(1)"
name: "t-rast-accdetect"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-accdetect/"
description: "t.rast.accdetect – Detects accumulation patterns in temporally accumulated space time raster datasets created by t.rast.accumulate."
---

<p><i></i><b>t.rast.accdetect</b> - Detects accumulation patterns in temporally accumulated space time raster datasets created by t.rast.accumulate.</p> <h2>KEYWORDS</h2>
<p>temporal, accumulation, raster, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.accdetect t.rast.accdetect --help t.rast.accdetect [-nr] input=name [minimum=name] [maximum=name] occurrence=name [indicator=name] start=string [stop=string] cycle=string [offset=string] basename=string [suffix=name] [range=min,max] [staend=start,intermediate,end] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Register empty maps in the output space time raster dataset, otherwise they will be deleted</dd> 
<dt><b>-r</b></dt> 
<dd>Reverse time direction in cyclic accumulation</dd> 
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
<dd>Name of the input space time raster dataset</dd> 
<dt><b>minimum</b>=<i>name</i></dt> 
<dd>Input space time raster dataset that specifies the minimum values to detect the accumulation pattern</dd> 
<dt><b>maximum</b>=<i>name</i></dt> 
<dd>Input space time raster dataset that specifies the maximum values to detect the accumulation pattern</dd> 
<dt><b>occurrence</b>=<i>name</i> <b>[required]</b></dt> 
<dd>The output space time raster dataset that stores the occurrence of the accumulation pattern using the provided data range</dd> 
<dt><b>indicator</b>=<i>name</i></dt> 
<dd>The output space time raster dataset that stores the indication of the start, intermediate and end of the specified data range</dd> 
<dt><b>start</b>=<i>string</i> <b>[required]</b></dt> 
<dd>The temporal starting point to begin the accumulation, eg ’2001-01-01’</dd> 
<dt><b>stop</b>=<i>string</i></dt> 
<dd>The temporal date to stop the accumulation, eg ’2009-01-01’</dd> 
<dt><b>cycle</b>=<i>string</i> <b>[required]</b></dt> 
<dd>The temporal cycle to restart the accumulation, eg ’12 months’</dd> 
<dt><b>offset</b>=<i>string</i></dt> 
<dd>The temporal offset to the begin of the next cycle, eg ’6 months’</dd> 
<dt><b>basename</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Basename of the new generated output maps <br/> A numerical suffix separated by an underscore will be attached to create a unique identifier</dd> 
<dt><b>suffix</b>=<i>name</i></dt> 
<dd>Suffix to add at basename: set ’gran’ for granularity, ’time’ for the full time format, ’num’ for numerical suffix with a specific number of digits (default %%05) <br/> Default: <i>gran</i></dd> 
<dt><b>range</b>=<i>min,max</i></dt> 
<dd>The minimum and maximum value of the occurrence of accumulated values, these values will be used if the min/max space time raster datasets are not specified</dd> 
<dt><b>staend</b>=<i>start,intermediate,end</i></dt> 
<dd>The user defined values that indicate start, intermediate and end status in the indicator output space time raster dataset <br/> Default: <i>1,2,3</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><b>t.rast.accdetect</b> is designed to detect accumulation pattern in temporally accumulated space time raster datasets created by t.rast.accumulate. This module’s input is a space time raster dataset resulting from a t.rast.accumulate run.</p>
<p>The <b>start</b> time and the <b>end</b> time of the pattern detection process must be set, eg. <b>start=&quot;2000-03-01&quot; end=&quot;2011-01-01&quot;</b>. The <b>start</b> and <b>end</b> time do not need to be the same as for the accumulation run that produced the input space time raster dataset. In addition a <b>cycle</b>, eg. &quot;8 months&quot;, can be specified, that defines after which time interval the accumulation pattern detection process restarts. The <b>offset</b> option specifies the time that should be skipped between two cycles, eg. &quot;4 months&quot;. The <b>cycle</b> and <b>offset</b> options must be exactly the same that were used in the accumulation process that generated the input space time raster dataset, otherwise the accumulation pattern detection will produce wrong results.</p>
<p>The <b>minimum</b> and <b>maximum</b> values for the pattern detection process can be set either by using space time raster datasets or by using fixed values for all raster cells and time steps.</p>
<p>Using space time raster datasets allows specifying minimum and maximum values for each raster cell and each time step. For example, we want to detect the germination (minimum value) and harvesting (maximum value) dates for different crops in Germany using the growing-degree-day (GDD) method for several years. Different crops may grow in different raster cells and change with time because of crop rotation. Hence we need to specify different GDD germination/harvesting (minimum/maximum) values for different raster cells and different years.</p>
<p>The raster maps that specify the minimum and maximum values of the actual granule will be detected using the following temporal relations: equals, during, overlaps, overlapped and contains. First, all maps with time stamps <i>equal</i> to the current granule of the input STRDS will be detected, the first minimum map and the first maximum map that are found will be used as range definitions. If no equal maps are found, then maps with a temporal <i>during</i> relation will be detected, then maps that temporally <i>overlap</i> the actual granules and finally, maps that have a temporal <i>contain</i> relation will be detected. If no maps are found or minimum/maximum STRDS are not set, then the <b>range</b> option is used, eg. <b>range=480,730</b>.</p>
<p>The <b>base</b> name of of the generated maps must always be set.</p>
<p>This module produces two output space time raster datasets: occurrence and indicator. The <b>occurrence</b> output STRDS stores the time in days from the beginning of a given cycle for each raster cell and time step that has a value within the minimum and maximum definition. These values can be used to compute the duration of the recognized accumulation pattern. The <b>indicator</b> output STRDS uses three integer values to mark raster cells as beginning, intermediate state or end of an accumulation pattern. By default, the module uses 1 to indicate the start, 2 for the intermediate state and 3 to mark the end of the accumulation pattern in a cycle. These default values can be changed using the <b>staend</b> option.</p> <h2>EXAMPLE</h2>
<p>Please have a look at the t.rast.accumulate example.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>t.rast.accumulate,</i> <i>t.rast.aggregate,</i> <i>t.rast.mapcalc,</i> <i>t.info,</i> <i>r.series.accumulate,</i> <i>g.region</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.accdetect source code (history)</p>
<p>Latest change: Tuesday Jan 27 12:40:13 2026 in commit: 5e8b13d47dd4fc81efa5abefe90c34f7a8291fb9</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
