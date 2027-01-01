---
title: "r.stream.extract(1)"
name: "r-stream-extract"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-stream-extract/"
description: "r.stream.extract – Performs stream network extraction."
---

<p><i></i><b>r.stream.extract</b> - Performs stream network extraction.</p> <h2>KEYWORDS</h2>
<p>raster, hydrology, stream network</p> <h2>SYNOPSIS</h2>
<p>r.stream.extract r.stream.extract --help r.stream.extract elevation=name [accumulation=name] [depression=name] threshold=float [d8cut=float] [mexp=float] [stream_length=integer] [memory=memory in MB] [stream_raster=name] [stream_vector=name] [direction=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>accumulation</b>=<i>name</i></dt> 
<dd>Name of input accumulation raster map <br/> Stream extraction will use provided accumulation instead of calculating it anew</dd> 
<dt><b>depression</b>=<i>name</i></dt> 
<dd>Name of input raster map with real depressions <br/> Streams will not be routed out of real depressions</dd> 
<dt><b>threshold</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Minimum flow accumulation for streams <br/> Must be &gt; 0</dd> 
<dt><b>d8cut</b>=<i>float</i></dt> 
<dd>Use SFD above this threshold <br/> If accumulation is larger than d8cut, SFD is used instead of MFD. Applies only if no accumulation map is given.</dd> 
<dt><b>mexp</b>=<i>float</i></dt> 
<dd>Montgomery exponent for slope, disabled with 0 <br/> Montgomery: accumulation is multiplied with pow(slope,mexp) and then compared with threshold <br/> Default: <i>0</i></dd> 
<dt><b>stream_length</b>=<i>integer</i></dt> 
<dd>Delete stream segments shorter than stream_length cells <br/> Applies only to first-order stream segments (springs/stream heads) <br/> Default: <i>0</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd> 
<dt><b>stream_raster</b>=<i>name</i></dt> 
<dd>Name for output raster map with unique stream ids</dd> 
<dt><b>stream_vector</b>=<i>name</i></dt> 
<dd>Name for output vector map with unique stream ids</dd> 
<dt><b>direction</b>=<i>name</i></dt> 
<dd>Name for output raster map with flow direction</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.stream.extract</i> extracts streams in both raster and vector format from a required input <b>elevation</b> map and optional input <b>accumulation</b> map.</p> <h2>NOTES</h2>
<p>NULL (nodata) cells in the input <b>elevation</b> map are ignored, zero and negative values are valid elevation data. Gaps in the elevation map that are located within the area of interest must be filled beforehand, e.g. with <i>r.fillnulls</i>, to avoid distortions.</p>
<p>All non-NULL and non-zero cells of <b>depression</b> map will be regarded as real depressions. Streams will not be routed out of depressions. If an area is marked as depression but the elevation model has no depression at this location, streams will not stop there. If a flow accumulation map and a map with real depressions are provided, the flow accumulation map must match the depression map such that flow is not distributed out of the indicated depressions. It is recommended to use internally computed flow accumulation if a depression map is provided.</p>
<p>Option <b>threshold</b> defines the minimum (optionally modified) flow accumulation value that will initiate a new stream. If Montgomery’s method for channel initiation is used, the cell value of the accumulation input map is multiplied by (tan(local slope))mexp and then compared to <b>threshold</b>. If <b>mexp</b> is given, then the method of Montgomery and Foufoula-Georgiou (1993) is used to initiate a stream with this value. The cell value of the accumulation input map is multiplied by (tan(local slope))mexp and then compared to <b>threshold</b>. If threshold is reached or exceeded, a new stream is initiated. The default value 0 disables Montgomery. Montgomery and Foufoula-Georgiou (1993) generally recommend to use 2.0 as exponent. <b>mexp</b> values closer to 0 will produce streams more similar to streams extracted with Montgomery disabled. Larger <b>mexp</b> values decrease the number of streams in flat areas and increase the number of streams in steep areas. If <b>weight</b> is given, the weight is applied first.</p>
<p>Option <b>d8cut</b> defines minimum amount of overland flow (accumulation) when SFD (D8) will be used instead of MFD (FD8) to calculate flow accumulation. Only applies if no accumulation map is provided. Setting to 0 disables MFD completely.</p>
<p>Option <b>stream_length</b> defines minimum stream length in number of cells for first-order (head/spring) stream segments. All first-order stream segments shorter than <b>stream_length</b> will be deleted.</p>
<p>Output <b>direction</b> raster map contains flow direction for all non-NULL cells in input elevation. Flow direction is of D8 type with a range of 1 to 8. Multiplying values with 45 gives degrees CCW from East. Flow direction was adjusted during thinning, taking shortcuts and skipping cells that were eliminated by the thinning procedure.</p> <h3>Stream extraction</h3>
<p>If no <b>accumulation</b> input map is provided, flow accumulation is determined with a hydrological analysis similar to <i>r.watershed</i>. The algorithm is MFD (FD8) after Holmgren 1994, as for <i>r.watershed</i>. The <b>threshold</b> option determines the number of streams and detail of stream networks. Whenever flow accumulation reaches <b>threshold</b>, a new stream is started and traced downstream to its outlet point. As for <i>r.watershed</i>, flow accumulation is calculated as the number of cells draining through a cell.</p>
<p>If <b>accumulation</b> is given, then the accumulation values of the provided <b>accumulation</b> map are used and not calculated from the input <b>elevation</b> map. In this case, the <b>elevation</b> map must be exactly the same map used to calculate <b>accumulation</b>. If <b>accumulation</b> was calculated with <i>r.terraflow</i>, the filled elevation output of <i>r.terraflow</i> must be used. Further on, the current region should be aligned to the <b>accumulation</b> map. Flow direction is first calculated from <b>elevation</b> and then adjusted to <b>accumulation</b>. It is not necessary to provide <b>accumulation</b> as the number of cells, it can also be the optionally adjusted or weighed total contributing area in square meters or any other unit. When an original flow accumulation map is adjusted or weighed, the adjustment or weighing should not convert valid accumulation values to NULL (nodata) values.</p>
<p>In case of getting the error message ERROR: Accumulation raster map is NULL but elevation map is not NULL the computational region must be carefully adjusted to exclude NULL pixels in the accumulation raster map prior to stream extraction.</p> <h3>Weighed flow accumulation</h3>
<p>Flow accumulation can be calculated first, e.g. with <i>r.watershed</i>, and then modified before using it as input for <i>r.stream.extract</i>. In its general form, a weighed accumulation map is generated by first creating a weighing map and then multiplying the accumulation map with the weighing map using <i>r.mapcalc</i>. It is highly recommended to evaluate the weighed flow accumulation map first, before using it as input for <i>r.stream.extract</i>.</p>
<p>This allows e.g. to decrease the number of streams in dry areas and increase the number of streams in wet areas by setting <b>weight</b> to smaller than 1 in dry areas and larger than 1 in wet areas.</p>
<p>Another possibility is to restrict channel initiation to valleys determined from terrain morphology. Valleys can be determined with <i>r.param.scale</i> method=crosc (cross-sectional or tangential curvature). Curvature values &lt; 0 indicate concave features, i.e. valleys. The size of the processing window determines whether narrow or broad valleys will be identified (See example below).</p> <h3>Defining a region of interest</h3>
<p>The stream extraction procedure can be restricted to a certain region of interest, e.g. a subbasin, by setting the computational region with <i>g.region</i> and/or creating a mask with <i>r.mask</i>. Such region of interest should be a complete catchment area, complete in the sense that the complete area upstream of an outlet point is included and buffered with at least one cell.</p> <h3>Stream output</h3>
<p>The output raster and vector contains stream segments with unique IDs. Note that these IDs are different from the IDs assigned by <i>r.watershed</i>. The vector output also contains points at the location of the start of a stream segment, at confluences and at stream network outlet locations.</p>
<p>Output <b>stream_raster</b> raster map stores extracted streams. Cell values encode a unique ID for each stream segment.</p>
<p>Output <b>stream_vector</b> vector map stores extracted stream segments and points. Points are written at the start location of each stream segment and at the outlet of a stream network. In layer 1, categories are unique IDs, identical to the cell value of the raster output. The attribute table for layer 1 holds information about the type of stream segment: start segment, or intermediate segment with tributaries, and about the stream network this stream or node belongs to. Columns are cat int,stream_type varchar(),type_code int,network int. The network attribute is the network ID of the stream/node. The encoding for type_code is 0 = start, 1 = intermediate. In layer 2, categories are identical to type_code in layer 1 with additional category 2 = outlet for outlet points. Points with category 1 = intermediate in layer 2 are at the location of confluences.</p> <h2>EXAMPLE</h2>
<p>This example is based on the elevation map &quot;elev_ned_30m&quot; in the North Carolina sample dataset and uses valleys determined with <i>r.param.scale</i> to weigh an accumulation map produced with <i>r.watershed</i>. <br/>
</p>
<pre># set region
g.region -p raster=elev_ned_30m@PERMANENT
# calculate flow accumulation
r.watershed ele=elev_ned_30m@PERMANENT acc=elev_ned_30m.acc
# curvature to get narrow valleys
r.param.scale input=elev_ned_30m@PERMANENT output=tangential_curv_5 size=5 method=crosc
# curvature to get a bit broader valleys
r.param.scale input=elev_ned_30m@PERMANENT output=tangential_curv_7 size=7 method=crosc
# curvature to get broad valleys
r.param.scale input=elev_ned_30m@PERMANENT output=tangential_curv_11 size=11 method=crosc
# create weight map
r.mapcalc &quot;weight = if(tangential_curv_5 &lt; 0, -100 * tangential_curv_5, \
                    if(tangential_curv_7 &lt; 0, -100 * tangential_curv_7, \
                    if(tangential_curv_11 &lt; 0, -100 * tangential_curv_11, 0.000001)))&quot;
# weigh accumulation map
r.mapcalc expr=&quot;elev_ned_30m.acc.weighed = elev_ned_30m.acc * weight&quot;
# copy color table from original accumulation map
r.colors map=elev_ned_30m.acc.weighed raster=elev_ned_30m.acc
</pre>
<p>Weight map (spatial subset with lake in the southern half)</p>
<p>Original flow accumulation map (spatial subset with lake in the southern half)</p>
<p>Weighed flow accumulation map (spatial subset with lake in the southern half)</p>
<p>Display both the original and the weighed accumulation map. Compare them and proceed if the weighed accumulation map makes sense. <br/>
</p>
<pre># extract streams using the original accumulation map
r.stream.extract elevation=elev_ned_30m@PERMANENT \
                 accumulation=elev_ned_30m.acc \
                 threshold=1000 \
                 stream_rast=elev_ned_30m.streams.noweight
# extract streams from weighed map
# note that the weighed map is a bit smaller than the original map
r.stream.extract elevation=elev_ned_30m@PERMANENT \
                 accumulation=elev_ned_30m.acc.weighed \
                 threshold=1000 \
                 stream_rast=elev_ned_30m.streams
</pre>
<p>Now display both stream maps and decide which one is more realistic.</p>
<p>Extracted streams from original flow accumulation map</p>
<p>Extracted streams from weighed flow accumulation map</p> <h2>REFERENCES</h2> <ul> <li>Ehlschlaeger, C. (1989). <i>Using the AT Search</i> <i>Algorithm to Develop Hydrologic Models from Digital Elevation</i> <i>Data</i>, <b>Proceedings of International Geographic Information Systems (IGIS)</b> <b>Symposium ’89</b>, pp 275-281 (Baltimore, MD, 18-19 March 1989). URL: https://www.researchgate.net/publication/243781937_Using_the_AT_search_algorithm_to_develop_hydrologic_models_from_digital_elevation_data</li> <li>Holmgren, P. (1994). <i>Multiple flow direction algorithms for</i> <i>runoff modelling in grid based elevation models: An empirical</i> <i>evaluation.</i> <b>Hydrological Processes</b> Vol 8(4), pp 327-334. DOI: 10.1002/hyp.3360080405</li> <li>Montgomery, D.R., Foufoula-Georgiou, E. (1993). <i>Channel network source</i> <i>representation using digital elevation models.</i> <b>Water Resources Research</b> Vol 29(12), pp 3925-3934.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.mapcalc,</i> <i>r.param.scale,</i> <i>r.stream.channel (Addon),</i> <i>r.stream.distance (Addon),</i> <i>r.stream.order (Addon),</i> <i>r.stream.segment (Addon),</i> <i>r.stream.slope (Addon),</i> <i>r.stream.snap (Addon),</i> <i>r.stream.stats (Addon),</i> <i>r.terraflow,</i> <i>r.thin,</i> <i>r.to.vect,</i> <i>r.watershed</i> <i></i></p>
<p>See also r.streams.* modules wiki page.</p> <h2>AUTHOR</h2>
<p>Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: r.stream.extract source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
