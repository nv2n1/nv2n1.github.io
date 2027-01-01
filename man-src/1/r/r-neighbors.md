---
title: "r.neighbors(1)"
name: "r-neighbors"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-neighbors/"
description: "r.neighbors – Makes each cell category value a function of the category values assigned to the cells around it, and stores new cell values in an output raster map layer."
---

<p><i></i><b>r.neighbors</b> - Makes each cell category value a function of the category values assigned to the cells around it, and stores new cell values in an output raster map layer.</p> <h2>KEYWORDS</h2>
<p>raster, algebra, statistics, aggregation, neighbor, focal statistics, filter, parallel</p> <h2>SYNOPSIS</h2>
<p>r.neighbors r.neighbors --help r.neighbors [-ac] input=name [selection=name] output=name[,name,...] [size=integer] [method=string[,string,...]] [weighting_function=string] [weighting_factor=float] [weight=name] [quantile=float[,float,...]] [title=phrase] [nprocs=integer] [memory=memory in MB] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Do not align output with the input</dd> 
<dt><b>-c</b></dt> 
<dd>Use circular neighborhood</dd> 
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
<dd>Name of input raster map</dd> 
<dt><b>selection</b>=<i>name</i></dt> 
<dd>Name of an input raster map to select the cells which should be processed</dd> 
<dt><b>output</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>size</b>=<i>integer</i></dt> 
<dd>Neighborhood size <br/> Default: <i>3</i></dd> 
<dt><b>method</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Neighborhood operation <br/> Options: <i>average, median, mode, minimum, maximum, range, stddev, sum, count, variance, diversity, interspersion, quart1, quart3, perc90, quantile</i> <br/> Default: <i>average</i></dd> 
<dt><b>weighting_function</b>=<i>string</i></dt> 
<dd>Weighting function <br/> Options: <i>none, gaussian, exponential, file</i> <br/> Default: <i>none</i> <br/> <b>none</b>: No weighting <br/> <b>gaussian</b>: Gaussian weighting function <br/> <b>exponential</b>: Exponential weighting function <br/> <b>file</b>: File with a custom weighting matrix</dd> 
<dt><b>weighting_factor</b>=<i>float</i></dt> 
<dd>Factor used in the selected weighting function (ignored for none and file)</dd> 
<dt><b>weight</b>=<i>name</i></dt> 
<dd>Text file containing weights</dd> 
<dt><b>quantile</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Quantile to calculate for method=quantile <br/> Options: <i>0.0-1.0</i></dd> 
<dt><b>title</b>=<i>phrase</i></dt> 
<dd>Title for output raster map</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i></i><b>r.neighbors</b> looks at each cell in a raster input map, and examines the values assigned to the cells in some user-defined &quot;neighborhood&quot; around it. It outputs a new raster map layer in which each cell is assigned a value that is some (user-specified) function of the values in that cell’s neighborhood. For example, each cell in the output layer might be assigned a value equal to the average of the values appearing in its 3 x 3 cell &quot;neighborhood&quot; in the input layer. Note that the centre cell is also included in the calculation.</p>
<p><i>Figure: Illustration for an 3x3 sum neighborhood</i></p> <h3>OPTIONS</h3>
<p>The user must specify the names of the raster map layers to be used for <b>input</b> and <b>output</b>, the <b>method</b> used to analyze neighborhood values (i.e., the neighborhood function or operation to be performed), and the <b>size</b> of the neighborhood.</p>
<p>The user can optionally specify a <b>selection</b> map, to compute new values only where the raster cells of the selection map are not NULL. In case of a NULL cells, the values from the input map are copied into the output map. This may useful to smooth only parts of an elevation map (pits, peaks, ...).</p>
<p><i>Example how to use a selection map with method=average:</i> <br/> input map: <br/>
</p>
<pre>1 1  1 1 1
1 1  1 1 1
1 1 10 1 1
1 1  1 1 1
1 1  1 1 1
</pre><p>selection map, NULL values are marked as *:
</p><pre>* * * * *
* * 1 * *
* 1 1 1 *
* * 1 * *
* * * * *
</pre><p>The output map:
</p><pre>1 1 1 1 1
1 1 2 1 1
1 2 2 2 1
1 1 2 1 1
1 1 1 1 1
</pre><p>Without using the selection map, the output map would look like this:
</p><pre>1 1 1 1 1
1 2 2 2 1
1 2 2 2 1
1 2 2 2 1
1 1 1 1 1
</pre>
<p>It is also possible to weigh cells within the neighborhood. This can be either done with a custom weights matrix or by specifying a weighting function.</p>
<p>In order to use a custom weights matrix, <i>file</i> needs to be specified as a <b>weighting_function</b> and a path to a text file containing the weights needs to be given in the <b>weight</b> option.</p>
<p>Alternatively, <i>gaussian</i> and <i>exponential</i> weighting functions can be selected as weighting function.</p>
<p>For the <i>gaussian</i> weighting function, the user specifies the sigma value (σ) for the gauss filter in the <b>weighting_factor</b> option. The sigma value represents the standard deviation of the gaussian distribution, where the weighting formula for the gaussian filter is defined as follows:</p>
<p>exp(-(x*x+y*y)/(2*σ^2))/(2*π*σ^2)</p>
<p>Lower values for sigma result in a steeper curve, so that more weight is put on cells close to the center of the moving window with a steeper decrease in weights with distance from the center.</p>
<p>For the <i>exponential</i> weighting function, the user specifies a factor for an exponential kernel in the <b>weighting_factor</b>. Negative factors result in negative exponential decrease in weights from the center cell. The weighting formula for the exponential kernel is defined as follows:</p>
<p>exp(factor*sqrt(x*x+y*y))</p>
<p>Stronger negative values for the factor result in a steeper curve, so that more weight is put on cells close to the center of the moving window with a steeper decrease in weights with distance from the center.</p>
<p>Optionally, the user can also run <i></i><b>r.neighbors</b> specify the <b>TITLE</b> to be assigned to the raster map layer <b>output</b>, select to not align the resolution of the output with that of the input (the <b>-a</b> option). These options are described further below.</p>
<p><i>Neighborhood Operation Methods:</i> The <b>neighborhood</b> operators determine what new value a center cell in a neighborhood will have after examining values inside its neighboring cells. Each cell in a raster map layer becomes the center cell of a neighborhood as the neighborhood window moves from cell to cell throughout the map layer. <i></i><b>r.neighbors</b> can perform the following operations:</p>
<dl> 
<dt><b>average</b> </dt> 
<dd>The average value within the neighborhood. In the following example, the result would be: <br/> (7*4 + 6 + 5 + 4*3)/9 = 5.6667 <br/> The result is rounded to the nearest integer (in this case 6). <br/> <pre>   Raw Data     Operation     New Data
   +---+---+---+          +---+---+---+
   | 7 | 7 | 5 |          |   |   |   |
   +---+---+---+ average  +---+---+---+
   | 4 | 7 | 4 |---------&gt;|   | 6 |   |
   +---+---+---+          +---+---+---+
   | 7 | 6 | 4 |          |   |   |   |
   +---+---+---+          +---+---+---+
    </pre> </dd> 
<dt><b>median</b> </dt> 
<dd>The value found half-way through a list of the neighborhood’s values, when these are ranged in numerical order.</dd> 
<dt><b>mode</b> </dt> 
<dd>The most frequently occurring value in the neighborhood.</dd> 
<dt><b>minimum</b> </dt> 
<dd>The minimum value within the neighborhood.</dd> 
<dt><b>maximum</b> </dt> 
<dd>The maximum value within the neighborhood.</dd> 
<dt><b>range</b> </dt> 
<dd>The range value within the neighborhood.</dd> 
<dt><b>stddev</b> </dt> 
<dd>The statistical standard deviation of values within the neighborhood (rounded to the nearest integer).</dd> 
<dt><b>sum</b> </dt> 
<dd>The sum of values within the neighborhood.</dd> 
<dt><b>count</b> </dt> 
<dd>The count of filled (not NULL) cells.</dd> 
<dt><b>variance</b> </dt> 
<dd>The statistical variance of values within the neighborhood (rounded to the nearest integer).</dd> 
<dt><b>diversity</b> </dt> 
<dd>The number of different values within the neighborhood. In the above example, the diversity is 4.</dd> 
<dt><b>interspersion</b> </dt> 
<dd>The percentage of cells containing values which differ from the values assigned to the center cell in the neighborhood, plus 1. In the above example, the interspersion is: <br/> 5/8 * 100 + 1 = 63.5 <br/> The result is rounded to the nearest integer (in this case 64).</dd> 
<dt><b>quart1, quart3</b> </dt> 
<dd>The result will be the first or the third quartile (equal of 25th and 75th percentiles).</dd> 
<dt><b>perc90</b> </dt> 
<dd>The result will be the 90th percentile of neighborhood.</dd> 
<dt><b>quantile</b> </dt> 
<dd>Any quantile as specified by &quot;quantile&quot; input parameter.</dd>
</dl>
<p><i>Neighborhood Size:</i> The neighborhood <b>size</b> specifies which cells surrounding any given cell fall into the neighborhood for that cell. The <b>size</b> must be an odd integer and represent the length of one of moving window edges in cells. For example, a size value of 3 will result in <br/>
</p>
<pre>                              _ _ _
                             |_|_|_|
    3 x 3 neighborhood ---&gt;  |_|_|_|
                             |_|_|_|
</pre>
<p><i>Matrix weights:</i> A custom matrix can be used if none of the neighborhood operation methods are desirable by using the <b>weight</b>. This option must be used in conjunction with the <b>size</b> option to specify the matrix size and <i>file</i> needs to be specified as <b>weighting_function</b>. The weights desired are to be entered into a text file. For example, to calculate the focal mean with a matrix <b>size</b> of 3, <br/>
</p>
<pre>r.neigbors in=input.map out=output.map size=3 weighting_function=file \
weight=weights.txt
</pre><p>The contents of the weight.txt file:
</p><pre>3 3 3
1 4 8
9 5 3
</pre><p>This corresponds to the following 3x3 matrix:
</p><pre>+-+-+-+
|3|3|3|
+-+-+-+
|1|4|8|
+-+-+-+
|9|5|3|
+-+-+-+
</pre><p>To calculate an annulus shaped neighborhood the contents of weight.txt file may be e.g. for size=5:
</p><pre> 0 1 1 1 0
 1 0 0 0 1
 1 0 0 0 1
 1 0 0 0 1
 0 1 1 1 0
</pre><p>The way that weights are used depends upon the specific aggregate (<b>method</b>) being used. However, most of the aggregates have the property that multiplying all of the weights by the same factor won’t change the final result (an exception is <b>method=count</b>). Also, most (if not all) of them have the properties that an integer weight of N is equivalent to N occurrences of the cell value, and having all weights equal to one produces the same result as when weights are not used. When weights are used, the calculation for <b>method=average</b> is:
</p><pre>  sum(w[i]*x[i]) / sum(w[i])
</pre><p>In the case where all weights are zero, this will end up with both the numerator and denominator to zero, which produces a NULL result.</p><h3>FLAGS</h3>
<dl> 
<dt><b>-a</b> </dt> 
<dd>If specified, <i></i><b>r.neighbors</b> will not align the output raster map layer with that of the input raster map layer. The <i></i><b>r.neighbors</b> program works in the current geographic region. It is recommended, but not required, that the resolution of the geographic region be the same as that of the raster map layer. By default, if unspecified, <i></i><b>r.neighbors</b> will align these geographic region settings.</dd> 
<dt><b>-c</b> </dt> 
<dd>This flag will use a circular neighborhood for the moving analysis window, centered on the current cell.</dd>
</dl>
<p>The exact masks for the first few neighborhood sizes are as follows: <br/>
</p>
<pre>3x3     . X .        5x5    . . X . .    7x7    . . . X . . .
        X O X               . X X X .           . X X X X X .
        . X .               X X O X X           . X X X X X .
                            . X X X .           X X X O X X X
                            . . X . .           . X X X X X .
                                                . X X X X X .
                                                . . . X . . .
9x9    . . . . X . . . .        11x11   . . . . . X . . . . .
       . . X X X X X . .                . . X X X X X X X . .
       . X X X X X X X .                . X X X X X X X X X .
       . X X X X X X X .                . X X X X X X X X X .
       X X X X O X X X X                . X X X X X X X X X .
       . X X X X X X X .                X X X X X O X X X X X
       . X X X X X X X .                . X X X X X X X X X .
       . . X X X X X . .                . X X X X X X X X X .
       . . . . X . . . .                . X X X X X X X X X .
                                        . . X X X X X X X . .
                                        . . . . . X . . . . .
</pre> <h2>NOTES</h2>
<p>The <i></i><b>r.neighbors</b> program works in the current geographic region with the current mask, if any. It is recommended, but not required, that the resolution of the geographic region be the same as that of the raster map layer. By default, <i></i><b>r.neighbors</b> will align these geographic region settings. However, the user can select to keep original input and output resolutions which are not aligned by specifying this (e.g., using the <b>-a</b> option).</p>
<p><i></i><b>r.neighbors</b> doesn’t propagate NULLs, but computes the aggregate over the non-NULL cells in the neighborhood.</p>
<p>The <b>-c</b> flag and the <b>weights</b> parameter are mutually exclusive. Any use of the two together will produce an error. Differently-shaped neighborhood analysis windows may be achieved by using the <b>weight=</b> parameter to specify a weights file where all values are equal. The user can also vary the weights at the edge of the neighborhood according to the proportion of the cell that lies inside the neighborhood circle, effectively anti-aliasing the analysis mask.</p>
<p>For aggregates where a weighted calculation isn’t meaningful (specifically: minimum, maximum, diversity and interspersion), the weights are used to create a binary mask, where zero causes the cell to be ignored and any non-zero value causes the cell to be used.</p>
<p><i></i><b>r.neighbors</b> copies the GRASS <i>color</i> files associated with the input raster map layer for those output map layers that are based on the neighborhood average, median, mode, minimum, and maximum. Because standard deviation, variance, diversity, and interspersion are indices, rather than direct correspondents to input values, no <i>color</i> files are copied for these map layers. (The user should note that although the <i>color</i> file is copied for <i>average</i> neighborhood function output, whether or not the color file makes sense for the output will be dependent on the input data values.)</p> <h3>Propagation of output precision</h3>
<p>The following logic has been implemented: For any aggregate, there are two factors affecting the output type:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Whether the input map is integer or floating-point.</dd> 
<dt><b>2</b></dt> 
<dd>Whether the weighted or unweighted version of the aggregate is used.</dd>
</dl>
<p>These combine to create four possibilities:</p>

<table> <tr> <td>input type/weight</td> <td> </td> <td>integer</td> <td> </td> <td>float</td> </tr> <tr> <td>no</td> <td> </td> <td>yes</td> <td> </td> <td>no</td> <td> </td> <td>yes</td> </tr> <tr> <td>average</td> <td> </td> <td>float</td> <td> </td> <td>float</td> <td> </td> <td>float</td> <td> </td> <td>float</td> </tr> <tr> <td>median</td> <td> </td> <td>[1]</td> <td> </td> <td>[1]</td> <td> </td> <td>float</td> <td> </td> <td>float</td> </tr> <tr> <td>mode</td> <td> </td> <td>integer</td> <td> </td> <td>integer</td> <td> </td> <td>[2]</td> <td> </td> <td>[2]</td> </tr> <tr> <td>minimum</td> <td> </td> <td>integer</td> <td> </td> <td>integer</td> <td> </td> <td>float</td> <td> </td> <td>float</td> </tr> <tr> <td>maximum</td> <td> </td> <td>integer</td> <td> </td> <td>integer</td> <td> </td> <td>float</td> <td> </td> <td>float</td> </tr> <tr> <td>range</td> <td> </td> <td>integer</td> <td> </td> <td>integer</td> <td> </td> <td>float</td> <td> </td> <td>float</td> </tr> <tr> <td>stddev</td> <td> </td> <td>float</td> <td> </td> <td>float</td> <td> </td> <td>float</td> <td> </td> <td>float</td> </tr> <tr> <td>sum</td> <td> </td> <td>integer</td> <td> </td> <td>float</td> <td> </td> <td>float</td> <td> </td> <td>float</td> </tr> <tr> <td>count</td> <td> </td> <td>integer</td> <td> </td> <td>float</td> <td> </td> <td>integer</td> <td> </td> <td>float</td> </tr> <tr> <td>variance</td> <td> </td> <td>float</td> <td> </td> <td>float</td> <td> </td> <td>float</td> <td> </td> <td>float</td> </tr> <tr> <td>diversity</td> <td> </td> <td>integer</td> <td> </td> <td>integer</td> <td> </td> <td>integer</td> <td> </td> <td>integer</td> </tr> <tr> <td>interspersion</td> <td> </td> <td>integer</td> <td> </td> <td>integer</td> <td> </td> <td>integer</td> <td> </td> <td>integer</td> </tr> <tr> <td>quart1</td> <td> </td> <td>[1]</td> <td> </td> <td>[1]</td> <td> </td> <td>float</td> <td> </td> <td>float</td> </tr> <tr> <td>quart3</td> <td> </td> <td>[1]</td> <td> </td> <td>[1]</td> <td> </td> <td>float</td> <td> </td> <td>float</td> </tr> <tr> <td>perc90</td> <td> </td> <td>[1]</td> <td> </td> <td>[1]</td> <td> </td> <td>float</td> <td> </td> <td>float</td> </tr> <tr> <td>quantile</td> <td> </td> <td>[1]</td> <td> </td> <td>[1]</td> <td> </td> <td>float</td> <td> </td> <td>float</td> </tr>
</table>
<p>[1] For integer input, quantiles may produce float results from interpolating between adjacent values. <br/> [2] Calculating the mode of floating-point data is essentially meaningless.</p>
<p>With the current aggregates, there are 5 cases:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Output is always float: average, variance, stddev, quantiles (with interpolation).</dd> 
<dt><b>2</b></dt> 
<dd>Output is always integer: diversity, interspersion.</dd> 
<dt><b>3</b></dt> 
<dd>Output is integer if unweighted, float if weighted: count.</dd> 
<dt><b>4</b></dt> 
<dd>Output matches input: minimum, maximum, range, mode (subject to note 2 above), quantiles (without interpolation).</dd> 
<dt><b>5</b></dt> 
<dd>Output is integer for integer input and unweighted aggregate, otherwise float: sum.</dd>
</dl> <h3>Performance</h3>
<p>To enable parallel processing, the user can specify the number of threads to be used with the <b>nprocs</b> parameter (default 1). The <b>memory</b> parameter (default 300) can also be provided to determine the size of the buffer for computation. <br/> <i>Figure: Benchmark on the left shows execution time for different</i> <i>number of cells, benchmark in the middle shows execution time for different sizes of neighborhood</i> <i>for a 10000x10000 raster and benchmark on the right shows execution time</i> <i>for different memory size for a 10000x10000 raster. See benchmark scripts in source code.</i> <i>(Intel Core i9-10940X CPU @ 3.30GHz x 28) </i></p>
<p>To reduce the memory requirements to minimum, set option <b>memory</b> to zero. To take advantage of the parallelization, GRASS needs to be compiled with OpenMP enabled.</p> <h2>EXAMPLES</h2> <h3>Measure occupancy of neighborhood</h3>
<p>Set up 10x10 computational region to aid visual inspection of results <br/>
</p>
<pre>g.region rows=10 cols=10
</pre>
<p>Fill 50% of computational region with randomly located cells. &quot;distance=0&quot; will allow filling adjacent cells. <br/>
</p>
<pre>r.random.cells output=random_cells distance=0 ncells=50
</pre>
<p>Count non-empty (not NULL) cells in 3x3 neighborhood <br/>
</p>
<pre>r.neighbors input=random_cells output=counts method=count
</pre>
<p>Optionally - exclude centre cell from the count (= only look around) <br/>
</p>
<pre>r.mapcalc &quot;count_around = if( isnull(random_cells), counts, counts - 1)&quot;
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.clump,</i> <i>r.mapcalc,</i> <i>r.mfilter,</i> <i>r.statistics,</i> <i>r.support</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original version: Michael Shapiro, U.S.Army Construction Engineering Research Laboratory <br/> Updates for GRASS GIS 7 by Glynn Clements and others</p> <h2>SOURCE CODE</h2>
<p>Available at: r.neighbors source code (history)</p>
<p>Latest change: Thursday Dec 18 02:17:31 2025 in commit: 3648167c5b1f0a73225e8be71956cfc7739e79c8</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
