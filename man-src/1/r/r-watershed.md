---
title: "r.watershed(1)"
name: "r-watershed"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-watershed/"
description: "r.watershed – Calculates hydrological parameters and RUSLE factors."
---

<p><i></i><b>r.watershed</b> - Calculates hydrological parameters and RUSLE factors.</p> <h2>KEYWORDS</h2>
<p>raster, hydrology, watershed, accumulation, drainage, stream network, stream power index, topographic index</p> <h2>SYNOPSIS</h2>
<p>r.watershed r.watershed --help r.watershed [-s4mab] elevation=name [depression=name] [flow=name] [disturbed_land=name] [blocking=name] [retention=name] [threshold=integer] [max_slope_length=float] [accumulation=name] [tci=name] [spi=name] [drainage=name] [basin=name] [stream=name] [half_basin=name] [length_slope=name] [slope_steepness=name] [convergence=integer] [memory=memory in MB] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>SFD (D8) flow (default is MFD) <br/> SFD: single flow direction, MFD: multiple flow direction</dd> 
<dt><b>-4</b></dt> 
<dd>Allow only horizontal and vertical flow of water</dd> 
<dt><b>-m</b></dt> 
<dd>Enable disk swap memory option: Operation is slow <br/> Only needed if memory requirements exceed available RAM; see manual on how to calculate memory requirements</dd> 
<dt><b>-a</b></dt> 
<dd>Use positive flow accumulation even for likely underestimates <br/> See manual for a detailed description of flow accumulation output</dd> 
<dt><b>-b</b></dt> 
<dd>Beautify flat areas <br/> Flow direction in flat areas is modified to look prettier</dd> 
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
<dt><b>elevation</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input elevation raster map</dd> 
<dt><b>depression</b>=<i>name</i></dt> 
<dd>Name of input depressions raster map <br/> All non-NULL and non-zero cells are considered as real depressions</dd> 
<dt><b>flow</b>=<i>name</i></dt> 
<dd>Name of input raster representing amount of overland flow per cell</dd> 
<dt><b>disturbed_land</b>=<i>name</i></dt> 
<dd>Name of input raster map percent of disturbed land <br/> For USLE</dd> 
<dt><b>blocking</b>=<i>name</i></dt> 
<dd>Name of input raster map blocking overland surface flow <br/> For USLE. All non-NULL and non-zero cells are considered as blocking terrain.</dd> 
<dt><b>retention</b>=<i>name</i></dt> 
<dd>Name of input raster map with percentages for flow accumulation.</dd> 
<dt><b>threshold</b>=<i>integer</i></dt> 
<dd>Minimum size of exterior watershed basin</dd> 
<dt><b>max_slope_length</b>=<i>float</i></dt> 
<dd>Maximum length of surface flow in map units <br/> For USLE</dd> 
<dt><b>accumulation</b>=<i>name</i></dt> 
<dd>Name for output accumulation raster map <br/> Number of cells that drain through each cell</dd> 
<dt><b>tci</b>=<i>name</i></dt> 
<dd>Name for output topographic index ln(a / tan(b)) map</dd> 
<dt><b>spi</b>=<i>name</i></dt> 
<dd>Name for output stream power index a * tan(b) <br/> Name for output raster map</dd> 
<dt><b>drainage</b>=<i>name</i></dt> 
<dd>Name for output drainage direction raster map <br/> Directions numbered from 1 to 8</dd> 
<dt><b>basin</b>=<i>name</i></dt> 
<dd>Name for output basins raster map</dd> 
<dt><b>stream</b>=<i>name</i></dt> 
<dd>Name for output stream segments raster map</dd> 
<dt><b>half_basin</b>=<i>name</i></dt> 
<dd>Name for output half basins raster map <br/> Each half-basin is given a unique value</dd> 
<dt><b>length_slope</b>=<i>name</i></dt> 
<dd>Name for output slope length raster map <br/> Slope length and steepness (LS) factor for USLE</dd> 
<dt><b>slope_steepness</b>=<i>name</i></dt> 
<dd>Name for output slope steepness raster map <br/> Slope steepness (S) factor for USLE</dd> 
<dt><b>convergence</b>=<i>integer</i></dt> 
<dd>Convergence factor for MFD (1-10) <br/> 1 = most diverging flow, 10 = most converging flow. Recommended: 5 <br/> Default: <i>5</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.watershed</i> generates a set of maps indicating: 1) flow accumulation, drainage direction, the location of streams and watershed basins, and 2) the LS and S factors of the Revised Universal Soil Loss Equation (RUSLE).</p> <h2>NOTES</h2>
<p>Without flag <b>-m</b> set, the entire analysis is run in memory maintained by the operating system. This can be limiting, but is very fast. Setting this flag causes the program to manage memory on disk which allows very large maps to be processed but is slower.</p>
<p>Flag <b>-s</b> force the module to use single flow direction (SFD, D8) instead of multiple flow direction (MFD). MFD is enabled by default.</p>
<p>By <b>-4</b> flag the user allow only horizontal and vertical flow of water. Stream and slope lengths are approximately the same as outputs from default surface flow (allows horizontal, vertical, and diagonal flow of water). This flag will also make the drainage basins look more homogeneous.</p>
<p>When <b>-a</b> flag is specified the module will use positive flow accumulation even for likely underestimates. When this flag is not set, cells with a flow accumulation value that is likely to be an underestimate are converted to the negative. See below for a detailed description of flow accumulation output.</p>
<p>Option <b>convergence</b> specifies convergence factor for MFD. Lower values result in higher divergence, flow is more widely distributed. Higher values result in higher convergence, flow is less widely distributed, becoming more similar to SFD.</p>
<p>Option <b>elevation</b> specifies the elevation data on which entire analysis is based. NULL (nodata) cells are ignored, zero and negative values are valid elevation data. Gaps in the elevation map that are located within the area of interest must be filled beforehand, e.g. with <i>r.fillnulls</i>, to avoid distortions. The elevation map need not be sink-filled because the module uses a least-cost algorithm.</p>
<p>Option <b>depression</b> specifies the optional map of actual depressions or sinkholes in the landscape that are large enough to slow and store surface runoff from a storm event. All cells that are not NULL and not zero indicate depressions. Water will flow into but not out of depressions.</p>
<p>Raster <b>flow</b> map specifies amount of overland flow per cell. This map indicates the amount of overland flow units that each cell will contribute to the watershed basin model. Overland flow units represent the amount of overland flow each cell contributes to surface flow. If omitted, a value of one (1) is assumed.</p>
<p>Raster <b>retention</b> map specifies correction factors per cell for flow distribution. This map indicates the percentage of overland flow units leaving each cell. Values should be between zero and 100. If omitted, a value of 100 is assumed.</p>
<p>Input Raster map or value containing the percent of disturbed land (i.e., croplands, and construction sites) where the raster or input value of 17 equals 17%. If no map or value is given, <i>r.watershed</i> assumes no disturbed land. This input is used for the RUSLE calculations.</p>
<p>Option <b>blocking</b> specifies terrain that will block overland surface flow. Blocking cells and streams stop the slope length for the RUSLE. All cells that are not NULL and not zero indicate blocking terrain.</p>
<p>Option <b>threshold</b> specifies the minimum size of an exterior watershed basin in cells, if no flow map is input, or overland flow units when a flow map is given. Warning: low threshold values will dramactically increase run time and generate difficult to read basin and half_basin results. This parameter also controls the level of detail in the <b>stream</b> segments map.</p>
<p>Value given by <b>max_slope_length</b> option indicates the maximum length of overland surface flow in meters. If overland flow travels greater than the maximum length, the program assumes the maximum length (it assumes that landscape characteristics not discernible in the digital elevation model exist that maximize the slope length). This input is used for the RUSLE calculations and is a sensitive parameter.</p>
<p>Output <b>accumulation</b> map contains the absolute value of the amount of overland flow that traverses each cell. This value will be the number of upland cells plus one if no overland flow map is given. If the overland flow map is given, the value will be in overland flow units. Negative numbers indicate that those cells possibly have surface runoff from outside of the current geographic region. Thus, any cells with negative values cannot have their surface runoff and sedimentation yields calculated accurately.</p>
<p>Output <b>tci</b> raster map contains topographic index TCI, computed as ln(α / tan(β)) where α is the cumulative upslope area draining through a point per unit contour length and tan(β) is the local slope angle. The TCI reflects the tendency of water to accumulate at any point in the catchment and the tendency for gravitational forces to move that water downslope (Quinn et al. 1991). This value will be negative if α / tan(β) &lt; 1.</p>
<p>Output <b>spi</b> raster map contains stream power index SPI, computed as α * tan(β) where α is the cumulative upslope area draining through a point per unit contour length and tan(β) is the local slope angle. The SPI reflects the power of water flow at any point in the catchment and the tendency for gravitational forces to move that water downslope (Moore et al. 1991). This value will be negative if α &lt; 0, i.e. for cells with possible surface runoff from outside of the current geographic region.</p>
<p>Output <b>drainage</b> raster map contains drainage direction. Provides the &quot;aspect&quot; for each cell measured CCW from East. <br/> <i>Figure: Drainage is 8 directions numbered counter-clockwise</i> <i>starting from 1 in north-east direction</i> <i>(source)</i> Multiplying positive values by 45 will give the direction in degrees that the surface runoff will travel from that cell. The value 0 (zero) indicates that the cell is a depression area (defined by the depression input map). Negative values indicate that surface runoff is leaving the boundaries of the current geographic region. The absolute value of these negative cells indicates the direction of flow. For MFD, drainage indicates the direction of maximum flow.</p>
<p>The output <b>basin</b> map contains unique label for each watershed basin. Each basin will be given a unique positive even integer. Areas along edges may not be large enough to create an exterior watershed basin. NULL values indicate that the cell is not part of a complete watershed basin in the current geographic region.</p>
<p>The output <b>stream</b> contains stream segments. Values correspond to the watershed basin values. Can be vectorized after thinning (<i>r.thin</i>) with <i>r.to.vect</i>.</p>
<p>The output <b>half_basin</b> raster map stores each half-basin is given a unique value. Watershed basins are divided into left and right sides. The right-hand side cell of the watershed basin (looking upstream) are given even values corresponding to the values in basin. The left-hand side cells of the watershed basin are given odd values which are one less than the value of the watershed basin.</p>
<p>The output <b>length_slope</b> raster map stores slope length and steepness (LS) factor for the Revised Universal Soil Loss Equation (RUSLE). Equations taken from <i>Revised Universal Soil Loss</i> <i>Equation for Western Rangelands</i> (Weltz et al. 1987). Since the LS factor is a small number (usually less than one), the GRASS output map is of type DCELL.</p>
<p>The output <b>slope_steepness</b> raster map stores slope steepness (S) factor for the Universal Soil Loss Equation (RUSLE). Equations taken from article entitled <i>Revised Slope Steepness Factor for the Universal Soil</i> <i>Loss Equation</i> (McCool et al. 1987). Since the S factor is a small number (usually less than one), the GRASS output map is of type DCELL.</p> <h3>AT least-cost search algorithm</h3>
<p><i>r.watershed</i> uses an AT least-cost search algorithm (see REFERENCES section) designed to minimize the impact of DEM data errors. Compared to <i>r.terraflow</i>, this algorithm provides more accurate results in areas of low slope as well as DEMs constructed with techniques that mistake canopy tops as the ground elevation. Kinner et al. (2005), for example, used SRTM and IFSAR DEMs to compare <i>r.watershed</i> against <i>r.terraflow</i> results in Panama. <i>r.terraflow</i> was unable to replicate stream locations in the larger valleys while <i>r.watershed</i> performed much better. Thus, if forest canopy exists in valleys, SRTM, IFSAR, and similar data products will cause major errors in <i>r.terraflow</i> stream output. Under similar conditions, <i>r.watershed</i> will generate better <b>stream</b> and <b>half_basin</b> results. If watershed divides contain flat to low slope, <i>r.watershed</i> will generate better basin results than <i>r.terraflow</i>. (<i>r.terraflow</i> uses the same type of algorithm as ESRI’s ArcGIS watershed software which fails under these conditions.) Also, if watershed divides contain forest canopy mixed with uncanopied areas using SRTM, IFSAR, and similar data products, <i>r.watershed</i> will generate better basin results than <i>r.terraflow</i>. The algorithm produces results similar to those obtained when running <i>r.cost</i> and <i>r.drain</i> on every cell on the raster map.</p> <h3>Multiple flow direction (MFD)</h3>
<p><i>r.watershed</i> offers two methods to calculate surface flow: single flow direction (SFD, D8) and multiple flow direction (MFD). With MFD, water flow is distributed to all neighbouring cells with lower elevation, using slope towards neighbouring cells as a weighing factor for proportional distribution. The AT least-cost path is always included. As a result, depressions and obstacles are traversed with a graceful flow convergence before the overflow. The convergence factor causes flow accumulation to converge more strongly with higher values. The supported range is 1 to 10, recommended is a convergence factor of 5 (Holmgren, 1994). If many small sliver basins are created with MFD, setting the convergence factor to a higher value can reduce the amount of small sliver basins.</p> <h3>In-memory mode and disk swap mode</h3>
<p>There are two versions of this program: <i>ram</i> and <i>seg</i>. <i>ram</i> is used by default, <i>seg</i> can be used by setting the <b>-m</b> flag.</p>
<p>The <i>ram</i> version requires a maximum of 31 MB of RAM for 1 million cells. Together with the amount of system memory (RAM) available, this value can be used to estimate whether the current region can be processed with the <i>ram</i> version.</p>
<p>The <i>ram</i> version uses virtual memory managed by the operating system to store all the data structures and is faster than the <i>seg</i> version; <i>seg</i> uses the GRASS segmentation library which manages data in disk files. <i>seg</i> uses only as much system memory (RAM) as specified with the <b>memory</b> option, allowing other processes to operate on the same system, even when the current geographic region is huge.</p>
<p>Due to memory requirements of both programs, it is quite easy to run out of memory when working with huge map regions. If the <i>ram</i> version runs out of memory and the resolution size of the current geographic region cannot be increased, either more memory needs to be added to the computer, or the swap space size needs to be increased. If <i>seg</i> runs out of memory, additional disk space needs to be freed up for the program to run. The <i>r.terraflow</i> module was specifically designed with huge regions in mind and may be useful here as an alternative, although disk space requirements of <i>r.terraflow</i> are several times higher than of <i>seg</i>.</p> <h3>Large regions with many cells</h3>
<p>The upper limit of the <i>ram</i> version is 2 billion (231 - 1) cells, whereas the upper limit for the <i>seg</i> version is 9 billion-billion (263 - 1 = 9.223372e+18) cells. <br/> In some situations, the region size (number of cells) may be too large for the amount of time or memory available. Running <i>r.watershed</i> may then require use of a coarser resolution. To make the results more closely resemble the finer terrain data, create a map layer containing the lowest elevation values at the coarser resolution. This is done by: 1) Setting the current geographic region equal to the elevation map layer with <i>g.region</i>, and 2) Use the <i>r.neighbors</i> or <i>r.resamp.stats</i> command to find the lowest value for an area equal in size to the desired resolution. For example, if the resolution of the elevation data is 30 meters and the resolution of the geographic region for <i>r.watershed</i> will be 90 meters: use the minimum function for a 3 by 3 neighborhood. After changing to the resolution at which <i>r.watershed</i> will be run, <i>r.watershed</i> should be run using the values from the <b>neighborhood</b> output map layer that represents the minimum elevation within the region of the coarser cell.</p> <h3>Basin threshold</h3>
<p>The minimum size of drainage basins, defined by the <b>threshold</b> parameter, is only relevant for those watersheds with a single stream having at least the <b>threshold</b> of cells flowing into it. (These watersheds are called exterior basins.) Interior drainage basins contain stream segments below multiple tributaries. Interior drainage basins can be of any size because the length of an interior stream segment is determined by the distance between the tributaries flowing into it.</p> <h3>Masking and no data</h3>
<p>The <i>r.watershed</i> program does not require the user to have the current geographic region filled with elevation values. Areas without elevation data (masked or NULL cells, i.e., no data) are ignored and treated as if they were outside the region. Masking out unimportant areas can significantly reduce processing time and memory requirements if the watersheds of interest occupy a small percentage of the overall area.</p>
<p>Gaps (NULL cells) in the elevation map that are located within the area of interest will heavily influence the analysis: water will flow into but not out of these gaps. These gaps must be filled beforehand, e.g. with <i>r.fillnulls</i>.</p>
<p>Zero (0) and negative values will be treated as elevation data (not no_data).</p> <h3>Further processing of output layers</h3>
<p>Problem areas, i.e. those parts of a basin with a likely underestimate of flow accumulation, can be easily identified with e.g. <br/>
</p>
<pre>  r.mapcalc &quot;problems = if(flow_acc &lt; 0, basin, null())&quot;
</pre>
<p>If the region of interest contains such problem areas, and this is not desired, the computational region must be expanded until the catchment area for the region of interest is completely included.</p>
<p>To isolate an individual river network using the output of this module, a number of approaches may be considered.</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Use a resample of the basins catchment raster map as a raster mask. <br/> The equivalent vector map method is similar using <i>v.select</i> or <i>v.overlay</i>.</dd> 
<dt><b>2</b></dt> 
<dd>Use the <i>r.cost</i> module with a point in the river as a starting point.</dd> 
<dt><b>3</b></dt> 
<dd>Use the <i>v.net.iso</i> module with a node in the river as a starting point.</dd>
</dl>
<p>All individual river networks in the stream segments output can be identified through their ultimate outlet points. These points are all cells in the stream segments output with negative drainage direction. These points can be used as start points for <i>r.water.outlet</i> or <i>v.net.iso</i>.</p>
<p>To create <i>river mile</i> segmentation from a vectorized streams map, try the <i>v.net.iso</i> or <i>v.lrs.segment</i> modules.</p>
<p>The stream segments output can be easily vectorized after thinning with <i>r.thin</i>. Each stream segment in the vector map will have the value of the associated basin. To isolate subbasins and streams for a larger basin, a mask for the larger basin can be created with <i>r.water.outlet</i>. The stream segments output serves as a guide where to place the outlet point used as input to <i>r.water.outlet</i>. The basin threshold must have been sufficiently small to isolate a stream network and subbasins within the larger basin.</p>
<p>Given that the <b>drainage</b> is 8 directions numbered counter-clockwise starting from 1 in north-east direction, multiplying the output by 45 (by 45. to get a double precision floating point raster map in <i>r.mapcalc</i>) gives the directions in degrees. For most applications, zeros which indicate depressions specified by <b>depression</b> and negative values which indicate runoff leaving the region should be replaced by NULL (null() in <i>r.mapcalc</i>). The following command performs these replacements: <br/>
</p>
<pre>r.mapcalc &quot;drainage_degrees = if(drainage &gt; 0, 45. * drainage, null())&quot;
</pre><p>Alternatively, the user can use the <b>-a</b> flag or later the abs() function in <i>r.mapcalc</i> if the runoff is leaving the region.</p><h2>EXAMPLES</h2>
<p>These examples use the Spearfish sample dataset.</p> <h3>Convert <i>r.watershed</i> streams map output to a vector map</h3>
<p>If you want a detailed stream network, set the threshold option small to create lots of catchment basins, as only one stream is presented per catchment. The r.to.vect -v flag preserves the catchment ID as the vector category number. <br/>
</p>
<pre>  r.watershed elev=elevation.dem stream=rwater.stream
  r.to.vect -v in=rwater.stream out=rwater_stream
</pre>
<p>Set a different color table for the accumulation map: <br/>
</p>
<pre>  MAP=rwater.accum
  r.watershed elev=elevation.dem accum=$MAP
  eval `r.univar -g &quot;$MAP&quot;`
  stddev_x_2=`echo $stddev | awk ’{print $1 * 2}’`
  stddev_div_2=`echo $stddev | awk ’{print $1 / 2}’`
  r.colors $MAP col=rules &lt;&lt; EOF
    0% red
    -$stddev_x_2 red
    -$stddev yellow
    -$stddev_div_2 cyan
    -$mean_of_abs blue
    0 white
    $mean_of_abs blue
    $stddev_div_2 cyan
    $stddev yellow
    $stddev_x_2 red
    100% red
  EOF
</pre>
<p>Create a more detailed stream map using the accumulation map and convert it to a vector output map. The accumulation cut-off, and therefore fractal dimension, is arbitrary; in this example we use the map’s mean number of upstream catchment cells (calculated in the above example by <i>r.univar</i>) as the cut-off value. This only works with SFD, not with MFD. <br/>
</p>
<pre>  r.watershed elev=elevation.dem accum=rwater.accum
  r.mask raster=elevation.dem
  r.mapcalc &quot;rwater.course = \
   if( abs(rwater.accum) &gt; $mean_of_abs, \
       abs(rwater.accum), \
       null() )&quot;
  r.colors -g rwater.course col=bcyr
  r.mask -r
  # <i>Thinning is required before converting raster lines to vector</i>
  r.thin in=rwater.course out=rwater.course.Thin
  r.colors -gn rwater.course.Thin color=grey
  r.to.vect in=rwater.course.Thin out=rwater_course type=line
  v.db.dropcolumn map=rwater_course column=label
</pre> <h3>Create watershed basins map and convert to a vector polygon map</h3>
<pre>  r.watershed elev=elevation.dem basin=rwater.basin thresh=15000
  r.to.vect -s in=rwater.basin out=rwater_basins type=area
  v.db.dropcolumn map=rwater_basins column=label
  v.db.renamecolumn map=rwater_basins column=value,catchment
</pre>
<p>Display output in a nice way <br/>
</p>
<pre>  r.relief map=elevation.dem
  d.shade shade=elevation.dem.shade color=rwater.basin bright=40
  d.vect rwater_course color=orange
</pre> <h2>REFERENCES</h2> <ul> <li>Ehlschlaeger C. (1989). <i>Using the AT Search Algorithm</i> <i>to Develop Hydrologic Models from Digital Elevation Data</i>, <b>Proceedings of International Geographic Information Systems (IGIS)</b> <b>Symposium ’89</b>, pp 275-281 (Baltimore, MD, 18-19 March 1989). <br/> URL: http://chuck.ehlschlaeger.info/older/IGIS/paper.html</li> <li>Holmgren P. (1994). <i>Multiple flow direction algorithms for runoff</i> <i>modelling in grid based elevation models: An empirical evaluation.</i> <b>Hydrological Processes</b> Vol 8(4), 327-334. <br/> DOI: 10.1002/hyp.3360080405</li> <li>Kinner D., Mitasova H., Harmon R., Toma L., Stallard R. (2005). <i>GIS-based Stream Network Analysis for The Chagres River Basin,</i> <i>Republic of Panama</i>. <b>The Rio Chagres: A Multidisciplinary Profile of</b> <b>a Tropical Watershed</b>, R. Harmon (Ed.), Springer/Kluwer, p.83-95. <br/> URL: http://fatra.cnr.ncsu.edu/~hmitaso/measwork/panama/panama.html</li> <li>McCool et al. (1987). <i>Revised Slope Steepness Factor for the Universal</i> <i>Soil Loss Equation</i>, <b>Transactions of the ASAE</b> Vol 30(5).</li> <li>Metz M., Mitasova H., Harmon R. (2011). <i>Efficient extraction of</i> <i>drainage networks from massive, radar-based elevation models with least</i> <i>cost path search</i>, <b>Hydrol. Earth Syst. Sci.</b> Vol 15, 667-678. <br/> DOI: 10.5194/hess-15-667-2011</li> <li>Moore I.D., Grayson R.B., Ladson A.R. (1991). <i>Digital terrain</i> <i>modelling: a review of hydrogical, geomorphological, and biological</i> <i>applications</i>, <b>Hydrological Processes</b>, Vol 5(1), 3-30 <br/> DOI: 10.1002/hyp.3360050103</li> <li>Quinn P., K. Beven K., Chevallier P., Planchon O. (1991). <i>The</i> <i>prediction of hillslope flow paths for distributed hydrological modelling</i> <i>using Digital Elevation Models</i>, <b>Hydrological Processes</b> Vol 5(1), p.59-79. <br/> DOI: 10.1002/hyp.3360050106</li> <li>Weltz M. A., Renard K.G., Simanton J. R. (1987). <i>Revised Universal Soil</i> <i>Loss Equation for Western Rangelands</i>, <b>U.S.A./Mexico Symposium of</b> <b>Strategies for Classification and Management of Native Vegetation for</b> <b>Food Production In Arid Zones</b> (Tucson, AZ, 12-16 Oct. 1987).</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.cost,</i> <i>r.drain,</i> <i>r.fillnulls,</i> <i>r.flow,</i> <i>r.mask,</i> <i>r.neighbors,</i> <i>r.param.scale,</i> <i>r.resamp.interp,</i> <i>r.terraflow,</i> <i>r.topidx,</i> <i>r.water.outlet,</i> <i>r.stream.extract</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original version: Charles Ehlschlaeger, U.S. Army Construction Engineering Research Laboratory <br/> Faster sorting algorithm and MFD support: Markus Metz &lt;markus.metz.giswork at gmail.com&gt; <br/> Retention for flow distribution by Andreas Gericke (IGB Berlin)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.watershed source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:54:44 2026</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
