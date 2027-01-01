---
title: "r.random.cells(1)"
name: "r-random-cells"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-random-cells/"
description: "r.random.cells – Generates random cell values with spatial dependence."
---

<p><i></i><b>r.random.cells</b> - Generates random cell values with spatial dependence.</p> <h2>KEYWORDS</h2>
<p>raster, sampling, random, autocorrelation</p> <h2>SYNOPSIS</h2>
<p>r.random.cells r.random.cells --help r.random.cells output=name distance=float [ncells=integer] [seed=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>distance</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Maximum distance of spatial correlation (value &gt;= 0.0)</dd> 
<dt><b>ncells</b>=<i>integer</i></dt> 
<dd>Maximum number of cells to be created <br/> Options: <i>1-</i></dd> 
<dt><b>seed</b>=<i>integer</i></dt> 
<dd>Seed value for the random number generator <br/> Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.random.cells</i> generates a random sets of raster cells that are at least <b>distance</b> apart. The cells are numbered from 1 to the numbers of cells generated, all other cells are NULL (no data). Random cells will not be generated in areas masked off.</p> <h3>Detailed parameter description</h3>
<dl> 
<dt><b>output</b></dt> 
<dd>Random cells. Each random cell has a unique non-zero cell value ranging from 1 to the number of cells generated. The heuristic for this algorithm is to randomly pick cells until there are no cells outside of the chosen cell’s buffer of radius <b>distance</b>.</dd> 
<dt><b>distance</b></dt> 
<dd>Determines the minimum distance the centers of the random cells will be apart.</dd> 
<dt><b>seed</b></dt> 
<dd>Specifies the random seed that <i>r.random.cells</i> will use to generate the cells. If the random seed is not given,<i> r.random.cells</i> will get a seed from the process ID number.</dd>
</dl> <h2>NOTES</h2>
<p>The original purpose for this program was to generate independent random samples of cells in a study area. The <b>distance</b> value is the amount of spatial autocorrelation for the map being studied.</p> <h2>EXAMPLES</h2> <h3>Random cells in given distances</h3>
<p>North Carolina sample dataset example: <br/>
</p>
<pre>g.region n=228500 s=215000 w=630000 e=645000 res=100 -p
r.random.cells output=random_500m distance=500
</pre> <h3>Limited number of random points</h3>
<p>Here is another example where we will create given number of vector points with the given minimal distances. Let’s star with setting the region (we use large cells here): <br/>
</p>
<pre>g.region raster=elevation
g.region rows=20 cols=20 -p
</pre>
<p>Then we generate random cells and we limit their count to 20: <br/>
</p>
<pre>r.random.cells output=random_cells distance=1500 ncells=20 seed=200
</pre>
<p>Finally, we convert the raster cells to points using <i>r.to.vect</i> module: <br/>
</p>
<pre>r.to.vect input=random_cells output=random_points type=point
</pre>
<p>An example of the result is at the Figure below on the left in comparison with the result without the cell limit on the right.</p>
<p>Additionally, we can use <i>v.perturb</i> module to add random spatial deviation to their position so that they are not perfectly aligned with the grid. We cannot perturb the points too much, otherwise we might seriously break the minimal distance we set earlier. <br/>
</p>
<pre>v.perturb input=random_points output=random_points_moved parameters=50 seed=200
</pre><p>In the above examples, we were using fixed seed. This is advantageous when we want to generate (pseudo) random data, but we want to get reproducible results at the same time.</p><p><i></i> <i>Figure: Generated cells with limited number of cells (upper left),</i> <i>derived vector points (lower left), cells without a count limit</i> <i>(upper right) and corresponding vector points (lower right)</i> <i></i></p> <h2>REFERENCES</h2>
<p>Random Field Software for GRASS by Chuck Ehlschlaeger</p>
<p>As part of my dissertation, I put together several programs that help GRASS (4.1 and beyond) develop uncertainty models of spatial data. I hope you find it useful and dependable. The following papers might clarify their use:</p> <ul> <li>Ehlschlaeger, C.R., Shortridge, A.M., Goodchild, M.F., 1997. Visualizing spatial data uncertainty using animation. Computers &amp; Geosciences 23, 387-395. doi:10.1016/S0098-3004(97)00005-8</li> <li>Modeling Uncertainty in Elevation Data for Geographical Analysis, by Charles R. Ehlschlaeger, and Ashton M. Shortridge. Proceedings of the 7th International Symposium on Spatial Data Handling, Delft, Netherlands, August 1996.</li> <li>Dealing with Uncertainty in Categorical Coverage Maps: Defining, Visualizing, and Managing Data Errors, by Charles Ehlschlaeger and Michael Goodchild. Proceedings, Workshop on Geographic Information Systems at the Conference on Information and Knowledge Management, Gaithersburg MD, 1994.</li> <li>Uncertainty in Spatial Data: Defining, Visualizing, and Managing Data Errors, by Charles Ehlschlaeger and Michael Goodchild. Proceedings, GIS/LIS’94, pp. 246-253, Phoenix AZ, 1994.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.random.surface,</i> <i>r.random,</i> <i>v.random,</i> <i>r.to.vect,</i> <i>v.perturb</i> <i></i></p> <h2>AUTHOR</h2>
<p>Charles Ehlschlaeger; National Center for Geographic Information and Analysis, University of California, Santa Barbara</p> <h2>SOURCE CODE</h2>
<p>Available at: r.random.cells source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
