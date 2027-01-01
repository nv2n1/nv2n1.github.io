---
title: "v.generalize(1)"
name: "v-generalize"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-generalize/"
description: "v.generalize – Performs vector based generalization."
---

<p><i></i><b>v.generalize</b> - Performs vector based generalization.</p> <h2>KEYWORDS</h2>
<p>vector, generalization, simplification, smoothing, displacement, network generalization, topology, geometry</p> <h2>SYNOPSIS</h2>
<p>v.generalize v.generalize --help v.generalize [-lt] input=name [layer=string] [type=string[,string,...]] output=name [error=name] method=string threshold=float [look_ahead=integer] [reduction=float] [slide=float] [angle_thresh=float] [degree_thresh=integer] [closeness_thresh=float] [betweeness_thresh=float] [alpha=float] [beta=float] [iterations=integer] [cats=range] [where=sql_query] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-l</b></dt> 
<dd>Disable loop support <br/> Do not modify end points of lines forming a closed loop</dd> 
<dt><b>-t</b></dt> 
<dd>Do not copy attributes</dd> 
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
<dd>Layer number or name (’-1’ for all layers) <br/> A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name. <br/> Default: <i>-1</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Input feature type <br/> Options: <i>line, boundary, area</i> <br/> Default: <i>line,boundary,area</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>error</b>=<i>name</i></dt> 
<dd>Error map with failed generalizations <br/> Lines and boundaries causing errors (collapsed to a point or topology errors)</dd> 
<dt><b>method</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Generalization algorithm <br/> Options: <i>douglas, douglas_reduction, lang, reduction, reumann, boyle, sliding_averaging, distance_weighting, chaiken, hermite, snakes, network, displacement</i> <br/> <b>douglas</b>: Douglas-Peucker Algorithm <br/> <b>douglas_reduction</b>: Douglas-Peucker Algorithm with reduction parameter <br/> <b>lang</b>: Lang Simplification Algorithm <br/> <b>reduction</b>: Vertex Reduction Algorithm eliminates points close to each other <br/> <b>reumann</b>: Reumann-Witkam Algorithm <br/> <b>boyle</b>: Boyle’s Forward-Looking Algorithm <br/> <b>sliding_averaging</b>: McMaster’s Sliding Averaging Algorithm <br/> <b>distance_weighting</b>: McMaster’s Distance-Weighting Algorithm <br/> <b>chaiken</b>: Chaiken’s Algorithm <br/> <b>hermite</b>: Interpolation by Cubic Hermite Splines <br/> <b>snakes</b>: Snakes method for line smoothing <br/> <b>network</b>: Network generalization <br/> <b>displacement</b>: Displacement of lines close to each other</dd> 
<dt><b>threshold</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Maximal tolerance value <br/> Options: <i>0-1000000000</i></dd> 
<dt><b>look_ahead</b>=<i>integer</i></dt> 
<dd>Look-ahead parameter <br/> Default: <i>7</i></dd> 
<dt><b>reduction</b>=<i>float</i></dt> 
<dd>Percentage of the points in the output of ’douglas_reduction’ algorithm <br/> Options: <i>0-100</i> <br/> Default: <i>50</i></dd> 
<dt><b>slide</b>=<i>float</i></dt> 
<dd>Slide of computed point toward the original point <br/> Options: <i>0-1</i> <br/> Default: <i>0.5</i></dd> 
<dt><b>angle_thresh</b>=<i>float</i></dt> 
<dd>Minimum angle between two consecutive segments in Hermite method <br/> Options: <i>0-180</i> <br/> Default: <i>3</i></dd> 
<dt><b>degree_thresh</b>=<i>integer</i></dt> 
<dd>Degree threshold in network generalization <br/> Default: <i>0</i></dd> 
<dt><b>closeness_thresh</b>=<i>float</i></dt> 
<dd>Closeness threshold in network generalization <br/> Options: <i>0-1</i> <br/> Default: <i>0</i></dd> 
<dt><b>betweeness_thresh</b>=<i>float</i></dt> 
<dd>Betweeness threshold in network generalization <br/> Default: <i>0</i></dd> 
<dt><b>alpha</b>=<i>float</i></dt> 
<dd>Snakes alpha parameter <br/> Default: <i>1.0</i></dd> 
<dt><b>beta</b>=<i>float</i></dt> 
<dd>Snakes beta parameter <br/> Default: <i>1.0</i></dd> 
<dt><b>iterations</b>=<i>integer</i></dt> 
<dd>Number of iterations <br/> Default: <i>1</i></dd> 
<dt><b>cats</b>=<i>range</i></dt> 
<dd>Category values <br/> Example: 1,3,7-9,13</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.generalize</i> is a module for the generalization of GRASS vector maps. This module consists of algorithms for line simplification, line smoothing, network generalization and displacement (new methods may be added later).</p>
<p>The <b>cats</b> and <b>where</b> options are used only if a <b>layer</b> &gt; 0 is specified, otherwise, those options are ignored. Be aware that the default is <i>layer=-1</i>, meaning that all layers are processed, ignoring the <b>cats</b> and <b>where</b> options.</p>
<p>If <b>type=area</b> is selected, boundaries of selected areas will be generalized, and the options <b>cats</b>, <b>where</b>, and <b>layer</b> will be used to select areas.</p> <h2>NOTES</h2>
<p>(Line) simplification is a process of reducing the complexity of vector features. The module transforms a line into another line consisting of fewer vertices, that still approximate the original line. Most of the algorithms described below select a subset of points on the original line.</p>
<p>(Line) smoothing is a &quot;reverse&quot; process which takes as input a line and produces a smoother approximate of the original. In some cases, this is achieved by inserting new vertices into the original line, and can total up to 4000% of the number of vertices in the original. In such an instance, it is always a good idea to simplify the line after smoothing.</p>
<p>Smoothing and simplification algorithms implemented in this module work line by line, i.e. simplification/smoothing of one line does not affect the other lines; they are treated separately. For isolated loops formed by a single line/boundary, he first and the last point of each line/boundary can be translated and/or deleted, unless the <i>-l</i> flag is used to disable loop support.</p>
<p>Lines and boundaries are not translated if they would collapse to a single point. Boundaries are not translated if they would intersect with themselves or other boundaries. Such erroneous features are written to an optional <i>error</i> vector map. Overlaying the <i>error</i> map over the generalized map indicates the kind of error. Lines/boundaries collapsing to a point are written out as points, boundaries violating topology are written out as boundaries. The <i>error</i> map can be overlaid over the generalized map to understand why some features were not generalized.</p> <h3>SIMPLIFICATION</h3>
<p>Simplification can fail for many boundaries if the simplification parameters would result in a large reduction of vertices. If many lines/boundaries could not be simplified, try different parameters that would cause a lower degree of simplification.</p>
<p><i>v.generalize</i> contains following line simplification algorithms:</p> <ul> <li>Douglas-Peucker Algorithm</li> <li>Douglas-Peucker Reduction Algorithm</li> <li>Lang Algorithm</li> <li>Vertex Reduction</li> <li>Reumann-Witkam Algorithm</li>
</ul><p>Different algorithms require different parameters, but all the algorithms have one parameter in common: the <b>threshold</b> parameter, given in map units (for latitude-longitude projects: in decimal degree). In general, the degree of simplification increases with the increasing value of <b>threshold</b>.</p><h3>ALGORITHM DESCRIPTIONS</h3> <ul> <li><i>Douglas-Peucker</i> - &quot;Quicksort&quot; of line simplification, the most widely used algorithm. Input parameters: <b>input</b>, <b>threshold</b>. For more information, see: <br/> http://geomalgorithms.com/a16-_decimate-1.html.</li> <li><i>Douglas-Peucker Reduction Algorithm</i> is essentially the same algorithm as the algorithm above, the difference being that it takes an additional <b>reduction</b> parameter which denotes the percentage of the number of points on the new line with respect to the number of points on the original line. Input parameters: <b>input</b>, <b>threshold</b>, <b>reduction</b>.</li> <li><i>Lang</i> - Another standard algorithm. Input parameters: <b>input</b>, <b>threshold</b>, <b>look_ahead</b>. For an excellent description, see: <br/> http://www.sli.unimelb.edu.au/gisweb/LGmodule/LGLangVisualisation.htm.</li> <li><i>Vertex Reduction</i> - Simplest among the algorithms. Input parameters: <b>input</b>, <b>threshold</b>. Given a line, this algorithm removes the points of this line which are closer to each other than <b>threshold</b>. More precisely, if p1 and p2 are two consecutive points, and the distance between p2 and p1 is less than <b>threshold</b>, it removes p2 and repeats the same process on the remaining points.</li> <li><i>Reumann-Witkam</i> - Input parameters: <b>input</b>, <b>threshold</b>. This algorithm quite reasonably preserves the global characteristics of the lines. For more information, see for example: <br/> http://psimpl.sourceforge.net/reumann-witkam.html.</li>
</ul> <p><i>Douglas-Peucker</i> and <i>Douglas-Peucker Reduction Algorithm</i> use the same method to simplify the lines. Note that <br/>
</p>
<pre>v.generalize input=boundary_county output=boundary_county_dp20 method=douglas threshold=20
</pre>
<p>is equivalent to <br/>
</p>
<pre>v.generalize input=boundary_county output=boundary_county_dp_red20_100 \
             method=douglas_reduction threshold=20 reduction=100
</pre>
<p>However, in this case, the first method is faster. Also observe that <i>douglas_reduction</i> never outputs more vertices than <i>douglas</i>, and that, in general, <i>douglas</i> is more efficient than <i>douglas_reduction</i>. More importantly, the effect of <br/>
</p>
<pre>v.generalize input=boundary_county output=boundary_county_dp_red0_30 \
             method=douglas_reduction threshold=0 reduction=30
</pre>
<p>is that ’out’ contains approximately only 30% of points of ’in’.</p> <h3>SMOOTHING</h3>
<p>The following smoothing algorithms are implemented in <i>v.generalize</i>:</p> <ul> <li><i>Boyle’s Forward-Looking Algorithm</i> - The position of each point depends on the position of the previous points and the point <b>look_ahead</b> ahead. <b>look_ahead</b> consecutive points. Input parameters: <b>input</b>, <b>look_ahead</b>.</li> <li><i>McMaster’s Sliding Averaging Algorithm</i> - Input Parameters: <b>input</b>, <b>slide</b>, <b>look_ahead</b>. The new position of each point is the average of the <b>look_ahead</b> points around. Parameter <b>slide</b> is used for linear interpolation between old and new position (see below).</li> <li><i>McMaster’s Distance-Weighting Algorithm</i> - Takes the weighted average of <b>look_ahead</b> consecutive points where the weight is the reciprocal of the distance from the point to the currently smoothed point. The parameter <b>slide</b> is used for linear interpolation between the original position of the point and newly computed position where value 0 means the original position. Input parameters: <b>input</b>, <b>slide</b>, <b>look_ahead</b>.</li> <li><i>Chaiken’s Algorithm</i> - &quot;Inscribes&quot; a line touching the original line such that the points on this new line are at least <i>threshold</i> apart. Input parameters: <b>input</b>, <b>threshold</b>. This algorithm approximates the given line very well.</li> <li><i>Hermite Interpolation</i> - This algorithm takes the points of the given line as the control points of hermite cubic spline and approximates this spline by the points approximately <b>threshold</b> apart. This method has excellent results for small values of <b>threshold</b>, but in this case it produces a huge number of new points and some simplification is usually needed. Input parameters: <b>input</b>, <b>threshold</b>, <b>angle_thresh</b>. <b>Angle_thresh</b> is used for reducing the number of the points. It denotes the minimal angle (in degrees) between two consecutive segments of a line.</li> <li><i>Snakes</i> is the method of minimisation of the &quot;energy&quot; of a line. This method preserves the general characteristics of the lines but smooths the &quot;sharp corners&quot; of a line. Input parameters <b>input</b>, <b>alpha</b>, <b>beta</b>. This algorithm works very well for small values of <b>alpha</b> and <b>beta</b> (between 0 and 5). These parameters affect the &quot;sharpness&quot; and the curvature of the computed line.</li>
</ul><p>One of the key advantages of <i>Hermite Interpolation</i> is the fact that the computed line always passes through the points of the original line, whereas the lines produced by the remaining algorithms never pass through these points. In some sense, this algorithm outputs a line which &quot;circumscribes&quot; the input line.</p><p>On the other hand, <i>Chaiken’s Algorithm</i> outputs a line which &quot;inscribes&quot; a given line. The output line always touches/intersects the centre of the input line segment between two consecutive points. For more iterations, the property above does not hold, but the computed lines are very similar to the Bezier Splines. The disadvantage of the two algorithms given above is that they increase the number of points. However, <i>Hermite Interpolation</i> can be used as another simplification algorithm. To achieve this, it is necessary to set <i>angle_thresh</i> to higher values (15 or so).</p>
<p>One restriction on both McMasters’ Algorithms is that <i>look_ahead</i> parameter must be odd. Also note that these algorithms have no effect if <i>look_ahead = 1</i>.</p>
<p>Note that <i>Boyle’s</i>, <i>McMasters’</i> and <i>Snakes</i> algorithm are sometimes used in the signal processing to smooth the signals. More importantly, these algorithms never change the number of points on the lines; they only translate the points, and do not insert any new points.</p>
<p><i>Snakes</i> Algorithm is (asymptotically) the slowest among the algorithms presented above. Also, it requires quite a lot of memory. This means that it is not very efficient for maps with the lines consisting of many segments.</p> <h3>DISPLACEMENT</h3>
<p>The displacement is used when the lines overlap and/or are close to each other at the current level of detail. In general, displacement methods move the conflicting features apart so that they do not interact and can be distinguished.</p>
<p>This module implements an algorithm for displacement of linear features based on the <i>Snakes</i> approach. This method generally yields very good results; however, it requires a lot of memory and is not very efficient.</p>
<p>Displacement is selected by <b>method=displacement</b>. It uses the following parameters:</p> <ul> <li><b>threshold</b> - specifies critical distance. Two features interact if they are closer than <b>threshold</b> apart.</li> <li><b>alpha</b>, <b>beta</b> - These parameters define the rigidity of lines. For larger values of <b>alpha</b>, <b>beta</b> (&gt;=1), the algorithm does a better job at retaining the original shape of the lines, possibly at the expense of displacement distance. If the values of <b>alpha</b>, <b>beta</b> are too small (&lt;=0.001), then the lines are moved sufficiently, but the geometry and topology of lines can be destroyed. Most likely the best way to find the good values of <b>alpha</b>, <b>beta</b> is by trial and error.</li> <li><b>iterations</b> - denotes the number of iterations the interactions between the lines are resolved. Good starting points for values of <b>iterations</b> are between 10 and 100.</li>
</ul><p>The lines affected by the algorithm can be specified by the <b>layer</b>, <b>cats</b> and <b>where</b> parameters.</p><h3>NETWORK GENERALIZATION</h3>
<p>Used for selecting &quot;the most important&quot; part of the network. This is based on the graph algorithms. Network generalization is applied if method=network. The algorithm calculates three centrality measures for each line in the network and only the lines with the values greater than thresholds are selected. The behaviour of algorithm can be altered by the following parameters:</p> <ul> <li><b>degree_thresh</b> - algorithm selects only the lines which share a point with at least <b>degree_thresh</b> different lines.</li> <li><b>closeness_thresh</b> - is always in the range (0, 1]. Only the lines with the closeness centrality value at least <b>closeness_thresh</b> apart are selected. The lines in the centre of a network have greater values of this measure than the lines near the border of a network. This means that this parameter can be used for selecting the centre(s) of a network. Note that if closeness_thresh=0 then everything is selected.</li> <li><b>betweeness_thresh</b> - Again, only the lines with a betweeness centrality measure at least <b>betweeness_thresh</b> are selected. This value is always positive and is larger for large networks. It denotes to what extent a line is in between the other lines in the network. This value is large for the lines which lie between other lines and lie on the paths between two parts of a network. In the terminology of road networks, these are highways, bypasses, main roads/streets, etc.</li>
</ul><p>All three parameters above can be presented at the same time. In that case, the algorithm selects only the lines which meet each criterion.</p><p>Also, the outputted network may not be connected if the value of <b>betweeness_thresh</b> is too large.</p> <h2>EXAMPLES</h2> <h3>SIMPLIFICATION EXAMPLE</h3>
<p>Simplification of county boundaries with DP method (North Carolina sample dataset), threshold given in mapset units (here: meters): <br/>
</p>
<pre>v.generalize input=boundary_county output=boundary_county_dp20 \
  method=douglas threshold=20 error=boundary_county_dp20_leftover
</pre><p><i>Figure: Vector simplification example (spatial subset:</i> <i>original map shown in black, simplified map with 26% remaining vertices shown in red)</i></p> <h3>SMOOTHING EXAMPLE</h3>
<p>Smoothing of road network with Chaiken method (North Carolina sample dataset), threshold given in mapset units (here: meters): <br/>
</p>
<pre>v.generalize input=roads output=roads_chaiken method=chaiken \
  threshold=1 error=roads_chaiken_leftover
</pre><p><i>Figure: Vector smoothing example (spatial subset:</i> <i>original map shown in black, smoothed map with 500% increased number of vertices shown in red)</i></p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.clean,</i> <i>v.dissolve</i> <i></i></p>
<p>v.generalize Tutorial (GRASS-Wiki)</p> <h2>AUTHORS</h2>
<p>Daniel Bundala, Google Summer of Code 2007, Student <br/> Wolf Bergenheim, Mentor <br/> Partial rewrite: Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: v.generalize source code (history)</p>
<p>Latest change: Monday Nov 03 07:06:22 2025 in commit: 072a1ce62e0d4ac0444c685586c2d9bc210226b4</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
