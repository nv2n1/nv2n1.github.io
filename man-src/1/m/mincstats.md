---
title: "mincstats(1)"
name: "mincstats"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincstats/"
description: "mincstats – calculate simple statistics across voxels of a minc file"
---

<p>mincstats – calculate simple statistics across voxels of a minc file</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincstats [&lt;options&gt;] &lt;in1&gt;.mnc</code></pre><h2>DESCRIPTION</h2>
<p><i>Mincstats</i> will calculate simple statistical measures across all voxels of a minc file. Note that these are global statistical measures and not voxel-by-voxel measures (see <i>mincaverage</i> for that). By default all statistics are calculated. If any statistics are requested via a command-line option, then only the requested statistics are printed.</p>
<p>A very useful feature of this program is the ability to restrict the set of voxels included in the statistic calculation, either by restricting the range of included values, or by using a mask file with a restricted range. Multiple ranges for the input file or mask file can be specified. For each range of included volume values, and for each range of mask values, the relevant statistics are printed out (n*m values, where n is the number of volume ranges and m the number of mask ranges). These calculations are done in a single pass through the data, so specifying multiple ranges is much faster than running the program repeatedly. This is quite helpful when calculating many regional averages with a VOI mask volume.</p>
<p>Special mention should be given to histograms and related statistical measures. The default range of the histogram is from the smallest value in the file to the largest. In the not uncommon, but special, case when the number of histogram bins exactly matches the number of possible values in the file (e.g. 256 bins for full-range byte data), the histogram can end up with some odd features when using the default histogram range. This arises from the discretization of the data that are then rebinned into a slightly mismatched histgram. For the example of byte data, the values that should be used are 256 bins and a histogram range that extends half a bin below the smallest value and half a bin above the largest. Use option <b>-discrete_histogram</b> to work this out automatically, or use <b>-integer_histogram</b> to have bins of unit width if the input data are inherently integer (e.g. label data). In general, one should be careful about the rebinning of discretized data to a histogram with a bin size that is close to the level of discretization.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line. The order in which the statistics are printed will be always the same irrespective or the order in which they are requested on the command line</p>
 <h2>General options</h2>
<dl> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite an existing file.</dd> 
<dt><b>-noclobber</b></dt> 
<dd>Don't overwrite an existing file (default).</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print out extra information (more than the default).</dd> 
<dt><b>-quiet</b></dt> 
<dd>Print out only the requested numbers</dd> 
<dt><b>-max_buffer_size_in_kb</b> <i>size</i></dt> 
<dd>Specify the maximum size of the internal buffers (in kbytes). Default is 4 MB.  </dd>
</dl> <h2>Invalid value options</h2>
<dl> 
<dt><b>-ignore_nan</b></dt> 
<dd>Exclude invalid values (outside valid range) from statistic calculations. This is the default.</dd> 
<dt><b>-include_nan</b></dt> 
<dd>Treat invalid values as zeros and include them in statistic calculations.</dd> 
<dt><b>-replace_nan</b> <i>value</i></dt> 
<dd>Replace invalid values with the specified value and include the new value in statistic calculations.  </dd>
</dl> <h2>Volume range options</h2>
<dl> 
<dt><b>-floor</b> <i>min1</i>,<i>min2</i>,...</dt> 
<dd>Comma-separated list of lower bounds for ranges of data to include in statistic calculation.</dd> 
<dt><b>-ceil</b> <i>max1</i>,<i>max2</i>,...</dt> 
<dd>Comma-separated list of upper bounds for ranges of data to include in statistic calculation.</dd> 
<dt><b>-range</b> <i>min1</i>,<i>max1</i>,<i>min2</i>,<i>max2</i>,...</dt> 
<dd>Comma-separated list of lower and upper bounds for ranges of data to include in statistic calculation.</dd> 
<dt><b>-binvalue</b> <i>val1</i>,<i>val2</i>,...</dt> 
<dd>Comma-separated list of integer values to include in statistic calculation. A range of +/- 0.5 is defined around each specified value.</dd> 
<dt><b>-mask</b> <i>filename.mnc</i></dt> 
<dd>Name of file to be used for masking data included in statistic calculation. For this to have any effect, you must specify a mask range with one of the following options.</dd> 
<dt><b>-mask_floor</b> <i>min1</i>,<i>min2</i>,...:</dt> 
<dd>Like <b>-floor</b>, but applied to the mask file.</dd> 
<dt><b>-mask_ceil</b> <i>max1</i>,<i>max2</i>,...</dt> 
<dd>Like <b>-ceil</b>, but applied to the mask file.</dd> 
<dt><b>-mask_range</b> <i>min1</i>,<i>max1</i>,<i>min2</i>,<i>max2</i>,...</dt> 
<dd>Like <b>-range</b>, but applied to the mask file.</dd> 
<dt><b>-mask_binvalue</b> <i>val1</i>,<i>val2</i>,...</dt> 
<dd>Like <b>-binvalue</b>, but applied to the mask file.  </dd>
</dl> <h2>Histogram options</h2>
<dl> 
<dt><b>-histogram</b> <i>filename</i></dt> 
<dd>Specify the name of a file into which the histogram is written. If multiple ranges or mask ranges are specified, then all histograms are written in this file, separated by blank lines. Information describing each histogram is written before it in lines starting with the hash (pound) character. These files can be loaded into gnuplot.</dd> 
<dt><b>-hist_bins</b> <i>number-of-bins</i></dt> 
<dd>Specify the number of bins in the histogram.</dd> 
<dt><b>-bins</b> <i>number-of-bins</i></dt> 
<dd>Synonym for <b>-hist_bins</b>.</dd> 
<dt><b>-hist_floor</b> <i>min</i></dt> 
<dd>Specify lower bound for histogram.</dd> 
<dt><b>-hist_ceil</b> <i>max</i></dt> 
<dd>Specify upper bound for histogram.</dd> 
<dt><b>-hist_range</b> <i>min</i> <i>max</i></dt> 
<dd>Specify a range for the histogram</dd> 
<dt><b>-integer_histogram</b></dt> 
<dd>Create bins of unit width, centred around integer values. This is useful for integer data such as labels. The histogram range is rounded to the nearest integer, then the min is lowered and the max is raised by 0.5. The number of bins is taken as the difference of these two values. Note that 0.01 is added to the minimum and subtracted from the maximum prior to the rounding in order to ensure that a correctly specified range (e.g. [0.5,255.5]) is preserved. If you want to have integer bins that are wider than one, you will have to work out the histogram range and number of bins yourself and not use this option.</dd> 
<dt><b>-discrete_histogram</b></dt> 
<dd>Attempt to match the histogram to the discretization of the input data. This is appropriate for continuous data that are stored in an integer representation and when a bin width close to the discretization is desired. This is similar to <b>-integer_histogram</b>, except that the the histogram range is first converted to voxel values which are rounded and extended by half a bin on either side. This new voxel range is then converted back to real values. The number of bins is taken as the difference in the voxel value range. Note that this does not account for variations in slice-to-slice scaling, so odd histogram effects may still occur. This option is intended to give behaviour similar to that of <i>volume_stats</i>.</dd> 
<dt><b>-int_max_bins</b> <i>number-of-bins</i></dt> 
<dd>Specify the largest histogram that can be automatically sized with the above options. The limit prevents accidental creation of huge histograms. This option replaced the old <b>-max_bins</b> option in MINC 1.1.  </dd>
</dl> <h2>Basic statistics</h2>
<dl> 
<dt><b>-all</b></dt> 
<dd>Compute all statistical measures. This is the default.</dd> 
<dt><b>-none</b></dt> 
<dd>Synonym for <b>-count</b> (for similarity to volume_stats). Note that although this was necessary for <i>volume_stats</i>, it is not needed here, since specifying any of these options automatically turns off <b>-all</b></dd> 
<dt><b>-count</b></dt> 
<dd>Count the number of voxels that are within the range and mask.</dd> 
<dt><b>-percent</b></dt> 
<dd>Print the percentage of voxels within the range and mask</dd> 
<dt><b>-volume</b></dt> 
<dd>Print the volume of the voxels within the range and mask (in mm-cubed).</dd> 
<dt><b>-min</b></dt> 
<dd>Print the minimum value.</dd> 
<dt><b>-max</b></dt> 
<dd>Print the maximum value.</dd> 
<dt><b>-sum</b></dt> 
<dd>Print the sum of all values.</dd> 
<dt><b>-sum2</b></dt> 
<dd>Print the sum of the squares of all values.</dd> 
<dt><b>-mean</b></dt> 
<dd>Print the mean.</dd> 
<dt><b>-variance</b></dt> 
<dd>Print the variance.</dd> 
<dt><b>-stddev</b></dt> 
<dd>Print the standard deviation.</dd> 
<dt><b>-skewness</b></dt> 
<dd>Print the sample skewness (3rd moment) .</dd> 
<dt><b>-kurtosis</b></dt> 
<dd>Print the sample kurtosis (4th moment) .</dd> 
<dt><b>-CoM</b></dt> 
<dd>Print the centre of mass. Both the voxel coordinate and the world coordinates are printed. The voxel coordinates are printed in file order, whilst the world coordinates are printed in x,y,z order.</dd> 
<dt><b>-com</b></dt> 
<dd>Synonym for <b>-CoM</b>.</dd> 
<dt><b>-world_only</b></dt> 
<dd>Print the centre of mass in world coordinates only.  </dd>
</dl> <h2>Histogram statistics</h2>
<p>Note that histogram statistics are derived solely from the histogram counts and bin centres, so results such as the median will not be exactly the same as the true value for all included voxels. For example, the error on the median can be as large as a half bin width. Furthermore, if the histogram range is less than that of included voxels, then the result applies only to voxels included in the histogram.</p>
<dl> 
<dt><b>-hist_count</b></dt> 
<dd>Print number of voxels in histogram. This may be different from the number of included and masked voxels if the histogram range is less than the range of the included data.</dd> 
<dt><b>-hist_percent</b></dt> 
<dd>Print percentage of voxels included in histogram.</dd> 
<dt><b>-median</b></dt> 
<dd>Print the histogram median.</dd> 
<dt><b>-majority</b></dt> 
<dd>Print the bin centre (intensity value) for the bin with the most counts.</dd> 
<dt><b>-biModalT</b></dt> 
<dd>Print the bi-modal threshold separating the volume into two classes The default is to use the otsu method (see options below)</dd> 
<dt><b>-otsu</b></dt> 
<dd>Use the method described in Otsu N, &quot;A Threshold Selection Method from Grey-level Histograms&quot;, IEEE Trans on Systems, Man and Cybernetics. 1979, 9:1; 62-66 to calculate the threshold</dd> 
<dt><b>-kittler</b></dt> 
<dd>Use the Kittler&amp;Illingworth '86 algorithm to calculate the for bimodal threshold. Kittler, J. &amp; Illingworth J., &quot;Minimum error thresholding&quot;, Pattern Recognition, vol 19, pp 41-47, 1986.</dd> 
<dt><b>-kapur</b></dt> 
<dd>Use the Kapur et al. '85 algorithm to calculate the bimodal threshold. Kapur, Sahoo &amp; Wong &quot;A new method for Gray-level picture thresholding using the entropy of the histogram&quot;, Computer Vision, Graphics, and Image Processing, vol 29, pp 273-285, 1985.</dd> 
<dt><b>-simple</b></dt> 
<dd>Use simple mean-of-means algorithm to calculate the bimodal threshold This is more computationally expensive than some of the alternatives, and doesn't seem to do a great job. But it does seem more robust than some of the other methods.</dd> 
<dt><b>-pctT</b></dt> 
<dd>Print the threshold needed for a particular critical percentage of the histogram.</dd> 
<dt><b>-entropy</b></dt> 
<dd>Print the Shannon entropy. <p> <br/> H(x) = - Sum(P(i) * log2(P(i))</p> <p>where P(i) is the bin probability</p>  </dd>
</dl> <h2>Generic options for all commands:</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Andrew Janke</p>
 <h2>COPYRIGHTS</h2>
<p>Program: Copyright © 2000 by Andrew Janke</p>
<p>Man page: Copyright © 2001 by Peter Neelin</p>
