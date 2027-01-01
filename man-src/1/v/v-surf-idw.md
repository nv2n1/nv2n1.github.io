---
title: "v.surf.idw(1)"
name: "v-surf-idw"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-surf-idw/"
description: "v.surf.idw – Provides surface interpolation from vector point data by Inverse Distance Squared Weighting."
---

<p><i></i><b>v.surf.idw</b> - Provides surface interpolation from vector point data by Inverse Distance Squared Weighting.</p> <h2>KEYWORDS</h2>
<p>vector, surface, interpolation, IDW</p> <h2>SYNOPSIS</h2>
<p>v.surf.idw v.surf.idw --help v.surf.idw [-n] input=name [layer=string] [column=name] output=name [npoints=count] [power=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Don’t index points by raster cell <br/> Slower but uses less memory and includes points from outside region in the interpolation</dd> 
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
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>column</b>=<i>name</i></dt> 
<dd>Name of attribute column with values to interpolate <br/> If not given and input is 2D vector map then category values are used. If input is 3D vector map then z-coordinates are used.</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>npoints</b>=<i>count</i></dt> 
<dd>Number of interpolation points <br/> Default: <i>12</i></dd> 
<dt><b>power</b>=<i>float</i></dt> 
<dd>Power parameter <br/> Greater values assign greater influence to closer points <br/> Default: <i>2.0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.surf.idw</i> fills a raster matrix with interpolated values generated from a set of irregularly spaced vector data points using numerical approximation (weighted averaging) techniques. The interpolated value of a cell is determined by values of nearby data points and the distance of the cell from those input points. In comparison with other methods, numerical approximation allows representation of more complex surfaces (particularly those with anomalous features), restricts the spatial influence of any errors, and generates the interpolated surface from the data points.</p>
<p>Values to interpolate are read from <b>column</b> option. If this option is not given than the program uses <i>categories</i> as values to interpolate or <i>z-coordinates</i> if the input vector map is 3D.</p> <h2>NOTES</h2>
<p>The amount of memory used by this program is related to the number of vector points in the current region. If the vector point map is very dense (i.e., contains many data points), the program may not be able to get all the memory it needs from the system. The time required to execute is related to the resolution of the current region, after an initial delay determined by the time taken to read the input vector points map.</p>
<p>Note that vector features without category in given <b>layer</b> are <i>skipped</i>.</p>
<p>If the user has a mask set, then interpolation is only done for those cells that fall within the mask. The module has two separate modes of operation for selecting the vector points that are used in the interpolation:</p>
<dl> 
<dt>Simple, non-indexed mode (activated by <b>-n</b> flag)</dt> 
<dd>When the <b>-n</b> flag is specified, all vector points in the input vector map are searched through in order to find the <b>npoints</b> closest points to the centre of each cell in the output raster map. This mode of operation can be slow in the case of a very large number of vector points.</dd> 
<dt>Default, indexed mode</dt> 
<dd>By default (i.e. if <b>-n</b> flag is <i>not</i> specified), prior to the interpolation, input vector points are indexed according to which output raster cell they fall into. This means that only cells nearby the one being interpolated need to be searched to find the <b>npoints</b> closest input points, and the module can run many times faster on dense input maps. It should be noted that:</dd>
</dl> <ul> <li>Only vector points that lie within the current region are used in the interpolation. If there are points outside the current region, this may have an effect on the interpolated value of cells near the edges of the region, and this effect will be more pronounced the fewer points there are. If you wish to also include points outside the region in the interpolation, then either use the <b>-n</b> flag, or set the region to a larger extent (covering all input points) and use a mask to limit interpolation to a smaller area.</li> <li>If more than <b>npoints</b> points fall within a given cell then, rather than interpolating, these points are aggregated by taking the mean. This avoids the situation where some vector points can be discarded and not used in the interpolation, for very dense input maps. Again, use the <b>-n</b> flag if you wish to use only the <b>npoints</b> closest points to the cell centre under all circumstances.</li>
</ul> <p>The <b>power</b> parameter defines an exponential distance weight. Greater values assign greater influence to values closer to the point to be interpolated. The interpolation function peaks sharply over the given data points for 0 &lt; <i>p</i> &lt; 1 and more smoothly for larger values. The default value for the power parameter is 2.</p>
<p>By setting <b>npoints</b>=1, the module can be used to calculate raster Voronoi diagrams (Thiessen polygons).</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.surf.contour,</i> <i>r.surf.idw,</i> <i>r.surf.gauss,</i> <i>r.surf.fractal,</i> <i>r.surf.random,</i> <i>v.surf.rst</i> <i></i></p>
<p>Overview: Interpolation and Resampling in GRASS</p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory <br/> Improved algorithm (indexes points according to cell and ignores points outside current region) by Paul Kelly</p> <h2>SOURCE CODE</h2>
<p>Available at: v.surf.idw source code (history)</p>
<p>Latest change: Wednesday Sep 24 08:50:39 2025 in commit: 23b5a22774d82a9af1e53b0f49fb9ab265675768</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
