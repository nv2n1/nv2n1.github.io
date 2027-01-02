---
title: "Math::GSL::Histogram2D(3)"
name: "math-gsl-histogram2d"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-histogram2d/"
description: "Math::GSL::Histogram2D – Create and manipulate histograms of data in 2 dimensions"
---

<p>Math::GSL::Histogram2D – Create and manipulate histograms of data in 2 dimensions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::Histogram2D qw/:all/;
    # raw interface
    my $H = gsl_histogram2d_alloc(100, 100);
    gsl_histogram2d_set_ranges_uniform($H,0,101, 0, 101);
    gsl_histogram2d_increment($H, -50, -12);  # ignored
    gsl_histogram2d_increment($H, 70 );
    gsl_histogram2d_increment($H, 85.2 );
    my $G          = gsl_histogram2d_clone($H);
    my $value      = gsl_histogram2d_get($G, 70, 33);
    my ($max,$min) = (gsl_histogram2d_min_val($H), gsl_histogram2d_max_val($H) );
    my $sum        = gsl_histogram2d_sum($H);</code></pre><h2>DESCRIPTION</h2>
<p>This subsystem allows the creation and manipulation of 2D histograms. Currently, only a raw interface exists.</p>
<dl> 
<dt>&quot;gsl_histogram2d_alloc($nx, $ny)&quot; - This function allocates memory for a two-dimensional histogram with $nx bins in the x direction and $ny bins in the y direction. The function returns a pointer to a newly created gsl_histogram2d struct. If insufficient memory is available a null pointer is returned and the error handler is invoked with an error code of $GSL_ENOMEM. The bins and ranges must be initialized with one of the functions below before the histogram is ready for use.</dt> 
 
<dt>&quot;gsl_histogram2d_calloc &quot;</dt> 
 
<dt>&quot;gsl_histogram2d_calloc_uniform &quot;</dt> 
 
<dt>gsl_histogram2d_free($h) - This function frees the 2D histogram h and all of the memory associated with it.</dt> 
 
<dt>&quot;gsl_histogram2d_increment($h, $xmin, $xmax, $ymin, $ymax)&quot; - This function sets the ranges of the existing histogram $h to cover the ranges $xmin to $xmax and $ymin to $ymax uniformly. The values of the histogram bins are reset to zero.</dt> 
 
<dt>&quot;gsl_histogram2d_accumulate($h, $x, $y, $weight)&quot; - This function is similar to gsl_histogram2d_increment but increases the value of the appropriate bin in the histogram $h by the floating-point number $weight.</dt> 
 
<dt>&quot;gsl_histogram2d_find($h, $x, $y)&quot; - This function finds indices i and j to the to the bin which covers the coordinates ($x,$y). The bin is located using a binary search. The search includes an optimization for histograms with uniform ranges, and will return the correct bin immediately in this case. If ($x,$y) is found then the function return GSL_SUCCESS, i and j in this order. If ($x,$y) lies outside the valid range of the histogram then the function returns $GSL_EDOM and the error handler is invoked.</dt> 
 
<dt>&quot;gsl_histogram2d_get($h, $i, $j)&quot; - This function returns the contents of the ($i,$j)-th bin of the histogram $h. If ($i,$j) lies outside the valid range of indices for the histogram then the error handler is called with an error code of $GSL_EDOM and the function returns 0.</dt> 
 
<dt>&quot;gsl_histogram2d_get_xrange($h, $i)&quot; - This functions finds the upper and lower range limits of the $i-th in the x direction of the histogram $h. The range limits are stored in returned after 0 or 1 in this order : xlower and xupper. The lower limits are inclusive (i.e. events with these coordinates are included in the bin) and the upper limits are exclusive (i.e. events with the value of the upper limit are not included and fall in the neighboring higher bin, if it exists). The functions returns 0 has first value to indicate success. If $i lies outside the valid range of indices for the histogram then the error handler is called with an error code of GSL_EDOM.</dt> 
 
<dt>&quot;gsl_histogram2d_get_yrange($h, $j)&quot; - This functions finds the upper and lower range limits of the $j-th in the y direction of the histogram $h. The range limits are stored in returned after 0 or 1 in this order : ylower and yupper. The lower limits are inclusive (i.e. events with these coordinates are included in the bin) and the upper limits are exclusive (i.e. events with the value of the upper limit are not included and fall in the neighboring higher bin, if it exists). The functions returns 0 has first value to indicate success. If $j lies outside the valid range of indices for the histogram then the error handler is called with an error code of GSL_EDOM.</dt> 
 
<dt>gsl_histogram2d_xmax($h) - This functions returns the maximum upper range limit for the x direction of the histogram $h.</dt> 
 
<dt>gsl_histogram2d_xmin($h) - This functions returns the minimum lower range limit for the x direction of the histogram $h.</dt> 
 
<dt>gsl_histogram2d_nx($h) - This functions the number of bins for the x direction.</dt> 
 
<dt>gsl_histogram2d_ymax($h) - This functions returns the maximum upper range limit for the y direction of the histogram $h.</dt> 
 
<dt>gsl_histogram2d_ymin($h) - This functions returns the minimum lower range limit for the y direction of the histogram $h.</dt> 
 
<dt>gsl_histogram2d_ny($h) - This functions the number of bins for the y direction.</dt> 
 
<dt>gsl_histogram2d_reset($h) - This function resets all the bins of the histogram $h to zero.</dt> 
 
<dt>&quot;gsl_histogram2d_calloc_range &quot;</dt> 
 
<dt>&quot;gsl_histogram2d_set_ranges($h, $xrange, $xsize, $yrange, $ysize)&quot; - This function sets the ranges of the existing histogram $h using the arrays $xrange and $yrange of size $xsize and $ysize respectively. The values of the histogram bins are reset to zero.</dt> 
 
<dt>&quot;gsl_histogram2d_set_ranges_uniform($h, $xmin, $xmax, $ymin, $ymax)&quot; - This function sets the ranges of the existing histogram $h to cover the ranges $xmin to $xmax and $ymin to $ymax uniformly. The values of the histogram bins are reset to zero.</dt> 
 
<dt>&quot;gsl_histogram2d_memcpy($dest, $src)&quot; - This function copies the histogram $src into the pre-existing histogram $dest, making $dest into an exact copy of $src. The two histograms must be of the same size.</dt> 
 
<dt>gsl_histogram2d_clone($src)</dt> 
<dd>This function returns a pointer to a newly created Math::GSL::Histogram2D::gsl_histogram2d which is an exact copy of the histogram $src. NOTE: Ranges must be set with a function like &quot;gsl_histogram2d_set_ranges_uniform&quot; or this function will return undef.</dd> 
<dt>gsl_histogram2d_max_val($h) - This function returns the maximum value contained in the histogram bins.</dt> 
 
<dt>gsl_histogram2d_max_bin($h) - This function finds the indices of the bin containing the maximum value in the histogram $h and returns the result in this order : 0 if the operation succeeded, 1 otherwise, i and j. In the case where several bins contain the same maximum value the first bin found is returned.</dt> 
 
<dt>gsl_histogram2d_min_val($h) - This function returns the minimum value contained in the histogram bins.</dt> 
 
<dt>gsl_histogram2d_min_bin($h) - This function finds the indices of the bin containing the minimum value in the histogram $h and returns the result in this order : 0 if the operation succeeded, 1 otherwise, i and j. In the case where several bins contain the same minimum value the first bin found is returned.</dt> 
 
<dt>gsl_histogram2d_xmean($h) - This function returns the mean of the histogrammed x variable, where the histogram is regarded as a probability distribution. Negative bin values are ignored for the purposes of this calculation.</dt> 
 
<dt>gsl_histogram2d_ymean($h) - This function returns the mean of the histogrammed y variable, where the histogram is regarded as a probability distribution. Negative bin values are ignored for the purposes of this calculation.</dt> 
 
<dt>gsl_histogram2d_xsigma($h) - This function returns the standard deviation of the histogrammed x variable, where the histogram is regarded as a probability distribution. Negative bin values are ignored for the purposes of this calculation.</dt> 
 
<dt>gsl_histogram2d_ysigma($h) - This function returns the standard deviation of the histogrammed y variable, where the histogram is regarded as a probability distribution. Negative bin values are ignored for the purposes of this calculation.</dt> 
 
<dt>gsl_histogram2d_cov($h) - This function returns the covariance of the histogrammed x and y variables, where the histogram is regarded as a probability distribution. Negative bin values are ignored for the purposes of this calculation.</dt> 
 
<dt>gsl_histogram2d_sum($h) - This function returns the sum of all bin values. Negative bin values are included in the sum.</dt> 
 
<dt>&quot;gsl_histogram2d_equal_bins_p($h1, $h2)&quot; - This function returns 1 if all the individual bin ranges of the two histograms are identical, and 0 otherwise.</dt> 
 
<dt>&quot;gsl_histogram2d_add($h1, $h2)&quot; - This function adds the contents of the bins in histogram $h2 to the corresponding bins of histogram $h1, i.e. h'_1(i,j) = h_1(i,j) + h_2(i,j). The two histograms must have identical bin ranges.</dt> 
 
<dt>&quot;gsl_histogram2d_sub($h1, $h2)&quot; - This function subtracts the contents of the bins in histogram $h2 from the corresponding bins of histogram $h1, i.e. h'_1(i,j) = h_1(i,j) - h_2(i,j). The two histograms must have identical bin ranges.</dt> 
 
<dt>&quot;gsl_histogram2d_mul($h1, $h2)&quot; - This function multiplies the contents of the bins of histogram $h1 by the contents of the corresponding bins in histogram $h2, i.e. h'_1(i,j) = h_1(i,j) * h_2(i,j). The two histograms must have identical bin ranges.</dt> 
 
<dt>&quot;gsl_histogram2d_div($h1, $h2)&quot; - This function divides the contents of the bins of histogram $h1 by the contents of the corresponding bins in histogram $h2, i.e. h'_1(i,j) = h_1(i,j) / h_2(i,j). The two histograms must have identical bin ranges.</dt> 
 
<dt>&quot;gsl_histogram2d_scale($h, $scale)&quot; - This function multiplies the contents of the bins of histogram $h by the constant scale, i.e. h'_1(i,j) = h_1(i,j) $scale.</dt> 
 
<dt>&quot;gsl_histogram2d_shift($h, $offset)&quot; - This function shifts the contents of the bins of histogram $h by the constant offset, i.e. h'_1(i,j) = h_1(i,j) + $offset.</dt> 
 
<dt>&quot;gsl_histogram2d_fwrite($stream $h)&quot; - This function writes the ranges and bins of the histogram $h to the stream $stream (opened with the gsl_fopen function from the Math::GSL module) in binary format. The return value is 0 for success and $GSL_EFAILED if there was a problem writing to the file. Since the data is written in the native binary format it may not be portable between different architectures.</dt> 
 
<dt>&quot;gsl_histogram2d_fread($stream $h)&quot; - This function reads into the histogram $h from the stream $stream (opened with the gsl_fopen function from the Math::GSL module) in binary format. The histogram $h must be preallocated with the correct size since the function uses the number of x and y bins in $h to determine how many bytes to read. The return value is 0 for success and $GSL_EFAILED if there was a problem reading from the file. The data is assumed to have been written in the native binary format on the same architecture.</dt> 
 
<dt>&quot;gsl_histogram2d_fprintf($stream, $h, $range_format, $bin_format)&quot; - This function writes the ranges and bins of the histogram $h line-by-line to the stream $stream (opened with the gsl_fopen function from the Math::GSL module) using the format specifiers $range_format and $bin_format. These should be one of the %g, %e or %f formats for floating point numbers. The function returns 0 for success and $GSL_EFAILED if there was a problem writing to the file. The histogram output is formatted in five columns, and the columns are separated by spaces, like this,</dt> 

</dl> <dl> 
<dt>xrange[0] xrange[1] yrange[0] yrange[1] bin(0,0)</dt> 
 
<dt>xrange[0] xrange[1] yrange[1] yrange[2] bin(0,1)</dt> 
 
<dt>xrange[0] xrange[1] yrange[2] yrange[3] bin(0,2)</dt> 
 
<dt>....</dt> 
 
<dt>xrange[0] xrange[1] yrange[ny-1] yrange[ny] bin(0,ny-1)</dt> 
 
<dt>xrange[1] xrange[2] yrange[0] yrange[1] bin(1,0)</dt> 
 
<dt>xrange[1] xrange[2] yrange[1] yrange[2] bin(1,1)</dt> 
 
<dt>xrange[1] xrange[2] yrange[1] yrange[2] bin(1,2)</dt> 
 
<dt>....</dt> 
 
<dt>xrange[1] xrange[2] yrange[ny-1] yrange[ny] bin(1,ny-1)</dt> 
 
<dt>....</dt> 
 
<dt>xrange[nx-1] xrange[nx] yrange[0] yrange[1] bin(nx-1,0)</dt> 
 
<dt>xrange[nx-1] xrange[nx] yrange[1] yrange[2] bin(nx-1,1)</dt> 
 
<dt>xrange[nx-1] xrange[nx] yrange[1] yrange[2] bin(nx-1,2)</dt> 
 
<dt>....</dt> 
 
<dt>xrange[nx-1] xrange[nx] yrange[ny-1] yrange[ny] bin(nx-1,ny-1)</dt> 

</dl> <p>Each line contains the lower and upper limits of the bin and the contents of the bin. Since the upper limits of the each bin are the lower limits of the neighboring bins there is duplication of these values but this allows the histogram to be manipulated with line-oriented tools.</p> <dl> 
<dt>&quot;gsl_histogram2d_fscanf($stream, $h)&quot;</dt> 
<dd>This function reads formatted data from the stream $stream (opened with the gsl_fopen function from the Math::GSL module) into the histogram $h. The data is assumed to be in the five-column format used by gsl_histogram2d_fprintf. The histogram $h must be preallocated with the correct lengths since the function uses the sizes of $h to determine how many numbers to read. The function returns 0 for success and $GSL_EFAILED if there was a problem reading from the file.</dd> 
<dt>&quot;gsl_histogram2d_pdf_alloc($nx, $ny)&quot;</dt> 
<dd>This function allocates memory for a two-dimensional probability distribution of size $nx-by-$ny and returns a pointer to a newly initialized gsl_histogram2d_pdf struct. If insufficient memory is available a null pointer is returned and the error handler is invoked with an error code of $GSL_ENOMEM.</dd> 
<dt>&quot;gsl_histogram2d_pdf_init($p, $h)&quot;</dt> 
<dd>This function initializes the two-dimensional probability distribution calculated $p from the histogram $h. If any of the bins of $h are negative then the error handler is invoked with an error code of GSL_EDOM because a probability distribution cannot contain negative values.</dd> 
<dt>gsl_histogram2d_pdf_free($p)</dt> 
<dd>This function frees the two-dimensional probability distribution function $p and all of the memory associated with it.</dd> 
<dt>&quot;gsl_histogram2d_pdf_sample($p, $r1, $r2)&quot;</dt> 
<dd>This function uses two uniform random numbers between zero and one, $r1 and $r2, to compute a single random sample from the two-dimensional probability distribution p. The function returns 0 if the operation succeeded, 1 otherwise followed by the x and y values of the sample.</dd>
</dl> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
