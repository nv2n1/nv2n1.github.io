---
title: "r.walk(1)"
name: "r-walk"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-walk/"
description: "r.walk – Creates a raster map showing the anisotropic cumulative cost of moving between different geographic locations on an input raster map whose cell category values represent cost."
---

<p><i></i><b>r.walk</b> - Creates a raster map showing the anisotropic cumulative cost of moving between different geographic locations on an input raster map whose cell category values represent cost.</p> <h2>KEYWORDS</h2>
<p>raster, cost surface, cumulative costs, cost allocation</p> <h2>SYNOPSIS</h2>
<p>r.walk r.walk --help r.walk [-knrib] elevation=name friction=name output=name [solver=name] [nearest=name] [outdir=name] [start_points=name] [stop_points=name] [start_raster=name] [start_coordinates=east,north[,east,north,...]] [stop_coordinates=east,north[,east,north,...]] [max_cost=value] [null_cost=value] [memory=memory in MB] [walk_coeff=a,b,c,d] [lambda=float] [slope_factor=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-k</b></dt> 
<dd>Use the ’Knight’s move’; slower, but more accurate</dd> 
<dt><b>-n</b></dt> 
<dd>Keep null values in output raster map</dd> 
<dt><b>-r</b></dt> 
<dd>Start with values in raster map</dd> 
<dt><b>-i</b></dt> 
<dd>Print info about disk space and memory requirements and exit</dd> 
<dt><b>-b</b></dt> 
<dd>Create bitmask encoded directions</dd> 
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
<dt><b>friction</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map containing friction costs</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map to contain walking costs</dd> 
<dt><b>solver</b>=<i>name</i></dt> 
<dd>Name of input raster map solving equal costs <br/> Helper variable to pick a direction if two directions have equal cumulative costs (smaller is better)</dd> 
<dt><b>nearest</b>=<i>name</i></dt> 
<dd>Name for output raster map with nearest start point</dd> 
<dt><b>outdir</b>=<i>name</i></dt> 
<dd>Name for output raster map to contain movement directions</dd> 
<dt><b>start_points</b>=<i>name</i></dt> 
<dd>Name of starting vector points map <br/> Or data source for direct OGR access</dd> 
<dt><b>stop_points</b>=<i>name</i></dt> 
<dd>Name of stopping vector points map <br/> Or data source for direct OGR access</dd> 
<dt><b>start_raster</b>=<i>name</i></dt> 
<dd>Name of starting raster points map</dd> 
<dt><b>start_coordinates</b>=<i>east,north[,</i><i>east,north</i>,...]</dt> 
<dd>Coordinates of starting point(s) (E,N)</dd> 
<dt><b>stop_coordinates</b>=<i>east,north[,</i><i>east,north</i>,...]</dt> 
<dd>Coordinates of stopping point(s) (E,N)</dd> 
<dt><b>max_cost</b>=<i>value</i></dt> 
<dd>Maximum cumulative cost <br/> Default: <i>0</i></dd> 
<dt><b>null_cost</b>=<i>value</i></dt> 
<dd>Cost assigned to null cells. By default, null cells are excluded</dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd> 
<dt><b>walk_coeff</b>=<i>a,b,c,d</i></dt> 
<dd>Coefficients for walking energy formula parameters a,b,c,d <br/> Default: <i>0.72,6.0,1.9998,-1.9998</i></dd> 
<dt><b>lambda</b>=<i>float</i></dt> 
<dd>Lambda coefficients for combining walking energy and friction cost <br/> Default: <i>1.0</i></dd> 
<dt><b>slope_factor</b>=<i>float</i></dt> 
<dd>Slope factor determines travel energy cost per height step <br/> Default: <i>-0.2125</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.walk</i> computes anisotropic cumulative cost of moving between different geographic locations on an input elevation raster map whose cell category values represent elevation combined with an input raster map layer whose cell values represent friction cost.</p>
<p><i>r.walk</i> outputs 1) a raster map showing the lowest cumulative cost (time) of moving between each cell and the user-specified starting points and 2) a second raster map showing the movement direction to the next cell on the path back to the start point (see Movement Direction). It uses an input elevation raster map whose cell category values represent elevation, combined with a second input raster map whose cell values represent friction costs.</p>
<p>This function is similar to <i>r.cost</i>, but in addition to a friction map, it considers an anisotropic travel time due to the different walking speed associated with downhill and uphill movements.</p> <h2>NOTES</h2>
<p>The formula from Aitken 1977/Langmuir 1984 (based on Naismith’s rule for walking times) has been used to estimate the cost parameters of specific slope intervals: <br/>
</p>
<pre>T = a*delta_S + b*delta_H_uphill + c*delta_H_moderate_downhill + d*delta_H_steep_downhill
</pre>
<p>where:</p> <ul> <li>T is time of movement in seconds,</li> <li>delta S is the horizontal distance covered in meters,</li> <li>delta H is the altitude difference in meters.</li>
</ul> <p>The a, b, c, d <b>walk_coeff</b> parameters take in account movement speed in the different conditions and are linked to:</p> <ul> <li>a: time in seconds it takes to walk for 1 meter a flat surface (1/walking speed)</li> <li>b: additional walking time in seconds, per meter of elevation gain on uphill slopes</li> <li>c: additional walking time in seconds, per meter of elevation loss on moderate downhill slopes (use positive value for decreasing cost)</li> <li>d: additional walking time in seconds, per meter of elevation loss on steep downhill slopes (use negative value for increasing cost)</li>
</ul><p>It has been proved that moving downhill is favourable up to a specific slope value threshold, after that it becomes unfavourable. The default slope value threshold (<b>slope_factor</b>) is -0.2125, corresponding to tan(-12), calibrated on human behaviour (&gt;5 and &lt;12 degrees: moderate downhill; &gt;12 degrees: steep downhill). The default values for a, b, c, d <b>walk_coeff</b> parameters are those proposed by Langmuir (0.72, 6.0, 1.9998, -1.9998), based on man walking effort in standard conditions.</p><p>The <b>friction</b> cost parameter represents a time penalty in seconds of additional walking time to cross 1 meter distance. Friction cost can be any floating point value ≥ 0. A friction map is a required parameter; if no friction costs are desired, a friction map should be a raster in which all cells have a value of 0.</p>
<p>The <b>lambda</b> parameter is a dimensionless scaling factor of the friction cost: <br/>
</p>
<pre>total cost = movement time cost + lambda * friction costs * delta_S
</pre>
<p>For a more accurate result, the &quot;knight’s move&quot; option can be used (although it is more time consuming). In the diagram below, the center location (O) represents a grid cell from which cumulative distances are calculated. Those neighbours marked with an x are always considered for cumulative cost updates. With the &quot;knight’s move&quot; option, the neighbours marked with a K are also considered. <br/>
</p>
<pre>  K   K
K x x x K
  x O x
K x x x K
  K   K
</pre>
<p>The minimum cumulative costs are computed using Dijkstra’s algorithm, that find an optimum solution (for more details see <i>r.cost</i>, that uses the same algorithm).</p> <h2>Movement Direction</h2>
<p>The movement direction surface is created to record the sequence of movements that created the cost accumulation surface. This movement direction surface can be used by <i>r.path</i> to recover a path from an end point back to the start point. The direction of each cell points towards the next cell. The directions are recorded as degrees CCW from East: <br/>
</p>
<pre>       112.5      67.5         i.e. a cell with the value 135
157.5  135   90   45   22.5    means the next cell is to the north-west
       180   x   360
202.5  225  270  315  337.5
       247.5     292.5
</pre>
<p>Once <i>r.walk</i> computes the cumulative cost map as a linear combination of friction cost (from friction map) and the altitude and distance covered (from the digital elevation model), the associated movement direction map can be used by <i>r.path</i> to find the minimum cost path.</p>
<p><i>r.walk</i>, like most all GRASS raster programs, is also made to be run on maps larger that can fit in available computer memory. As the algorithm works through the dynamic list of cells it can move almost randomly around the entire area. <i>r.walk</i> divides the entire area into a number of pieces and swaps these pieces in and out of memory (to and from disk) as needed. This provides a virtual memory approach optimally designed for 2-D raster maps. The amount of memory to be used by <i>r.walk</i> can be controlled with the <b>memory</b> option, default is 300 MB. For systems with less memory this value will have to be set to a lower value.</p> <h2>EXAMPLES</h2>
<p>We compute a map showing how far a lost person could get from the point where he or she was last seen while taking into account the topography and landcover. <br/>
</p>
<pre>g.region swwake_30m -p
# create friction map based on land cover
r.recode landclass96 out=friction rules=- &lt;&lt; EOF
1:3:0.1:0.1
4:5:10.:10.
6:6:1000.0:1000.0
7:7:0.3:0.3
EOF
r.walk -k elevation=elev_ned_30m friction=friction output=walkcost \
    start_coordinates=635576,216485 lambda=0.5 max=10000
# compute contours on the cost surface to better understand
# how far the person can get in certain time (1000 is in seconds)
r.contour walkcost output=walkcost step=1000
</pre><p><i>Figure: Walkshed over a cost surface derived from topography and landcover</i></p> <h2>REFERENCES</h2> <ul> <li>Aitken, R. 1977. Wilderness areas in Scotland. Unpublished Ph.D. thesis. University of Aberdeen.</li> <li>Steno Fontanari, University of Trento, Italy, Ingegneria per l’Ambiente e il Territorio, 2000-2001. Svilluppo di metodologie GIS per la determinazione dell’accessibilità territoriale come supporto alle decisioni nella gestione ambientale.</li> <li>Langmuir, E. 1984. Mountaincraft and leadership. The Scottish Sports Council/MLTB. Cordee, Leicester.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.cost,</i> <i>r.path,</i> <i>r.in.ascii,</i> <i>r.mapcalc,</i> <i>r.recode,</i> <i>r.out.ascii</i> <i></i></p> <h2>AUTHORS</h2>
<p><b>Based on r.cost written by :</b> <br/> Antony Awaida, Intelligent Engineering, Systems Laboratory, M.I.T. <br/> James Westervelt, U.S.Army Construction Engineering Research Laboratory <br/> Updated for Grass 5 by Pierre de Mouveaux (pmx@audiovu.com)</p>
<p><b>Initial version of r.walk:</b> <br/> Steno Fontanari, 2002</p>
<p><b>Current version of r.walk:</b> <br/> Franceschetti Simone, Sorrentino Diego, Mussi Fabiano and Pasolli Mattia <br/> Correction by: Fontanari Steno, Napolitano Maurizio and Flor Roberto <br/> In collaboration with: Franchi Matteo, Vaglia Beatrice, Bartucca Luisa, Fava Valentina and Tolotti Mathias, 2004</p>
<p><b>Updated for GRASS 6.1:</b> <br/> Roberto Flor and Markus Neteler</p>
<p><b>Updated for GRASS GIS 7:</b> <br/> Markus Metz <br/> Multiple path directions sponsored by mundialis</p> <h2>SOURCE CODE</h2>
<p>Available at: r.walk source code (history)</p>
<p>Latest change: Monday Feb 09 18:47:00 2026 in commit: 8cec756bc3c21c1086ba7c09dfda94b6a0e82f04</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
