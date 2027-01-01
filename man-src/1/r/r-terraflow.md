---
title: "r.terraflow(1)"
name: "r-terraflow"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-terraflow/"
description: "r.terraflow – Performs flow computation for massive grids."
---

<p><i></i><b>r.terraflow</b> - Performs flow computation for massive grids.</p> <h2>KEYWORDS</h2>
<p>raster, hydrology, flow, accumulation, sink</p> <h2>SYNOPSIS</h2>
<p>r.terraflow r.terraflow --help r.terraflow [-s] elevation=name [filled=name] [direction=name] [swatershed=name] [accumulation=name] [tci=name] [d8cut=float] [memory=memory in MB] [directory=string] [stats=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>SFD (D8) flow (default is MFD) <br/> SFD: single flow direction, MFD: multiple flow direction</dd> 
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
<dt><b>filled</b>=<i>name</i></dt> 
<dd>Name for output filled (flooded) elevation raster map</dd> 
<dt><b>direction</b>=<i>name</i></dt> 
<dd>Name for output flow direction raster map</dd> 
<dt><b>swatershed</b>=<i>name</i></dt> 
<dd>Name for output sink-watershed raster map</dd> 
<dt><b>accumulation</b>=<i>name</i></dt> 
<dd>Name for output flow accumulation raster map</dd> 
<dt><b>tci</b>=<i>name</i></dt> 
<dd>Name for output topographic convergence index (tci) raster map</dd> 
<dt><b>d8cut</b>=<i>float</i></dt> 
<dd>Routing using SFD (D8) direction <br/> If flow accumulation is larger than this value it is routed using SFD (D8) direction (meaningful only for MFD flow). If no answer is given it defaults to infinity.</dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd> 
<dt><b>directory</b>=<i>string</i></dt> 
<dd>Directory to hold temporary files (they can be large)</dd> 
<dt><b>stats</b>=<i>string</i></dt> 
<dd>Name for output file containing runtime statistics</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.terraflow</i> takes as input a raster digital elevation model (DEM) and computes the flow direction raster and the flow accumulation raster, as well as the flooded elevation raster, sink-watershed raster (partition into watersheds around sinks) and TCI (topographic convergence index) raster maps.</p>
<p><i>r.terraflow</i> computes these rasters using well-known approaches, with the difference that its emphasis is on the computational complexity of the algorithms, rather than on modeling realistic flow. <i>r.terraflow</i> emerged from the necessity of having scalable software able to process efficiently very large terrains. It is based on theoretically optimal algorithms developed in the framework of I/O-efficient algorithms. <i>r.terraflow</i> was designed and optimized especially for massive grids and is able to process terrains which were impractical with similar functions existing in other GIS systems.</p>
<p>Flow directions are computed using either the MFD (Multiple Flow Direction) model or the SFD (Single Flow Direction, or D8) model, illustrated below. Both methods compute downslope flow directions by inspecting the 3-by-3 window around the current cell. The SFD method assigns a unique flow direction towards the steepest downslope neighbor. The MFD method assigns multiple flow directions towards all downslope neighbors.</p>

<table> <tr> <td></td> <td> </td> <td></td> </tr> <tr> <td>Flow direction to steepest downslope neighbor (SFD).</td> <td> </td> <td>Flow direction to all downslope neighbors (MFD).</td> </tr>
</table>
<p>The SFD and the MFD method cannot compute flow directions for cells which have the same height as all their neighbors (flat areas) or cells which do not have downslope neighbors (one-cell pits).</p> <ul> <li>On plateaus (flat areas that spill out) <i>r.terraflow</i> routes flow so that globally the flow goes towards the spill cells of the plateaus.</li> <li>On sinks (flat areas that do not spill out, including one-cell pits) <i>r.terraflow</i> assigns flow by flooding the terrain until all the sinks are filled and assigning flow directions on the filled terrain.</li>
</ul> <p>In order to flood the terrain, <i>r.terraflow</i> identifies all sinks and partitions the terrain into sink-watersheds (a sink-watershed contains all the cells that flow into that sink), builds a graph representing the adjacency information of the sink-watersheds, and uses this sink-watershed graph to merge watersheds into each other along their lowest common boundary until all watersheds have a flow path outside the terrain. Flooding produces a sink-less terrain in which every cell has a downslope flow path leading outside the terrain and therefore every cell in the terrain can be assigned SFD/MFD flow directions as above. Flow directions are encoded using powers of two clockwise starting from 20 for east to 27 for north-east. <br/> Flow direction encoding clockwise starting from 20 for east to 27 for north-east; 0 for undetermined (sinks) and 1 for undefined (null cells) (source)</p>
<p>Once flow directions are computed for every cell in the terrain, <i>r.terraflow</i> computes flow accumulation by routing water using the flow directions and keeping track of how much water flows through each cell.</p>
<p>If flow accumulation of a cell is larger than the value given by the <b>d8cut</b> option, then the flow of this cell is routed to its neighbors using the SFD (D8) model. This option affects only the flow accumulation raster and is meaningful only for MFD flow (i.e. if the <b>-s</b> flag is not used); If this option is used for SFD flow it is ignored. The default value of <b>d8cut</b> is <i>infinity</i>.</p>
<p><i>r.terraflow</i> also computes the <b>tci</b> raster (topographic convergence index, defined as the logarithm of the ratio of flow accumulation and local slope).</p>
<p>For more details on the algorithms see [1,2,3] below.</p> <h2>NOTES</h2>
<p>One of the techniques used by <i>r.terraflow</i> is the space-time trade-off. In particular, in order to avoid searches, which are I/O-expensive, <i>r.terraflow</i> computes and works with an augmented elevation raster in which each cell stores relevant information about its 8 neighbors, in total up to 80B per cell. As a result <i>r.terraflow</i> works with intermediate temporary files that may be up to 80N bytes, where N is the number of cells (rows x columns) in the elevation raster (more precisely, 80K bytes, where K is the number of valid (not no-data) cells in the input elevation raster).</p>
<p>All these intermediate temporary files are stored in the path specified by the <b>directory</b> option. Note: <b>directory</b> must contain enough free disk space in order to store up to 2 x 80N bytes.</p>
<p>The <b>memory</b> option can be used to set the maximum amount of main memory (RAM) the module will use during processing. In practice its <i>value</i> should be an underestimate of the amount of available (free) main memory on the machine. <i>r.terraflow</i> will use at all times at most this much memory, and the virtual memory system (swap space) will never be used. The default value is 300 MB.</p>
<p>The <b>stats</b> option defines the name of the file that contains the statistics (stats) of the run.</p>
<p><i>r.terraflow</i> has a limit on the number of rows and columns (max 32,767 each).</p>
<p>The internal type used by <i>r.terraflow</i> to store elevations can be defined at compile-time. By default, <i>r.terraflow</i> is compiled to store elevations internally as floats. Other versions can be created by the user if needed.</p>
<p>Hints concerning compilation with storage of elevations internally as shorts: such a version uses less space (up to 60B per cell, up to 60N intermediate file) and therefore is more space and time efficient. <i>r.terraflow</i> is intended for use with floating point raster data (FCELL), and <i>r.terraflow (short)</i> with integer raster data (CELL) in which the maximum elevation does not exceed the value of a short SHRT_MAX=32767 (this is not a constraint for any terrain data of the Earth, if elevation is stored in meters). Both <i>r.terraflow</i> and <i>r.terraflow (short)</i> work with input elevation rasters which can be either integer, floating point or double (CELL, FCELL, DCELL). If the input raster contains a value that exceeds the allowed internal range (short for <i>r.terraflow (short)</i>, float for <i>r.terraflow</i>), the program exits with a warning message. Otherwise, if all values in the input elevation raster are in range, they will be converted (truncated) to the internal elevation type (short for <i>r.terraflow (short)</i>, float for <i>r.terraflow</i>). In this case precision may be lost and artificial flat areas may be created. For instance, if <i>r.terraflow (short)</i> is used with floating point raster data (FCELL or DCELL), the values of the elevation will be truncated as shorts. This may create artificial flat areas, and the output of <i>r.terraflow (short)</i> may be less realistic than those of <i>r.terraflow</i> on floating point raster data. The outputs of <i>r.terraflow (short)</i> and <i>r.terraflow</i> are identical for integer raster data (CELL maps).</p> <h2>EXAMPLES</h2>
<p>Example for small area in North Carolina sample dataset to calculate flow accumulation: <br/>
</p>
<pre>g.region raster=elev_lid792_1m
r.terraflow elevation=elev_lid792_1m accumulation=elev_lid792_1m_accumulation
</pre><p><i>Flow accumulation</i></p>
<p>Spearfish sample data set: <br/>
</p>
<pre>g.region raster=elevation.10m -p
r.terraflow elev=elevation.10m filled=elevation10m.filled \
    dir=elevation10m.mfdir swatershed=elevation10m.watershed \
    accumulation=elevation10m.accu tci=elevation10m.tci
</pre><pre>g.region raster=elevation.10m -p
r.terraflow elev=elevation.10m filled=elevation10m.filled \
    dir=elevation10m.mfdir swatershed=elevation10m.watershed \
    accumulation=elevation10m.accu tci=elevation10m.tci d8cut=500 memory=800 \
    stats=elevation10mstats.txt
</pre> <h2>REFERENCES</h2>
<dl> 
<dt><b>1</b></dt> 
<dd>The TerraFlow project at Duke University</dd> 
<dt><b>2</b></dt> 
<dd>I/O-efficient algorithms for problems on grid-based terrains. Lars Arge, Laura Toma, and Jeffrey S. Vitter. In <i>Proc. Workshop on Algorithm Engineering and Experimentation</i>, 2000. To appear in <i>Journal of Experimental Algorithms</i>.</dd> 
<dt><b>3</b></dt> 
<dd>Flow computation on massive grids. Lars Arge, Jeffrey S. Chase, Patrick N. Halpin, Laura Toma, Jeffrey S. Vitter, Dean Urban and Rajiv Wickremesinghe. In <i>Proc. ACM Symposium on Advances in Geographic Information</i> <i>Systems</i>, 2001.</dd> 
<dt><b>4</b></dt> 
<dd>Flow computation on massive grid terrains. Lars Arge, Jeffrey S. Chase, Patrick N. Halpin, Laura Toma, Jeffrey S. Vitter, Dean Urban and Rajiv Wickremesinghe. In <i>GeoInformatica, International Journal on</i> <i>Advances of Computer Science for Geographic Information</i> <i>Systems</i>, 7(4):283-313, December 2003.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i></i> <i>r.flow,</i> <i>r.basins.fill,</i> <i>r.drain,</i> <i>r.topidx,</i> <i>r.topmodel,</i> <i>r.water.outlet,</i> <i>r.watershed</i> <i></i></p> <h2>AUTHORS</h2>
<dl> 
<dt>Original version of program: The TerraFlow project, 1999, Duke University. </dt> 
<dd>Lars Arge, Jeff Chase, Pat Halpin, Laura Toma, Dean Urban, Jeff Vitter, Rajiv Wickremesinghe.</dd> 
<dt>Porting to GRASS GIS, 2002: </dt> 
<dd>Lars Arge, Helena Mitasova, Laura Toma.</dd> 
<dt>Contact: Laura Toma</dt> 

</dl> <h2>SOURCE CODE</h2>
<p>Available at: r.terraflow source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
