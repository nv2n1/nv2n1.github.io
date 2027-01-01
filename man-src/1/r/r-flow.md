---
title: "r.flow(1)"
name: "r-flow"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-flow/"
description: "r.flow – Constructs flowlines. Computes flowlines, flowpath lengths, and flowaccumulation (contributing areas) from a elevation raster map."
---

<p><i></i><b>r.flow</b> - Constructs flowlines. <br/> Computes flowlines, flowpath lengths, and flowaccumulation (contributing areas) from a elevation raster map.</p> <h2>KEYWORDS</h2>
<p>raster, hydrology</p> <h2>SYNOPSIS</h2>
<p>r.flow r.flow --help r.flow [-u3m] elevation=name [aspect=name] [barrier=name] [skip=integer] [bound=integer] [flowline=name] [flowlength=name] [flowaccumulation=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-u</b></dt> 
<dd>Compute upslope flowlines instead of default downhill flowlines</dd> 
<dt><b>-3</b></dt> 
<dd>3D lengths instead of 2D</dd> 
<dt><b>-m</b></dt> 
<dd>Use less memory, at a performance penalty</dd> 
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
<dt><b>aspect</b>=<i>name</i></dt> 
<dd>Name of input aspect raster map</dd> 
<dt><b>barrier</b>=<i>name</i></dt> 
<dd>Name of input barrier raster map</dd> 
<dt><b>skip</b>=<i>integer</i></dt> 
<dd>Number of cells between flowlines</dd> 
<dt><b>bound</b>=<i>integer</i></dt> 
<dd>Maximum number of segments per flowline</dd> 
<dt><b>flowline</b>=<i>name</i></dt> 
<dd>Name for output flow line vector map</dd> 
<dt><b>flowlength</b>=<i>name</i></dt> 
<dd>Name for output flow path length raster map</dd> 
<dt><b>flowaccumulation</b>=<i>name</i></dt> 
<dd>Name for output flow accumulation raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.flow</i> generates flowlines using a combined raster-vector approach (see Mitasova and Hofierka 1993 and Mitasova et al. 1995) from an input <b>elevation</b> raster map (integer or floating point), and optionally an input <b>aspect</b> raster map and/or an input <b>barrier</b> raster map.</p>
<p>There are three possible output raster maps which can be produced in any combination simultaneously: a vector map <b>flowline</b> of flowlines, a raster map <b>flowlength</b> of flowpath lengths, and a raster map <b>flowaccumulation</b> of flowline densities (which are equal upslope contributed areas per unit width, when multiplied by resolution).</p> <h2>NOTES</h2>
<p>Aspect used for input must follow the same rules as aspect computed in other modules (see <i>v.surf.rst</i> or <i>r.slope.aspect</i>).</p>
<p>Output <b>flowline</b> is generated downhill. The line segments of flowline vectors have endpoints on edges of a grid formed by drawing imaginary lines through the centers of the cells in the elevation map. Flowlines are generated from each cell downhill by default; they can be generated uphill using the flag <b>-u</b>. A flowline stops if its next segment would reverse the direction of flow (from up to down or vice-versa), cross a barrier, or arrive at a cell with undefined elevation or aspect. Another option, <b>skip</b>, indicates that only the flowlines from every val-th cell are to be included in <b>flowline</b>. The default <b>skip</b> is max(1, &lt;rows in elevation&gt;/50, &lt;cols in elevation&gt;/50). A high <b>skip</b> usually speeds up processing time and often improves the readability of a visualization of <b>flowline</b>.</p>
<p>Flowpath length output is given in a raster map <b>flowlength</b>. The value in each grid cell is the sum of the planar lengths of all segments of the flowline generated from that cell. If the flag <b>-3</b> is given, elevation is taken into account in calculating the length of each segment.</p>
<p>Flowline density downhill or uphill output is given in a raster map <b>flowaccumulation.</b> The value in each grid cell is the number of flowlines which pass through that grid cell, that means the number of flowlines from the entire map which have segment endpoints within that cell. With the <b>-m</b> flag less memory is used as aspect at each cell is computed on the fly. This option incurs a severe performance penalty. If this flag is given, the <b>aspect</b> input map (if any) will be ignored. The <b>barrier</b> parameter is a raster map name with non-zero values representing barriers as input.</p>
<p>For best results, use input elevation maps with high precision units (e.g., centimeters) so that flowlines do not terminate prematurely in flat areas. To prevent the creation of tiny flowline segments with imperceivable changes in elevation, an endpoint which would land very close to the center of a grid cell is quantized to the exact center of that cell. The maximum distance between the intercepts along each axis of a single diagonal segment and another segment of 1/2 degree different aspect is taken to be &quot;very close&quot; for that axis. Note that this distance (the so-called &quot;quantization error&quot;) is about 1-2% of the resolution on maps with square cells.</p>
<p>The values in length maps computed using the <b>-u</b> flag represent the distances from each cell to an upland flat or singular point. Such distances are useful in water erosion modeling for computation of the LS factor in the standard form of USLE. Uphill flowlines merge on ridge lines; by redirecting the order of the flowline points in the output vector map, dispersed waterflow can be simulated. The density map can be used for the extraction of ridge lines.</p>
<p>Computing the flowlines downhill simulates the actual flow (also known as the raindrop method). These flowlines tend to merge in valleys; they can be used for localization of areas with waterflow accumulation and for the extraction of channels. The downslope flowline density multiplied by the resolution can be used as an approximation of the upslope contributing area per unit contour width. This area is a measure of potential water flux for the steady state conditions and can be used in the modeling of water erosion for the computation of the unit stream power based LS factor or sediment transport capacity.</p>
<p><i>r.flow</i> has been designed for modeling erosion on hillslopes and has rather strict conditions for ending flowlines. It is therefore not very suitable for the extraction of stream networks or delineation of watersheds unless a DEM without pits or flat areas is available (<i>r.fill.dir</i> can be used to fill pits).</p>
<p>To label the vector flowlines automatically, the user can use <i>v.category</i> (add categories).</p> <h3>Algorithm background</h3>
<p><i>r.flow</i> uses an original vector-grid algorithm which uses an infinite number of directions between 0.0000... and 360.0000... and traces the flow as a line (vector) in the direction of gradient (rather than from cell to cell in one of the 8 directions = D-infinity algorithm). They are traced in any direction using aspect (so there is no limitation to 8 directions here). The D8 algorithm produces zig-zag lines. The value in the outlet is very similar for <i>r.flow</i> algorithm (because it is essentially the watershed area), however the spatial distribution of flow, especially on hillslopes is quite different. It is still a 1D flow routing so the dispersal flow is not accurately described, but still better than D8.</p>
<p><i>r.flow</i> uses a single flow algorithm, i.e. all flow is transported to a single cell downslope.</p> <h3>Diagnostics</h3>
<pre>Elevation raster map resolution differs from current region resolution
</pre>
<p>The resolutions of all input raster maps and the current region must match (see <i>g.region</i>). <br/>
</p>
<pre>Resolution too unbalanced
</pre>
<p>The difference in length between the two axes of a grid cell is so great that quantization error is larger than one of the dimensions. Resample the map and try again.</p> <h2>EXAMPLE</h2>
<p>In this example a flow line vector map, a flow path length raster map and a flow accumulation raster map are computed from an elevation raster map (North Carolina sample dataset): <br/>
</p>
<pre>g.region raster=elevation -p
r.flow elevation=elevation skip=3 flowline=flowline flowlength=flowlength \
       flowaccumulation=flowaccumulation
</pre>
<p>Figure: Flow lines with underlying elevation map; flow lines with underlying flow path lengths (in map units: meters); flow accumulation map (zoomed view)</p> <h2>REFERENCES</h2> <ul> <li>Mitasova, H., L. Mitas, 1993, Interpolation by regularized spline with tension : I. Theory and implementation. Mathematical Geology 25, p. 641-655. (online)</li> <li>Mitasova and Hofierka 1993 : Interpolation by Regularized Spline with Tension: II. Application to Terrain Modeling and Surface Geometry Analysis. Mathematical Geology 25(6), 657-669 (online).</li> <li>Mitasova, H., Mitas, L., Brown, W.M., Gerdes, D.P., Kosinovsky, I., Baker, T., 1995: Modeling spatially and temporally distributed phenomena: New methods and tools for GRASS GIS. International Journal of Geographical Information Systems 9(4), 433-446.</li> <li>Mitasova, H., J. Hofierka, M. Zlocha, L.R. Iverson, 1996, Modeling topographic potential for erosion and deposition using GIS. Int. Journal of Geographical Information Science, 10(5), 629-641. (reply to a comment to this paper appears in 1997 in Int. Journal of Geographical Information Science, Vol. 11, No. 6)</li> <li>Mitasova, H.(1993): Surfaces and modeling. Grassclippings (winter and spring) p.18-19.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.basins.fill,</i> <i>r.drain,</i> <i>r.fill.dir,</i> <i>r.water.outlet,</i> <i>r.watershed,</i> <i>v.category,</i> <i>v.to.rast</i> <i></i></p> <h2>AUTHORS</h2>
<p><i>Original version of program:</i> Maros Zlocha and Jaroslav Hofierka, Comenius University, Bratislava, Slovakia</p>
<p><i>The version of the program (adapted for GRASS 5.0)</i>: Joshua Caplan, Mark Ruesink, Helena Mitasova, University of Illinois at Urbana-Champaign with support from USA CERL. GMSL/University of Illinois at Urbana-Champaign</p> <h2>SOURCE CODE</h2>
<p>Available at: r.flow source code (history)</p>
<p>Latest change: Sunday Jul 27 05:53:30 2025 in commit: da409580ef15011f3bac379c76d41101c9e36347</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
