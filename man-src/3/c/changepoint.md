---
title: "changepoint(3)"
name: "changepoint"
section: "3"
letter: "c"
url: "/docs/linux/man/3-changepoint/"
description: "math::changepoint – Change point detection methods"
---

<p>math::changepoint – Change point detection methods</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require TclOO</p><p>package require math::statistics</p><p>package require math::changepoint ?0.2?</p><p>::math::changepoint::cusum-detect data ?args?</p><p>::math::changepoint::cusum-online ?args?</p><p>$cusumObj examine value</p><p>$cusumObj reset</p><p>::math::changepoint::binary-segmentation data ?args?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>math::changepoint</b> package implements a number of well-known methods to determine if a series of data contains a shift in the mean or not. Note that these methods only indicate if a shift in the mean is probably. Due to the stochastic nature of the data that will be analysed, false positives are possible. The CUSUM method is implemented in both an &quot;offline&quot; and an &quot;online&quot; version, so that it can be used either for a complete data series or for detecting changes in data that come in one by one. The implementation has been based on these websites mostly:</p>
<ul> <li><i>https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc323.htm</i></li> <li><i>https://en.wikipedia.org/wiki/CUSUM</i></li>
</ul>
<p>Basically, the deviation of the data from a given target value is accumulated and when the total deviation becomes too large, a change point is reported. A second method, binary segmentation, is implemented only as an &quot;offline&quot; method, as it needs to examine the data series as a whole. In the variant contained here the following ideas have been used:</p>
<ul> <li>The segments in which the data series may be separated shold not be too short, otherwise the ultimate result could be segments of only one data point long. So a minimum length is used.</li> <li>To make the segmentation worthwhile there should be a minimum gain in reducing the cost function (the sum of the squared deviations from the mean for each segment).</li>
</ul>
<p>This may not be in agreement with the descriptions of the method found in various publications, but it is simple to understand and intuitive. One publication that provides more information on the method in general is &quot;Selective review of offline change point detection methods&quot; by Truong et al. <i>https://arxiv.org/abs/1801.00718</i>.</p> <h2>PROCEDURES</h2>
<p>The package defines the following public procedures:</p>
<dl> 
<dt><b>::math::changepoint::cusum-detect</b> <i>data</i> ?args?</dt> 
<dd>Examine a given data series and return the location of the first change (if any)</dd>
</dl> <dl> 
<dt>double <i>data</i></dt> 
<dd>Series of data to be examined</dd> 
<dt>list <i>args</i></dt> 
<dd>Optional list of key-value pairs:</dd>
</dl> <dl> 
<dt><b>-target</b> <i>value</i></dt> 
<dd>The target (or mean) for the time series</dd> 
<dt><b>-tolerance</b> <i>value</i></dt> 
<dd>The tolerated standard deviation</dd> 
<dt><b>-kfactor</b> <i>value</i></dt> 
<dd>The factor by which to multiply the standard deviation (defaults to 0.5, typically between 0.5 and 1.0)</dd> 
<dt><b>-hfactor</b> <i>value</i></dt> 
<dd>The factor determining the limits betweem which the &quot;cusum&quot; statistic is accepted (typicaly 3.0-5.0, default 4.0)</dd>
</dl> <dl> 
<dt><b>::math::changepoint::cusum-online</b> ?args?</dt> 
<dd>Class to examine data passed in against expected properties. At least the keywords <i>-target</i> and <i>-tolerance</i> must be given.</dd>
</dl> <dl> 
<dt>list <i>args</i></dt> 
<dd>List of key-value pairs:</dd>
</dl> <dl> 
<dt><b>-target</b> <i>value</i></dt> 
<dd>The target (or mean) for the time series</dd> 
<dt><b>-tolerance</b> <i>value</i></dt> 
<dd>The tolerated standard deviation</dd> 
<dt><b>-kfactor</b> <i>value</i></dt> 
<dd>The factor by which to multiply the standard deviation (defaults to 0.5, typically between 0.5 and 1.0)</dd> 
<dt><b>-hfactor</b> <i>value</i></dt> 
<dd>The factor determining the limits betweem which the &quot;cusum&quot; statistic is accepted (typicaly 3.0-5.0, default 4.0)</dd>
</dl> <dl> 
<dt><b>$cusumObj</b> examine <i>value</i></dt> 
<dd>Pass a value to the <i>cusum-online</i> object and examine it. If, with this new value, the cumulative sum remains within the bounds, zero (0) is returned, otherwise one (1) is returned.</dd>
</dl> <dl> 
<dt>double <i>value</i></dt> 
<dd>The new value</dd>
</dl> <dl> 
<dt><b>$cusumObj</b> reset</dt> 
<dd>Reset the cumulative sum, so that the examination can start afresh.</dd> 
<dt><b>::math::changepoint::binary-segmentation</b> <i>data</i> ?args?</dt> 
<dd>Apply the binary segmentation method recursively to find change points. Returns a list of indices of potential change points</dd>
</dl> <dl> 
<dt>list <i>data</i></dt> 
<dd>Data to be examined</dd> 
<dt>list <i>args</i></dt> 
<dd>Optional key-value pairs:</dd>
</dl> <dl> 
<dt><b>-minlength</b> <i>number</i></dt> 
<dd>Minimum number of points in each segment (default: 5)</dd> 
<dt><b>-threshold</b> <i>value</i></dt> 
<dd>Factor applied to the standard deviation functioning as a threshold for accepting the change in cost function as an improvement (default: 1.0)</dd>
</dl> <h2>KEYWORDS</h2>
<p>control, statistics</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2020 by Arjen Markus
</pre>
