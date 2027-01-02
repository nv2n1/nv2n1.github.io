---
title: "Statistics::Descriptive::Full(3)"
name: "statistics-descriptive-full"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-descriptive-full/"
description: "Statistics::Descriptive – Module of basic descriptive statistical functions."
---

<p>Statistics::Descriptive – Module of basic descriptive statistical functions.</p> <h2>VERSION</h2>
<p>version 3.0801</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::Descriptive;
    my $stat = Statistics::Descriptive::Full-&gt;new();
    $stat-&gt;add_data(1,2,3,4);
    my $mean = $stat-&gt;mean();
    my $var = $stat-&gt;variance();
    my $tm = $stat-&gt;trimmed_mean(.25);
    $Statistics::Descriptive::Tolerance = 1e-10;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides basic functions used in descriptive statistics. It has an object oriented design and supports two different types of data storage and calculation objects: sparse and full. With the sparse method, none of the data is stored and only a few statistical measures are available. Using the full method, the entire data set is retained and additional functions are available.</p>
<p>Whenever a division by zero may occur, the denominator is checked to be greater than the value $Statistics::Descriptive::Tolerance, which defaults to 0.0. You may want to change this value to some small positive value such as 1e-24 in order to obtain error messages in case of very small denominators.</p>
<p>Many of the methods (both Sparse and Full) cache values so that subsequent calls with the same arguments are faster.</p> <h2>METHODS</h2> <h3>Sparse Methods</h3>
<dl> 
<dt>$stat = Statistics::Descriptive::Sparse-&gt;<b>new()</b>;</dt> 
<dd>Create a new sparse statistics object.</dd> 
<dt>$stat-&gt;<b>clear()</b>;</dt> 
<dd>Effectively the same as  <pre>  my $class = ref($stat);
  undef $stat;
  $stat = new $class;
    </pre> <p>except more efficient.</p> </dd> 
<dt>$stat-&gt;add_data(1,2,3);</dt> 
<dd>Adds data to the statistics variable. The cached statistical values are updated automatically.</dd> 
<dt>$stat-&gt;<b>count()</b>;</dt> 
<dd>Returns the number of data items.</dd> 
<dt>$stat-&gt;<b>mean()</b>;</dt> 
<dd>Returns the mean of the data.</dd> 
<dt>$stat-&gt;<b>sum()</b>;</dt> 
<dd>Returns the sum of the data.</dd> 
<dt>$stat-&gt;<b>variance()</b>;</dt> 
<dd>Returns the variance of the data. Division by n-1 is used.</dd> 
<dt>$stat-&gt;<b>standard_deviation()</b>;</dt> 
<dd>Returns the standard deviation of the data. Division by n-1 is used.</dd> 
<dt>$stat-&gt;<b>min()</b>;</dt> 
<dd>Returns the minimum value of the data set.</dd> 
<dt>$stat-&gt;<b>mindex()</b>;</dt> 
<dd>Returns the index of the minimum value of the data set.</dd> 
<dt>$stat-&gt;<b>max()</b>;</dt> 
<dd>Returns the maximum value of the data set.</dd> 
<dt>$stat-&gt;<b>maxdex()</b>;</dt> 
<dd>Returns the index of the maximum value of the data set.</dd> 
<dt>$stat-&gt;<b>sample_range()</b>;</dt> 
<dd>Returns the sample range (max - min) of the data set.</dd>
</dl> <h3>Full Methods</h3>
<p>Similar to the Sparse Methods above, any Full Method that is called caches the current result so that it doesn't have to be recalculated. In some cases, several values can be cached at the same time.</p>
<dl> 
<dt>$stat = Statistics::Descriptive::Full-&gt;<b>new()</b>;</dt> 
<dd>Create a new statistics object that inherits from Statistics::Descriptive::Sparse so that it contains all the methods described above.</dd> 
<dt>$stat-&gt;add_data(1,2,4,5);</dt> 
<dd>Adds data to the statistics variable. All of the sparse statistical values are updated and cached. Cached values from Full methods are deleted since they are no longer valid. <p><i>Note: Calling add_data with an empty array will delete all of your</i> <i>Full method cached values! Cached values for the sparse methods are</i> <i>not changed</i></p> </dd> 
<dt>$stat-&gt;add_data_with_samples([{1 =&gt; 10}, {2 =&gt; 20}, {3 =&gt; 30},]);</dt> 
<dd>Add data to the statistics variable and set the number of samples each value has been built with. The data is the key of each element of the input array ref, while the value is the number of samples: [{data1 =&gt; smaples1}, {data2 =&gt; samples2}, ...]. <p><b>NOTE:</b> The number of samples is only used by the smoothing function and is ignored otherwise. It is not equivalent to repeat count. In order to repeat a certain datum more than one time call <b>add_data()</b> like this:</p>  <pre>    my $value = 5;
    my $repeat_count = 10;
    $stat-&gt;add_data(
        [ ($value) x $repeat_count ]
    );
    </pre> </dd> 
<dt>$stat-&gt;<b>get_data()</b>;</dt> 
<dd>Returns a copy of the data array.</dd> 
<dt>$stat-&gt;<b>get_data_without_outliers()</b>;</dt> 
<dd>Returns a copy of the data array without outliers. The number minimum of samples to apply the outlier filtering is $Statistics::Descriptive::Min_samples_number, 4 by default. <p>A function to detect outliers need to be defined (see &quot;set_outlier_filter&quot;), otherwise the function will return an undef value.</p> <p>The filtering will act only on the most extreme value of the data set (i.e.: value with the highest absolute standard deviation from the mean).</p> <p>If there is the need to remove more than one outlier, the filtering need to be re-run for the next most extreme value with the initial outlier removed.</p> <p>This is not always needed since the test (for example Grubb's test) usually can only detect the most exreme value. If there is more than one extreme case in a set, then the standard deviation will be high enough to make neither case an outlier.</p> </dd> 
<dt>$stat-&gt;set_outlier_filter($code_ref);</dt> 
<dd>Set the function to filter out the outlier. <p>$code_ref is the reference to the subroutine implementing the filtering function.</p> <p>Returns &quot;undef&quot; for invalid values of $code_ref (i.e.: not defined or not a code reference), 1 otherwise.</p> </dd>
</dl> <ul> <li>Example #1: Undefined code reference  <pre>    my $stat = Statistics::Descriptive::Full-&gt;new();
    $stat-&gt;add_data(1, 2, 3, 4, 5);
    print $stat-&gt;set_outlier_filter(); # =&gt; undef
    </pre> </li> <li>Example #2: Valid code reference  <pre>    sub outlier_filter { return $_[1] &gt; 1; }
    my $stat = Statistics::Descriptive::Full-&gt;new();
    $stat-&gt;add_data( 1, 1, 1, 100, 1, );
    print $stat-&gt;set_outlier_filter( \&amp;outlier_filter ); # =&gt; 1
    my @filtered_data = $stat-&gt;get_data_without_outliers();
    # @filtered_data is (1, 1, 1, 1)
    </pre> <p>In this example the series is really simple and the outlier filter function as well. For more complex series the outlier filter function might be more complex (see Grubbs' test for outliers).</p> <p>The outlier filter function will receive as first parameter the Statistics::Descriptive::Full object, as second the value of the candidate outlier. Having the object in the function might be useful for complex filters where statistics property are needed (again see Grubbs' test for outlier).</p> </li>
</ul> 
<dl> 
<dt>$stat-&gt;set_smoother({ method =&gt; 'exponential', coeff =&gt; 0, });</dt> 
<dd>Set the method used to smooth the data and the smoothing coefficient. See &quot;Statistics::Smoother&quot; for more details.</dd> 
<dt>$stat-&gt;<b>get_smoothed_data()</b>;</dt> 
<dd>Returns a copy of the smoothed data array. <p>The smoothing method and coefficient need to be defined (see &quot;set_smoother&quot;), otherwise the function will return an undef value.</p> </dd> 
<dt>$stat-&gt;<b>sort_data()</b>;</dt> 
<dd>Sort the stored data and update the mindex and maxdex methods. This method uses perl's internal sort.</dd> 
<dt>$stat-&gt;<b>presorted</b>(1);</dt> 
 
<dt>$stat-&gt;<b>presorted()</b>;</dt> 
<dd>If called with a non-zero argument, this method sets a flag that says the data is already sorted and need not be sorted again. Since some of the methods in this class require sorted data, this saves some time. If you supply sorted data to the object, call this method to prevent the data from being sorted again. The flag is cleared whenever add_data is called. Calling the method without an argument returns the value of the flag.</dd> 
<dt>$stat-&gt;<b>skewness()</b>;</dt> 
<dd>Returns the skewness of the data. A value of zero is no skew, negative is a left skewed tail, positive is a right skewed tail. This is consistent with Excel.</dd> 
<dt>$stat-&gt;<b>kurtosis()</b>;</dt> 
<dd>Returns the kurtosis of the data. Positive is peaked, negative is flattened.</dd> 
<dt>$x = $stat-&gt;percentile(25);</dt> 
 
<dt>($x, $index) = $stat-&gt;percentile(25);</dt> 
<dd>Sorts the data and returns the value that corresponds to the percentile as defined in RFC2330:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>For example, given the 6 measurements: <p>-2, 7, 7, 4, 18, -5</p> <p>Then F(-8) = 0, F(-5) = 1/6, F(-5.0001) = 0, F(-4.999) = 1/6, F(7) = 5/6, F(18) = 1, F(239) = 1.</p> <p>Note that we can recover the different measured values and how many times each occurred from F(x) -- no information regarding the range in values is lost. Summarizing measurements using histograms, on the other hand, in general loses information about the different values observed, so the EDF is preferred.</p> <p>Using either the EDF or a histogram, however, we do lose information regarding the order in which the values were observed. Whether this loss is potentially significant will depend on the metric being measured.</p> <p>We will use the term &quot;percentile&quot; to refer to the smallest value of x for which F(x) &gt;= a given percentage. So the 50th percentile of the example above is 4, since F(4) = 3/6 = 50%; the 25th percentile is -2, since F(-5) = 1/6 &lt; 25%, and F(-2) = 2/6 &gt;= 25%; the 100th percentile is 18; and the 0th percentile is -infinity, as is the 15th percentile, which for ease of handling and backward compatibility is returned as <b>undef()</b> by the function.</p> <p>Care must be taken when using percentiles to summarize a sample, because they can lend an unwarranted appearance of more precision than is really available. Any such summary must include the sample size N, because any percentile difference finer than 1/N is below the resolution of the sample.</p> </dd>
</dl> <p>(Taken from: <i>RFC2330 - Framework for IP Performance Metrics</i>, Section 11.3. Defining Statistical Distributions. RFC2330 is available from: &lt;http://www.ietf.org/rfc/rfc2330.txt&gt; .)</p>
<p>If the percentile method is called in a list context then it will also return the index of the percentile.</p> <dl> 
<dt>$x = $stat-&gt;quantile($Type);</dt> 
<dd>Sorts the data and returns estimates of underlying distribution quantiles based on one or two order statistics from the supplied elements. <p>This method use the same algorithm as Excel and R language (quantile <b>type 7</b>).</p> <p>The generic function quantile produces sample quantiles corresponding to the given probabilities.</p> <p><b></b><b>$Type</b><b></b> is an integer value between 0 to 4 :</p>  <pre>  0 =&gt; zero quartile (Q0) : minimal value
  1 =&gt; first quartile (Q1) : lower quartile = lowest cut off (25%) of data = 25th percentile
  2 =&gt; second quartile (Q2) : median = it cuts data set in half = 50th percentile
  3 =&gt; third quartile (Q3) : upper quartile = highest cut off (25%) of data, or lowest 75% = 75th percentile
  4 =&gt; fourth quartile (Q4) : maximal value
    </pre> <p>Example :</p>  <pre>  my @data = (1..10);
  my $stat = Statistics::Descriptive::Full-&gt;new();
  $stat-&gt;add_data(@data);
  print $stat-&gt;quantile(0); # =&gt; 1
  print $stat-&gt;quantile(1); # =&gt; 3.25
  print $stat-&gt;quantile(2); # =&gt; 5.5
  print $stat-&gt;quantile(3); # =&gt; 7.75
  print $stat-&gt;quantile(4); # =&gt; 10
    </pre> </dd> 
<dt>$stat-&gt;<b>median()</b>;</dt> 
<dd>Sorts the data and returns the median value of the data.</dd> 
<dt>$stat-&gt;<b>harmonic_mean()</b>;</dt> 
<dd>Returns the harmonic mean of the data. Since the mean is undefined if any of the data are zero or if the sum of the reciprocals is zero, it will return undef for both of those cases.</dd> 
<dt>$stat-&gt;<b>geometric_mean()</b>;</dt> 
<dd>Returns the geometric mean of the data.</dd> 
<dt>my $mode = $stat-&gt;<b>mode()</b>;</dt> 
<dd>Returns the mode of the data. The mode is the most commonly occurring datum. See &lt;http://en.wikipedia.org/wiki/Mode_%28statistics%29&gt; . If all values occur only once, then <b>mode()</b> will return undef.</dd> 
<dt>$stat-&gt;trimmed_mean(ltrim[,utrim]);</dt> 
<dd>&quot;trimmed_mean(ltrim)&quot; returns the mean with a fraction &quot;ltrim&quot; of entries at each end dropped. &quot;trimmed_mean(ltrim,utrim)&quot; returns the mean after a fraction &quot;ltrim&quot; has been removed from the lower end of the data and a fraction &quot;utrim&quot; has been removed from the upper end of the data. This method sorts the data before beginning to analyze it. <p>All calls to <b>trimmed_mean()</b> are cached so that they don't have to be calculated a second time.</p> </dd> 
<dt>$stat-&gt;frequency_distribution_ref($partitions);</dt> 
 
<dt>$stat-&gt;frequency_distribution_ref(\@bins);</dt> 
 
<dt>$stat-&gt;<b>frequency_distribution_ref()</b>;</dt> 
<dd>&quot;frequency_distribution_ref($partitions)&quot; slices the data into $partition sets (where $partition is greater than 1) and counts the number of items that fall into each partition. It returns a reference to a hash where the keys are the numerical values of the partitions used. The minimum value of the data set is not a key and the maximum value of the data set is always a key. The number of entries for a particular partition key are the number of items which are greater than the previous partition key and less then or equal to the current partition key. As an example,  <pre>   $stat-&gt;add_data(1,1.5,2,2.5,3,3.5,4);
   $f = $stat-&gt;frequency_distribution_ref(2);
   for (sort {$a &lt;=&gt; $b} keys %$f) {
      print &quot;key = $_, count = $f-&gt;{$_}\n&quot;;
   }
    </pre> <p>prints</p>  <pre>   key = 2.5, count = 4
   key = 4, count = 3
    </pre> <p>since there are four items less than or equal to 2.5, and 3 items greater than 2.5 and less than 4.</p> <p>&quot;frequency_distribution_refs(\@bins)&quot; provides the bins that are to be used for the distribution. This allows for non-uniform distributions as well as trimmed or sample distributions to be found. @bins must be monotonic and contain at least one element. Note that unless the set of bins contains the range that the total counts returned will be less than the sample size.</p> <p>Calling &quot;frequency_distribution_ref()&quot; with no arguments returns the last distribution calculated, if such exists.</p> </dd> 
<dt>my %hash = $stat-&gt;frequency_distribution($partitions);</dt> 
 
<dt>my %hash = $stat-&gt;frequency_distribution(\@bins);</dt> 
 
<dt>my %hash = $stat-&gt;<b>frequency_distribution()</b>;</dt> 
<dd>Same as &quot;frequency_distribution_ref()&quot; except that returns the hash clobbered into the return list. Kept for compatibility reasons with previous versions of Statistics::Descriptive and using it is discouraged.</dd> 
<dt>$stat-&gt;<b>median_absolute_deviation()</b></dt> 
<dd>The median absolute deviation.</dd> 
<dt>$stat-&gt;<b>summary()</b></dt> 
<dd>Returns a textual summary of the distribution - min, max, median, mean and quantiles. <p>(New in version 3.0700 .)</p> </dd> 
<dt>$stat-&gt;<b>least_squares_fit()</b>;</dt> 
 
<dt>$stat-&gt;least_squares_fit(@x);</dt> 
<dd>&quot;least_squares_fit()&quot; performs a least squares fit on the data, assuming a domain of @x or a default of 1..$stat-&gt;<b>count()</b>. It returns an array of four elements &quot;($q, $m, $r, $rms)&quot; where</dd>
</dl> <dl> 
<dt>&quot;$q and $m&quot;</dt> 
<dd>satisfy the equation C($y = $m*$x + $q).</dd> 
<dt>$r</dt> 
<dd>is the Pearson linear correlation cofficient.</dd> 
<dt>$rms</dt> 
<dd>is the root-mean-square error.</dd>
</dl> <p>If case of error or division by zero, the empty list is returned.</p>
<p>The array that is returned can be &quot;coerced&quot; into a hash structure by doing the following:</p>

<pre>  my %hash = ();
  @hash{'q', 'm', 'r', 'err'} = $stat-&gt;least_squares_fit();
</pre>
<p>Because calling &quot;least_squares_fit()&quot; with no arguments defaults to using the current range, there is no caching of the results.</p> <h2>REPORTING ERRORS</h2>
<p>I read my email frequently, but since adopting this module I've added 2 children and 1 dog to my family, so please be patient about my response times. When reporting errors, please include the following to help me out:</p>
<ul> <li>Your version of perl. This can be obtained by typing perl &quot;-v&quot; at the command line.</li> <li>Which version of Statistics::Descriptive you're using. As you can see below, I do make mistakes. Unfortunately for me, right now there are thousands of CD's with the version of this module with the bugs in it. Fortunately for you, I'm a very patient module maintainer.</li> <li>Details about what the error is. Try to narrow down the scope of the problem and send me code that I can run to verify and track it down.</li>
</ul> <h2>AUTHOR</h2>
<p>Current maintainer:</p>
<p>Shlomi Fish, &lt;http://www.shlomifish.org/&gt; , &quot;shlomif@cpan.org&quot;</p>
<p>Previously:</p>
<p>Colin Kuskie</p>
<p>My email address can be found at http://www.perl.com under Who's Who or at: https://metacpan.org/author/COLINK .</p> <h2>CONTRIBUTORS</h2>
<p>Fabio Ponciroli &amp; Adzuna Ltd. team (outliers handling)</p> <h2>REFERENCES</h2>
<p>RFC2330, Framework for IP Performance Metrics</p>
<p>The Art of Computer Programming, Volume 2, Donald Knuth.</p>
<p>Handbook of Mathematica Functions, Milton Abramowitz and Irene Stegun.</p>
<p>Probability and Statistics for Engineering and the Sciences, Jay Devore.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997,1998 Colin Kuskie. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Copyright (c) 1998 Andrea Spinelli. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Copyright (c) 1994,1995 Jason Kastner. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/Statistics-Descriptive&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Statistics-Descriptive&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Statistics-Descriptive&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/S/Statistics-Descriptive&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Statistics-Descriptive&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Statistics::Descriptive&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-statistics-descriptive at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Statistics-Descriptive&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/perl-Statistics-Descriptive&gt;</p>

<pre>  git clone git://github.com/shlomif/perl-Statistics-Descriptive.git
</pre> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/perl-Statistics-Descriptive/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1997 by Jason Kastner, Andrea Spinelli, Colin Kuskie, and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
