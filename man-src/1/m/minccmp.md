---
title: "minccmp(1)"
name: "minccmp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-minccmp/"
description: "minccmp – compare one or more minc file using comparator operators"
---

<p>minccmp – compare one or more minc file using comparator operators</p>
 <h2>SYNOPSIS</h2>
<pre><code>minccmp [&lt;options&gt;] &lt;in1.mnc&gt; &lt;in2.mnc&gt; [&lt;inn.mnc&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>minccmp</i> will calculate simple statistical measures between two minc files or more by comparing all subsequent files to the first. The results for each subsequent file are then returned in order. By default all statistics are calculated. If specifitc statistics are requested via a command-line option, then only the requested statistics are printed.</p>
<p>A very useful feature of this program is the ability to restrict the set of voxels included in the statistic calculation, either by restricting the range of included values (-floor, -ceil or -range), or by using a mask file (-mask) with a restricted range.</p>
<p>The comparison statistics available in minccmp are given below. Note that two of these (-xcorr and -zscore) are a very close approximation to what is used in minctracc.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p>
 <h2>General options</h2>
<dl> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite an existing file.</dd> 
<dt><b>-noclobber</b></dt> 
<dd>Don't overwrite an existing file (default).</dd> 
<dt><b>-debug</b></dt> 
<dd>Dump a lot of extra information (for when things go haywire).</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print out extra information (more than the default).</dd> 
<dt><b>-quiet</b></dt> 
<dd>Print out only the requested numbers</dd> 
<dt><b>-max_buffer_size_in_kb</b> <i>size</i></dt> 
<dd>Specify the maximum size of the internal buffers (in kbytes). Default is 4 MB.</dd> 
<dt><b>-check_dimensions</b></dt> 
<dd>Check that all input files have matching sampling in world dimensions (default).</dd> 
<dt><b>-nocheck_dimensions</b></dt> 
<dd>Ignore any differences in world dimensions sampling for input files .  </dd>
</dl> <h2>Volume range options</h2>
<dl> 
<dt><b>-floor</b> <i>min</i></dt> 
<dd>A lower bound for ranges of data to include in statistic calculations.</dd> 
<dt><b>-ceil</b> <i>max</i></dt> 
<dd>An upper bound for ranges of data to include in statistic calculations.</dd> 
<dt><b>-range</b> <i>min</i>,<i>max</i></dt> 
<dd>A lower and upper bound for the ranges of data to include in statistics.</dd> 
<dt><b>-mask</b> <i>filename.mnc</i></dt> 
<dd>Name of file to be used for masking data included in statistic calculations.  </dd>
</dl> <h2>Basic statistics</h2>
<dl> 
<dt><b>-all</b></dt> 
<dd>Compute all statistical measures. This is the default.</dd> 
<dt><b>-ssq</b></dt> 
<dd>Print the Sum Squared Difference between two input files <br/> SSQ = Sum( (A-B)^2 )</dd> 
<dt><b>-rmse</b></dt> 
<dd>Print the Root Mean Squared Error between two input files <br/> RMSE = sqrt( 1/n * Sum((A-B)^2))</dd> 
<dt><b>-xcorr</b></dt> 
<dd>Print the Cross Correlation between two input files <br/> XCORR = Sum((A*B)^2) / (sqrt(Sum(A^2)) * sqrt(Sum(B^2))</dd> 
<dt><b>-zscore</b></dt> 
<dd>Print the z-score difference between two input files <br/> ZSCORE = Sum( |((A - mean(A)) / stdev(A)) - <br/> ((B - mean(B)) / stdev(B))| ) / n  </dd> 
<dt><b>-similarity</b></dt> 
<dd>Calculate the confusion matrix, assuming that the volume values represent a discrete class of possible values. The maximum label value is currently limited to ten (10). Prints the Dice similarity statistic as well as specificity, sensitivity, accuracy, and kappa for each class and for the overall volumes.  </dd>
</dl> <h2>Generic options for all commands:</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Andrew Janke</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 2010 by Andrew Janke</p>
