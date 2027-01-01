---
title: "r.fill.dir(1)"
name: "r-fill-dir"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-fill-dir/"
description: "r.fill.dir – Filters and generates a depressionless elevation map and a flow direction map from a given elevation raster map."
---

<p><i></i><b>r.fill.dir</b> - Filters and generates a depressionless elevation map and a flow direction map from a given elevation raster map.</p> <h2>KEYWORDS</h2>
<p>raster, hydrology, sink, fill sinks, depressions</p> <h2>SYNOPSIS</h2>
<p>r.fill.dir r.fill.dir --help r.fill.dir [-f] input=name output=name direction=name [areas=name] [format=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Find unresolved areas only</dd> 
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
<dd>Name of input elevation raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output depressionless elevation raster map</dd> 
<dt><b>direction</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output flow direction map for depressionless elevation raster map</dd> 
<dt><b>areas</b>=<i>name</i></dt> 
<dd>Name for output raster map of problem areas</dd> 
<dt><b>format</b>=<i>string</i></dt> 
<dd>Aspect direction format <br/> Options: <i>agnps, answers, grass</i> <br/> Default: <i>grass</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.fill.dir</i> filters and generates a depressionless elevation map and a flow direction map from a given raster elevation map. The method adopted to filter the elevation map and rectify it is based on the paper titled &quot;Extracting topographic structure from digital elevation model data for geographic information system analysis&quot; by S.K. Jenson and J.O. Domingue (1988).</p>
<p>The procedure takes an elevation layer as input and initially fills all the depressions with one pass across the layer. Next, the flow direction algorithm tries to find a unique direction for each cell. If the watershed program detects areas with pothholes, it delineates this area from the rest of the area and once again the depressions are filled using the neighborhood technique used by the flow direction routine. The final output will be a depressionless elevation layer and a unique flow direction layer.</p>
<p>This (D8) flow algorithm performs as follows: At each raster cell the code determines the slope to each of the 8 surrounding cells and assigns the flow direction to the highest slope out of the cell. If there is more than one equal, non-zero slope then the code picks one direction based on preferences that are hard-coded into the program. If the highest slope is flat and in more than one direction then the code first tries to select an alternative based on flow directions in the adjacent cells. <i>r.fill.dir</i> iterates that process, effectively propagating flow directions from areas where the directions are known into the area where the flow direction cannot otherwise be resolved.</p>
<p>The <b>format</b> parameter is the type of format at which the user wishes to create the flow <b>direction</b> map. The flow direction map can be encoded in GRASS aspect format, ANSWERS (Beasley et.al, 1982), or AGNPS (Young et.al, 1985) format, so that it can be readily used as input to other GRASS modules or the aforementioned hydrological models. The <i>grass</i> format gives the same category values as <i>r.slope.aspect</i> gives for aspect, i.e. angles in degrees counter-clockwise from east in 45 degree increments. The <i>agnps</i> format gives category values from 1-8, with 1 facing north and increasing values in the clockwise direction. The <i>answers</i> format gives category values from 0-360 degrees, with 0 (represented as 360) facing east and values increasing in the counter-clockwise direction at 45 degree increments. In all cases, NULL (no data) values are used for cells where direction cannot be determined.</p>
<p>In case of local problems, those unfilled areas can be stored optionally. Each unfilled area in this maps is numbered. The <b>-f</b> flag instructs the program to fill single-cell pits but otherwise to just find the undrained areas and exit. With the <b>-f</b> flag set the program writes an elevation map with just single-cell pits filled, a direction map with unresolved problems and a map of the undrained areas that were found but not filled. This option was included because filling DEMs was often not the best way to solve a drainage problem. These options let the user get a partially-fixed elevation map, identify the remaining problems and fix the problems appropriately.</p>
<p>In some cases it may be necessary to run <i>r.fill.dir</i> repeatedly (using output from one run as input to the next run) before all of problem areas are filled.</p>
<p>The resulting depressionless elevation raster map can further be processed to derive slopes and other attributes required by other hydrological models.</p>
<p>As any GRASS module, <i>r.fill.dir</i> respects the computational region settings. Thus, the module can be used to generate a flow direction map for any sub-area within the full raster map layer. Also, <i>r.fill.dir</i> will take into account an active raster mask.</p> <h2>NOTES</h2> <ul> <li>The <i>r.fill.dir</i> module can be used not only to fill depression, but also to detect water bodies or potential water bodies based on the nature of the terrain and the digital elevation model used.</li> <li>Not all depressions are errors in digital elevation models. In fact, many are wetlands and as Jenkins and McCauley (2006) note careless use of depression filling may lead to unintended consequences such as loss of wetlands.</li> <li>Although many hydrological algorithms require depression filling, advanced algorithms such as those implemented in <i>r.watershed</i> and <i>r.sim.water</i> do not require depressionless digital elevation model to work.</li> <li>The flow direction map can be visualized with <i>d.rast.arrow</i>.</li>
</ul> <h2>EXAMPLES</h2>
<p>Generic example: create a depressionless (sinkless) elevation map <i>ansi.fill.elev</i> and a flow direction map <i>ansi.asp</i> for the type &quot;grass&quot;: <br/>
</p>
<pre>r.fill.dir input=ansi.elev output=ansi.fill.elev direction=ansi.asp
</pre>
<p>North Carolina sample dataset example: The LiDAR derived 1m elevation map is sink-filled. The outcome are a depressionless elevation map, the flow direction map and an error map. <br/>
</p>
<pre># set computational region to elevation map
g.region raster=elev_lid792_1m -p
# generate depressionless DEM and related maps
r.fill.dir input=elev_lid792_1m output=elev_lid792_1m_filled \
           direction=elev_lid792_1m_dir areas=elev_lid792_1m_error
# generate elevation map of pixelwise differences to see obtained terrain alterations
r.mapcalc &quot;elev_lid792_1m_diff = elev_lid792_1m_filled - elev_lid792_1m&quot;
r.colors elev_lid792_1m_diff color=differences
# assess univariate statistics of differences
r.univar -e elev_lid792_1m_diff
# vectorize filled areas (here all fills are of positive value, see r.univar output)
r.mapcalc &quot;elev_lid792_1m_fill_area = if(elev_lid792_1m_diff &gt; 0.0, 1, null() )&quot;
r.to.vect input=elev_lid792_1m_fill_area output=elev_lid792_1m_fill_area type=area
# generate shaded terrain for better visibility of results
r.relief input=elev_lid792_1m_filled output=elev_lid792_1m_filled_shade
d.mon wx0
d.shade shade=elev_lid792_1m_filled_shade color=elev_lid792_1m_filled
d.vect elev_lid792_1m_fill_area type=boundary color=red
</pre><p><i>Figure: Sink-filled DEM (shown as shaded terrain) with areas of filling shown as vector polygons</i></p> <h2>REFERENCES</h2> <ul> <li>Beasley, D.B. and L.F. Huggins. 1982. ANSWERS (areal nonpoint source watershed environmental response simulation): User’s manual. U.S. EPA-905/9-82-001, Chicago, IL, 54 p.</li> <li>Jenkins, D. G., and McCauley, L. A. 2006. GIS, SINKS, FILL, and disappearing wetlands: unintended consequences in algorithm development and use. In Proceedings of the 2006 ACM symposium on applied computing (pp. 277-282).</li> <li>Jenson, S.K., and J.O. Domingue. 1988. Extracting topographic structure from digital elevation model data for geographic information system analysis. Photogram. Engr. and Remote Sens. 54: 1593-1600.</li> <li>Young, R.A., C.A. Onstad, D.D. Bosch and W.P. Anderson. 1985. Agricultural nonpoint surface pollution models (AGNPS) I and II model documentation. St. Paul: Minn. Pollution control Agency and Washington D.C., USDA-Agricultural Research Service.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>d.rast.arrow,</i> <i>d.shade,</i> <i>g.region,</i> <i>r.fillnulls,</i> <i>r.relief,</i> <i>r.slope.aspect</i> <i></i></p> <h2>AUTHORS</h2>
<p>Fortran version: Raghavan Srinivasan, Agricultural Engineering Department, Purdue University <br/> Rewrite to C with enhancements: Roger S. Miller</p> <h2>SOURCE CODE</h2>
<p>Available at: r.fill.dir source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
