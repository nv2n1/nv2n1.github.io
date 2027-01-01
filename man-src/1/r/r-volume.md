---
title: "r.volume(1)"
name: "r-volume"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-volume/"
description: "r.volume – Calculates the volume of data \"clumps\". Optionally produces a GRASS vector points map containing the calculated centroids of these clumps."
---

<p><i></i><b>r.volume</b> - Calculates the volume of data &quot;clumps&quot;. <br/> Optionally produces a GRASS vector points map containing the calculated centroids of these clumps.</p> <h2>KEYWORDS</h2>
<p>raster, volume, clumps</p> <h2>SYNOPSIS</h2>
<p>r.volume r.volume --help r.volume [-fp] input=name [clump=name] [centroids=name] [output=name] [separator=character] format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Generate unformatted report (items separated by colon) [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=csv instead.</dd> 
<dt><b>-p</b></dt> 
<dd>Print report</dd> 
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
<dd>Name of input raster map representing data that will be summed within clumps</dd> 
<dt><b>clump</b>=<i>name</i></dt> 
<dd>Name of input clump raster map <br/> Preferably the output of r.clump. If no clump map is given, raster mask is used instead.</dd> 
<dt><b>centroids</b>=<i>name</i></dt> 
<dd>Name for output vector points map to contain clump centroids</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file to hold the report <br/> If no output file given report is printed to standard output</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, csv, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>csv</b>: CSV (Comma Separated Values) <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.volume</i> is a tool for summing cell values within clumps and calculating volumes and centroids of patches or clumps.</p>
<p><i>r.volume</i> generates a table containing the sum of all cells from a <b>input</b> raster map sorted by category on a <b>clump</b> raster map, and optionally generates a vector points map of the centroids for each clump. If a clump map is not specified, the current raster mask is used. The raster mask can be defined by <i>r.mask</i>. The sum is multiplied by the area of a cell to give the volume occupied by that cell. See below for an example of the output table.</p> <h2>NOTES</h2>
<p>If a clump map is not given and a raster mask is not set, the program exits with an error message.</p>
<p><i>r.volume</i> works in the current region and respects the current raster mask.</p> <h3>CENTROIDS</h3>
<p>The centroid coordinates are the same as those stored in the vector map (if one was requested by <b>centroids</b> parameter). They are guaranteed to fall on a cell of the appropriate category, thus they are not always the true, mathematical centroid. They will always fall at a cell center.</p>
<p>Attribute table linked to the vector map with centroids contains several columns:</p> <ul> <li>cat - category value (integer)</li> <li>volume - volume value (double precision)</li> <li>average - average value in the clump (double precision)</li> <li>sum - sum of cell values in the clump (double precision)</li> <li>count - number of cells with the category (integer)</li>
</ul> <p>Vector points can be converted directly to a raster map with each point a separate category using <i>v.to.rast</i>.</p> <h3>APPLICATIONS</h3>
<p>By preprocessing the elevation raster map with <i>r.mapcalc</i> and using suitable masking or clump maps, very interesting applications can be done with <i>r.volume</i>. Such as, calculating the volume of rock in a potential quarry; calculating cut/fill volumes for roads; finding water volumes in potential reservoirs.</p> <h2>EXAMPLE</h2> <h3>Computation of a water basin volume</h3>
<p>The example is based on the North Carolina sample dataset: <br/>
</p>
<pre># set computational region to small basin within extent of LiDAR elevation model
g.region n=220361 s=220123 w=638527 e=638894 align=elev_lid792_1m -p
# generate shared relief map for better terrain visualization
r.relief input=elev_lid792_1m output=elev_lid792_1m_shaded
d.shade shade=elev_lid792_1m_shaded color=elev_lid792_1m
# query terrain height at a position within the basin
r.what map=elev_lid792_1m coordinates=638684.0,220210.0
# 638684.0|220210.0||112.2362
# fill the basin with water, approx 1.5m above terrain
r.lake elevation=elev_lid792_1m water_level=113.7 lake=mylake coordinates=638684.0,220210.0
#  Lake depth from 0.000000 to 1.622047 (specified water level is taken as zero)
#  Lake area 764.000000 square meters
#  Lake volume 648.875328 cubic meters
# compute water volume
r.volume input=elev_lid792_1m clump=mylake
#
# Category   Average   Data   # Cells        Centroid             Total
# Number     in clump  Total  in clump   Easting     Northing     Volume
# -----------------------------------------------------------------------------
#        1    112.66     54188     481   638683.50   220210.50         54188.35
#        2    112.14      6504      58   638679.50   220215.50          6504.14
# -----------------------------------------------------------------------------
#                                                 Total Volume =       60692.49
</pre><p><i>Figure: Water filled based shown on shaded elevation map</i></p> <h3>Report of geological data</h3>
<p>The following report was generated by the command (North Carolina sample dataset): <br/>
</p>
<pre># set computational region
g.region raster=elevation -p
# compute volume
r.volume input=elevation clump=geology_30m
#
# Volume report on data from &lt;elevation&gt; using clumps on &lt;geology_30m&gt; raster map
#
# Category   Average   Data   # Cells        Centroid             Total
# Number     in clump  Total  in clump   Easting     Northing     Volume
# -----------------------------------------------------------------------------
#      217    118.93  86288828  725562   635325.00   221535.00    8628882798.63
#      262    108.97  21650560  198684   638935.00   222495.00    2165056037.02
#      270     92.23  63578874  689373   642405.00   221485.00    6357887443.53
#      405    132.96  33732662  253710   631835.00   224095.00    3373266208.59
#      583    139.35   3011288   21609   630205.00   224665.00     301128821.55
#      720    124.30    599618    4824   634075.00   227995.00      59961816.06
#      766    132.43    936791    7074   631425.00   227845.00      93679120.08
#      862    118.31   7302317   61722   630505.00   218885.00     730231746.74
#      910     94.20   4235816   44964   639215.00   216365.00     423581613.11
#      921    135.22   1693985   12528   630755.00   215445.00     169398523.05
#      945    127.24      1145       9   630015.00   215015.00        114512.03
#      946     89.91    365748    4068   639085.00   215255.00      36574833.85
#      948    129.02    112632     873   630185.00   215115.00      11263181.57
# -----------------------------------------------------------------------------
#                                                 Total Volume = 22351026655.81
</pre>
<p>The Data Total column is the sum of the elevations for each in each of the fields. The Total Volume is the sum multiplied by the east-west resolution times the north-south resolution. Note that the units on the volume may be difficult if the units of cell values on the <b>input</b> raster map and the resolution units differ.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.clump,</i> <i>r.mask,</i> <i>r.mapcalc</i> <i></i></p> <h2>AUTHORS</h2>
<p>Dr. James Hinthorne, Central Washington University GIS Laboratory, December 1988. <br/> Updated to GRASS 7 by Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: r.volume source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
