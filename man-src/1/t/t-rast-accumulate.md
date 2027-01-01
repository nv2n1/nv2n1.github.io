---
title: "t.rast.accumulate(1)"
name: "t-rast-accumulate"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-accumulate/"
description: "t.rast.accumulate – Computes cyclic accumulations of a space time raster dataset."
---

<p><i></i><b>t.rast.accumulate</b> - Computes cyclic accumulations of a space time raster dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, accumulation, raster, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.accumulate t.rast.accumulate --help t.rast.accumulate [-nr] input=name output=name [lower=name] [upper=name] start=string [stop=string] cycle=string [offset=string] [granularity=string] basename=string [suffix=name] limits=lower,upper [scale=float] [shift=float] [method=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time raster dataset</dd> 
<dt><b>lower</b>=<i>name</i></dt> 
<dd>Input space time raster dataset that defines the lower threshold, values lower than this threshold are excluded from accumulation</dd> 
<dt><b>upper</b>=<i>name</i></dt> 
<dd>Input space time raster dataset that defines the upper threshold, values higher than this threshold are excluded from accumulation</dd> 
<dt><b>start</b>=<i>string</i> <b>[required]</b></dt> 
<dd>The temporal starting point to begin the accumulation, eg ’2001-01-01’</dd> 
<dt><b>stop</b>=<i>string</i></dt> 
<dd>The temporal date to stop the accumulation, eg ’2009-01-01’</dd> 
<dt><b>cycle</b>=<i>string</i> <b>[required]</b></dt> 
<dd>The temporal cycle to restart the accumulation, eg ’12 months’</dd> 
<dt><b>offset</b>=<i>string</i></dt> 
<dd>The temporal offset to the beginning of the next cycle, eg ’6 months’</dd> 
<dt><b>granularity</b>=<i>string</i></dt> 
<dd>The granularity for accumulation ’1 day’ <br/> Default: <i>1 day</i></dd> 
<dt><b>basename</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Basename of the new generated output maps <br/> A numerical suffix separated by an underscore will be attached to create a unique identifier</dd> 
<dt><b>suffix</b>=<i>name</i></dt> 
<dd>Suffix to add at basename: set ’gran’ for granularity, ’time’ for the full time format, ’num’ for numerical suffix with a specific number of digits (default %%05) <br/> Default: <i>gran</i></dd> 
<dt><b>limits</b>=<i>lower,upper</i> <b>[required]</b></dt> 
<dd>Use these limits in case lower and/or upper input space time raster datasets are not defined or contain NULL values</dd> 
<dt><b>scale</b>=<i>float</i></dt> 
<dd>Scale factor for input space time raster dataset</dd> 
<dt><b>shift</b>=<i>float</i></dt> 
<dd>Shift factor for input space time raster dataset</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>This method will be applied to compute the accumulative values from the input maps in a single granule <br/> Growing Degree Days or Winkler indices; Mean: sum(input maps)/(number of input maps); Biologically Effective Degree Days; Huglin Heliothermal index <br/> Options: <i>mean, gdd, bedd, huglin</i> <br/> Default: <i>mean</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast.accumulate</i> is designed to perform temporal accumulations of space time raster datasets. This module expects a space time raster dataset as input that will be sampled by a given <b>granularity</b>. All maps that have the start time during the actual granule will be accumulated with the predecessor granule accumulation result using the raster module r.series.accumulate. The default granularity is 1 day, but any temporal granularity can be set.</p>
<p>The <b>start</b> time and the <b>end</b> time of the accumulation process must be set, eg. <b>start=&quot;2000-03-01&quot; end=&quot;2011-01-01&quot;</b>. In addition, a <b>cycle</b>, eg. <b>cycle=&quot;8 months&quot;</b>, can be specified, that defines after which interval of time the accumulation process restarts. The <b>offset</b> option specifies the time that should be skipped between two cycles, eg. <b>offset=&quot;4 months&quot;</b>.</p>
<p>The <b>lower</b> and <b>upper</b> <b>limits</b> of the accumulation process can be set, either by using space time raster datasets or by using fixed values for all raster cells and time steps. The raster maps that specify the lower and upper limits of the actual granule will be detected using the following temporal relations: equals, during, overlaps, overlapped and contains. First, all maps with time stamps equal to the current granule will be detected, the first lower map and the first upper map found will be used as limit definitions. If no equal maps are found, then maps with a temporal during relation are detected, then maps that temporally overlap the actual granules, until maps that have a temporal contain relation are detected. If no maps are found or lower/upper STRDS are not defined, then the <b>limits</b> option is used, eg. <b>limits=10,30</b>.</p>
<p>The <b>upper</b> <b>limit</b> is only used in the Biologically Effective Degree Days calculation.</p>
<p>The options <b>shift</b>, <b>scale</b> and <b>method</b> are passed to r.series.accumulate. Please refer to the manual page of r.series.accumulate for detailed option description.</p>
<p>The <b>output</b> is a new space time raster dataset with the provided start time, end time and granularity containing the accumulated raster maps. The <b>base</b> name of the generated maps must always be set. The <b>output</b> space time raster dataset can then be analyzed using t.rast.accdetect to detect specific accumulation patterns.</p> <h2>EXAMPLE</h2>
<p>This is an example how to accumulate the daily mean temperature of Europe from 1990 to 2000 using the growing-degree-day method to detect grass hopper reproduction cycles that are critical to agriculture. <br/>
</p>
<pre># Get the temperature data
wget http://www-pool.math.tu-berlin.de/~soeren/grass/temperature_mean_1990_2000_daily_celsius.tar.gz
# Create a temporary project directory
mkdir -p /tmp/grassdata/LL
# Start GRASS and create a new project with PERMANENT mapset
grass -c EPSG:4326 /tmp/grassdata/LL/PERMANENT
# Import the temperature data
t.rast.import input=temperature_mean_1990_2000_daily_celsius.tar.gz \
    output=temperature_mean_1990_2000_daily_celsius directory=/tmp
# We need to set the region correctly
g.region -p raster=`t.rast.list input=temperature_mean_1990_2000_daily_celsius column=name | tail -1`
# We can zoom to the raster map
g.region -p zoom=`t.rast.list input=temperature_mean_1990_2000_daily_celsius column=name | tail -1`
#############################################################################
#### ACCUMULATION USING GDD METHOD ##########################################
#############################################################################
# The computation of grashopper pest control cycles is based on:
#
#   Using Growing Degree Days For Insect Management
#   Nancy E. Adams
#   Extension Educator, Agricultural Resources
#
# available here: http://extension.unh.edu/agric/gddays/docs/growch.pdf
# Now we compute the Biologically Effective Degree Days
# from 1990 - 2000 for each year (12 month cycle) with
# a granularity of one day. Base temperature is 10°C, upper limit is 30°C.
# Hence the accumulation starts at 10°C and does not accumulate values above 30°C.
t.rast.accumulate input=&quot;temperature_mean_1990_2000_daily_celsius&quot; \
    output=&quot;temperature_mean_1990_2000_daily_celsius_accumulated_10_30&quot; \
    limits=&quot;10,30&quot; start=&quot;1990-01-01&quot; stop=&quot;2000-01-01&quot; cycle=&quot;12 months&quot; \
    basename=&quot;temp_acc_daily_10_30&quot; method=&quot;bedd&quot;
#############################################################################
#### ACCUMULATION PATTERN DETECTION #########################################
#############################################################################
# Now we detect the three grasshopper pest control cycles
# First cycle at 325°C - 427°C GDD
t.rast.accdetect input=temperature_mean_1990_2000_daily_celsius_accumulated_10_30@PERMANENT \
    occ=leafhopper_occurrence_c1_1990_2000 start=&quot;1990-01-01&quot; stop=&quot;2000-01-01&quot; \
    cycle=&quot;12 months&quot; range=325,427 basename=lh_c1 indicator=leafhopper_indicator_c1_1990_2000
# Second cycle at 685°C - 813°C GDD
t.rast.accdetect input=temperature_mean_1990_2000_daily_celsius_accumulated_10_30@PERMANENT \
    occ=leafhopper_occurrence_c2_1990_2000 start=&quot;1990-01-01&quot; stop=&quot;2000-01-01&quot; \
    cycle=&quot;12 months&quot; range=685,813 basename=lh_c2 indicator=leafhopper_indicator_c2_1990_2000
# Third cycle at 1047°C - 1179°C GDD
t.rast.accdetect input=temperature_mean_1990_2000_daily_celsius_accumulated_10_30@PERMANENT \
    occ=leafhopper_occurrence_c3_1990_2000 start=&quot;1990-01-01&quot; stop=&quot;2000-01-01&quot; \
    cycle=&quot;12 months&quot; range=1047,1179 basename=lh_c3 indicator=leafhopper_indicator_c3_1990_2000
#############################################################################
#### YEARLY SPATIAL OCCURRENCE COMPUTATION OF ALL CYCLES ####################
#############################################################################
# Extract the areas that have full cycles
t.rast.aggregate input=leafhopper_indicator_c1_1990_2000 gran=&quot;1 year&quot; \
    output=leafhopper_cycle_1_1990_2000_yearly method=maximum basename=li_c1
t.rast.mapcalc input=leafhopper_cycle_1_1990_2000_yearly basename=lh_clean_c1 \
    output=leafhopper_cycle_1_1990_2000_yearly_clean \
    expression=&quot;if(leafhopper_cycle_1_1990_2000_yearly == 3, 1, null())&quot;
t.rast.aggregate input=leafhopper_indicator_c2_1990_2000 gran=&quot;1 year&quot; \
    output=leafhopper_cycle_2_1990_2000_yearly method=maximum basename=li_c2
t.rast.mapcalc input=leafhopper_cycle_2_1990_2000_yearly basename=lh_clean_c2 \
    output=leafhopper_cycle_2_1990_2000_yearly_clean \
    expression=&quot;if(leafhopper_cycle_2_1990_2000_yearly == 3, 2, null())&quot;
t.rast.aggregate input=leafhopper_indicator_c3_1990_2000 gran=&quot;1 year&quot; \
    output=leafhopper_cycle_3_1990_2000_yearly method=maximum basename=li_c3
t.rast.mapcalc input=leafhopper_cycle_3_1990_2000_yearly basename=lh_clean_c3 \
    output=leafhopper_cycle_3_1990_2000_yearly_clean \
    expression=&quot;if(leafhopper_cycle_3_1990_2000_yearly == 3, 3, null())&quot;
t.rast.mapcalc input=leafhopper_cycle_1_1990_2000_yearly_clean,leafhopper_cycle_2_1990_2000_yearly_clean,leafhopper_cycle_3_1990_2000_yearly_clean \
    basename=lh_cleann_all_cycles \
    output=leafhopper_all_cycles_1990_2000_yearly_clean \
    expression=&quot;if(isnull(leafhopper_cycle_3_1990_2000_yearly_clean), \
      if(isnull(leafhopper_cycle_2_1990_2000_yearly_clean), \
      if(isnull(leafhopper_cycle_1_1990_2000_yearly_clean), \
      null() ,1),2),3)&quot;
cat &gt; color.table &lt;&lt; EOF
3 yellow
2 blue
1 red
EOF
t.rast.colors input=leafhopper_cycle_1_1990_2000_yearly_clean rules=color.table
t.rast.colors input=leafhopper_cycle_2_1990_2000_yearly_clean rules=color.table
t.rast.colors input=leafhopper_cycle_3_1990_2000_yearly_clean rules=color.table
t.rast.colors input=leafhopper_all_cycles_1990_2000_yearly_clean rules=color.table
#############################################################################
################ DURATION COMPUTATION #######################################
#############################################################################
# Extract the duration in days of the first cycle
t.rast.aggregate input=leafhopper_occurrence_c1_1990_2000 gran=&quot;1 year&quot; \
    output=leafhopper_min_day_c1_1990_2000 method=minimum basename=occ_min_day_c1
t.rast.aggregate input=leafhopper_occurrence_c1_1990_2000 gran=&quot;1 year&quot; \
    output=leafhopper_max_day_c1_1990_2000 method=maximum basename=occ_max_day_c1
t.rast.mapcalc input=leafhopper_min_day_c1_1990_2000,leafhopper_max_day_c1_1990_2000 \
    basename=occ_duration_c1 \
    output=leafhopper_duration_c1_1990_2000 \
    expression=&quot;leafhopper_max_day_c1_1990_2000 - leafhopper_min_day_c1_1990_2000&quot;
# Extract the duration in days of the second cycle
t.rast.aggregate input=leafhopper_occurrence_c2_1990_2000 gran=&quot;1 year&quot; \
    output=leafhopper_min_day_c2_1990_2000 method=minimum basename=occ_min_day_c2
t.rast.aggregate input=leafhopper_occurrence_c2_1990_2000 gran=&quot;1 year&quot; \
    output=leafhopper_max_day_c2_1990_2000 method=maximum basename=occ_max_day_c2
t.rast.mapcalc input=leafhopper_min_day_c2_1990_2000,leafhopper_max_day_c2_1990_2000 \
    basename=occ_duration_c2 \
    output=leafhopper_duration_c2_1990_2000 \
    expression=&quot;leafhopper_max_day_c2_1990_2000 - leafhopper_min_day_c2_1990_2000&quot;
# Extract the duration in days of the third cycle
t.rast.aggregate input=leafhopper_occurrence_c3_1990_2000 gran=&quot;1 year&quot; \
    output=leafhopper_min_day_c3_1990_2000 method=minimum basename=occ_min_day_c3
t.rast.aggregate input=leafhopper_occurrence_c3_1990_2000 gran=&quot;1 year&quot; \
    output=leafhopper_max_day_c3_1990_2000 method=maximum basename=occ_max_day_c3
t.rast.mapcalc input=leafhopper_min_day_c3_1990_2000,leafhopper_max_day_c3_1990_2000 \
    basename=occ_duration_c3 \
    output=leafhopper_duration_c3_1990_2000 \
    expression=&quot;leafhopper_max_day_c3_1990_2000 - leafhopper_min_day_c3_1990_2000&quot;
t.rast.colors input=leafhopper_duration_c1_1990_2000 color=rainbow
t.rast.colors input=leafhopper_duration_c2_1990_2000 color=rainbow
t.rast.colors input=leafhopper_duration_c3_1990_2000 color=rainbow
#############################################################################
################ MONTHLY CYCLES OCCURRENCE ##################################
#############################################################################
# Extract the monthly indicator that shows the start and end of a cycle
# First cycle
t.rast.aggregate input=leafhopper_indicator_c1_1990_2000 gran=&quot;1 month&quot; \
    output=leafhopper_indi_min_month_c1_1990_2000 method=minimum basename=occ_indi_min_month_c1
t.rast.aggregate input=leafhopper_indicator_c1_1990_2000 gran=&quot;1 month&quot; \
    output=leafhopper_indi_max_month_c1_1990_2000 method=maximum basename=occ_indi_max_month_c1
t.rast.mapcalc input=leafhopper_indi_min_month_c1_1990_2000,leafhopper_indi_max_month_c1_1990_2000 \
    basename=indicator_monthly_c1 \
    output=leafhopper_monthly_indicator_c1_1990_2000 \
    expression=&quot;if(leafhopper_indi_min_month_c1_1990_2000 == 1, 1, if(leafhopper_indi_max_month_c1_1990_2000 == 3, 3, 2))&quot;
# Second cycle
t.rast.aggregate input=leafhopper_indicator_c2_1990_2000 gran=&quot;1 month&quot; \
    output=leafhopper_indi_min_month_c2_1990_2000 method=minimum basename=occ_indi_min_month_c2
t.rast.aggregate input=leafhopper_indicator_c2_1990_2000 gran=&quot;1 month&quot; \
    output=leafhopper_indi_max_month_c2_1990_2000 method=maximum basename=occ_indi_max_month_c2
t.rast.mapcalc input=leafhopper_indi_min_month_c2_1990_2000,leafhopper_indi_max_month_c2_1990_2000 \
    basename=indicator_monthly_c2 \
    output=leafhopper_monthly_indicator_c2_1990_2000 \
    expression=&quot;if(leafhopper_indi_min_month_c2_1990_2000 == 1, 1, if(leafhopper_indi_max_month_c2_1990_2000 == 3, 3, 2))&quot;
# Third cycle
t.rast.aggregate input=leafhopper_indicator_c3_1990_2000 gran=&quot;1 month&quot; \
    output=leafhopper_indi_min_month_c3_1990_2000 method=minimum basename=occ_indi_min_month_c3
t.rast.aggregate input=leafhopper_indicator_c3_1990_2000 gran=&quot;1 month&quot; \
    output=leafhopper_indi_max_month_c3_1990_2000 method=maximum basename=occ_indi_max_month_c3
t.rast.mapcalc input=leafhopper_indi_min_month_c3_1990_2000,leafhopper_indi_max_month_c3_1990_2000 \
    basename=indicator_monthly_c3 \
    output=leafhopper_monthly_indicator_c3_1990_2000 \
    expression=&quot;if(leafhopper_indi_min_month_c3_1990_2000 == 1, 1, if(leafhopper_indi_max_month_c3_1990_2000 == 3, 3, 2))&quot;
cat &gt; color.table &lt;&lt; EOF
3 red
2 yellow
1 green
EOF
t.rast.colors input=leafhopper_monthly_indicator_c1_1990_2000 rules=color.table
t.rast.colors input=leafhopper_monthly_indicator_c2_1990_2000 rules=color.table
t.rast.colors input=leafhopper_monthly_indicator_c3_1990_2000 rules=color.table
#############################################################################
################ VISUALIZATION ##############################################
#############################################################################
# Now we use g.gui.animation to visualize the yearly occurrence, the duration and the monthly occurrence
# Yearly occurrence of all reproduction cycles
g.gui.animation strds=leafhopper_all_cycles_1990_2000_yearly_clean
# Yearly duration of reproduction cycle 1
g.gui.animation strds=leafhopper_duration_c1_1990_2000
# Yearly duration of reproduction cycle 2
g.gui.animation strds=leafhopper_duration_c2_1990_2000
# Yearly duration of reproduction cycle 3
g.gui.animation strds=leafhopper_duration_c3_1990_2000
# Monthly occurrence of reproduction cycle 1
g.gui.animation strds=leafhopper_monthly_indicator_c1_1990_2000
# Monthly occurrence of reproduction cycle 2
g.gui.animation strds=leafhopper_monthly_indicator_c2_1990_2000
# Monthly occurrence of reproduction cycle 3
g.gui.animation strds=leafhopper_monthly_indicator_c3_1990_2000
</pre> <h2>REFERENCES</h2> <dl> 
<dt>•</dt> 
<dd>Jones, G.V., Duff, A.A., Hall, A., Myers, J.W., 2010. Spatial Analysis of Climate in Winegrape Growing Regions in the Western United States. Am. J. Enol. Vitic. 61, 313-326.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i></i> <i>t.rast.accdetect,</i> <i>t.rast.aggregate,</i> <i>t.rast.mapcalc,</i> <i>t.info,</i> <i>g.region,</i> <i>r.series.accumulate</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.accumulate source code (history)</p>
<p>Latest change: Tuesday Jan 27 12:40:13 2026 in commit: 5e8b13d47dd4fc81efa5abefe90c34f7a8291fb9</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
