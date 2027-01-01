---
title: "r.mfilter(1)"
name: "r-mfilter"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-mfilter/"
description: "r.mfilter – Performs raster map matrix filter."
---

<p><i></i><b>r.mfilter</b> - Performs raster map matrix filter.</p> <h2>KEYWORDS</h2>
<p>raster, algebra, statistics, filter, parallel</p> <h2>SYNOPSIS</h2>
<p>r.mfilter r.mfilter --help r.mfilter [-z] input=name output=name filter=name [repeat=integer] [title=string] [nprocs=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-z</b></dt> 
<dd>Apply filter only to null data values</dd> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>filter</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Path to filter file</dd> 
<dt><b>repeat</b>=<i>integer</i></dt> 
<dd>Number of times to repeat the filter <br/> Default: <i>1</i></dd> 
<dt><b>title</b>=<i>string</i></dt> 
<dd>Output raster map title</dd> 
<dt><b>nprocs</b>=<i>integer</i></dt> 
<dd>Number of threads for parallel computing <br/> 0: use OpenMP default; &gt;0: use nprocs; &lt;0: use MAX-nprocs <br/> Default: <i>0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.mfilter</i> filters the raster <i>input</i> to produce the raster <i>output</i> according to the matrix <i>filter</i> designed by the user (see <i>FILTERS</i> below).</p>
<p><i>Figure: Illustration for a custom 3x3 filter</i></p>
<p>The filter is applied <i>repeat</i> times (default <i>value</i> is 1). The <i>output</i> raster map layer can be given a <i>TITLE</i> if desired. (This TITLE should be put in quotes if it contains more than one word.)</p>
<p>With <b>-z</b> flag the filter is applied only to null values in the input raster map layer. The non-null category values are not changed. Note that if there is more than one filter step, this rule is applied to the intermediate raster map layer -- only null category values which result from the first filter will be changed. In most cases this will NOT be the desired result. Hence -z should be used only with single step filters.</p>
<p>The <b>filter</b> parameter defines the name of an existing, user-created UNIX ASCII file whose contents is a matrix defining the way in which the <i>input</i> file will be filtered. The format of this file is described below, under FILTERS.</p>
<p>The <b>repeat</b> parameter defines the number of times the <i>filter</i> is to be applied to the <i>input</i> data.</p> <h3>FILTERS</h3>
<p>The <i>filter</i> file is a normal UNIX ASCII file designed by the user. It has the following format: <br/>
</p>
<pre>     TITLE      TITLE
     MATRIX     n
                  .
     n lines of n values
                  .
     DIVISOR    d
     TYPE        S/P
</pre>
<dl> 
<dt>TITLE </dt> 
<dd>A one-line TITLE for the filter. If a TITLE was not specified on the command line, it can be specified here. This TITLE would be used to construct a TITLE for the resulting raster map layer. It should be a one-line description of the filter.</dd> 
<dt>MATRIX </dt> 
<dd>The matrix (n x n) follows on the next n lines. <i>n</i> must be an odd integer greater than or equal to 3. The matrix itself consists of n rows of n values. The values must be separated from each other by at least 1 blank.</dd> 
<dt>DIVISOR </dt> 
<dd>The filter divisor is <i>d</i>. If not specified, the default is 1. If the divisor is zero (0), then the divisor is dependent on the category values in the neighborhood (see HOW THE FILTER WORKS below).</dd> 
<dt>TYPE </dt> 
<dd>The filter type. <i>S</i> means sequential, while <i>P</i> mean parallel. If not specified, the default is S.</dd>
</dl>
<p>Sequential filtering happens in place. As the filter is applied to the raster map layer, the category values that were changed in neighboring cells affect the resulting category value of the current cell being filtered.</p>
<p>Parallel filtering happens in such a way that the original raster map layer category values are used to produce the new category value.</p>
<p>More than one filter may be specified in the filter file. The additional filter(s) are described just like the first. For example, the following describes two filters:</p> <h3>EXAMPLE FILTER FILE</h3>
<pre>      TITLE     3x3 average, non-null data only, followed by 5x5 average
     MATRIX    3
     1 1 1
     1 1 1
     1 1 1
     DIVISOR   0
     TYPE      P
     MATRIX    5
     1 1 1 1 1
     1 1 1 1 1
     1 1 1 1 1
     1 1 1 1 1
     1 1 1 1 1
     DIVISOR   25
     TYPE      P
</pre> <h3>HOW THE FILTER WORKS</h3>
<p>The filter process produces a new category value for each cell in the input raster map layer by multiplying the category values of the cells in the n x n neighborhood around the center cell by the corresponding matrix value and adding them together. If a divisor is specified, the sum is divided by this divisor. (If a zero divisor was specified, then the divisor is computed for each cell as the sum of the MATRIX values where the corresponding input cell is non-null.)</p>
<p>If more than one filter step is specified, either because the repeat value was greater than one or because the filter file contained more than one matrix, these steps are performed sequentially. This means that first one filter is applied to the entire input raster map layer to produce an intermediate result; then the next filter is applied to the intermediate result to produce another intermediate result; and so on, until the final filter is applied. Then the output cell is written.</p> <h3>PERFORMANCE</h3>
<p>By specifying the number of parallel processes with <b>nprocs</b> option, <i>r.mfilter</i> can run significantly faster, see benchmarks below. <br/> <i>Figure: Benchmark on the left shows execution time for different</i> <i>number of cells for 9x9 matrix, benchmark on the right shows execution time</i> <i>for 16 billion cells for different matrix sizes. (Intel Core i9-10940X CPU @ 3.30GHz x 28) </i></p>
<p>Note that parallelization is implemented only for the parallel filter, not the sequential one. To take advantage of the parallelization, GRASS needs to compiled with OpenMP enabled.</p> <h2>NOTES</h2>
<p>If the resolution of the geographic region does not agree with the resolution of the raster map layer, unintended resampling of the original data may occur. The user should be sure that the geographic region is set properly.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.clump,</i> <i>r.neighbors,</i> <i>r.resamp.filter,</i> <br/> Raster Parallelization with OpenMP </p> <h2>AUTHORS</h2>
<p>Glynn Clements. Based upon r.mfilter, by Michael Shapiro, U.S.Army Construction Engineering Research Laboratory. <br/> Aaron Saw Min Sern (OpenMP support).</p> <h2>SOURCE CODE</h2>
<p>Available at: r.mfilter source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
