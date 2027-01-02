---
title: "chipcor(1)"
name: "chipcor"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chipcor/"
description: "chipcor – Feature Correlation Tool for ChIP-seq data analysis"
---

<p>chipcor – Feature Correlation Tool for ChIP-seq data analysis</p> <h2>SYNOPSIS</h2>
<pre><code>chipcor [ options ] -A &lt;ref feature&gt; -B &lt;tar feature&gt; -b &lt;from&gt; -e &lt;to&gt; -w &lt;window&gt; [ &lt; ] [ SGA file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>chipcor</b> reads a ChIP-seq data file (or from stdin [&lt;]) in SGA format (&lt;SGA file&gt;), and generates histograms showing the positional relationship of two features, a reference feature (&lt;feature A&gt;) and a target feature (&lt;feature B&gt;) respectively.</p>
<p>Launching <b>chipcor</b> without any arguments will print the options list, along with their default values.</p>
<p>The feature specification must have the following format:</p>
<p>&lt;feature&gt; = &lt;name&gt; [&lt;+|-&gt;]</p>
<p>The strand specification (+|-) being optional.</p>
<p>The &lt;feature&gt; parameter is a name that corresponds to the second field of the SGA file. If no feature is given then all input tags are processed.</p>
<p>The SGA input file MUST BE sorted by sequence name (or chromosome id), position, and strand. One should check the input SGA file with the following command:</p>
<p>sort -s -c -k1,1 -k3,3n -k4,4 &lt;SGA file&gt;</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-A &lt;ref feature&gt;</dt> 
<dd>The feature that is taken as a reference for correlating chIP-seq tag distances. <p>This parameter is mandatory.</p> </dd> 
<dt>-B &lt;tar feature&gt;</dt> 
<dd>Tags corresponding to the target feature are positionally correlated to tags corresponding to the reference feature. <p>This parameter is mandatory.</p> </dd> 
<dt>-b &lt;from&gt;</dt> 
<dd>The relative distance between the two features is analysed within a given range: &lt;from&gt; indicates the beginning.</dd> 
<dt>-e &lt;to&gt;</dt> 
<dd>The relative distance between the two features is analysed within a given range: &lt;to&gt; indicates the end.</dd> 
<dt>-c &lt;cut-off&gt;</dt> 
<dd>A value can be optionally specified as a cut-off for the input tag counts. <p>This parameter is optional. Its default value is 1.</p> </dd> 
<dt>-d</dt> 
<dd>Show debug info. The program performs the sorting order check of the input data file.</dd> 
<dt>-h</dt> 
<dd>Show the usage message.</dd> 
<dt>-w</dt> 
<dd>It indicates the histogram step size (in bp).</dd> 
<dt>-n &lt;norm&gt;</dt> 
<dd>Histogram normalization. <p>norm = 0 - Raw counts - Histogram bin entries display the product between reference and target counts at the corresponding relative distance</p> <p>norm = 1 - Count density - Histograms entries are normalized by the total number of reference counts and the window width. The measurement is therefore a target count density (per length unit and reference count unit)</p> <p>norm = 2 - Global Normalization - Histograms entries are normalized by the total number of reference and target counts and the window width. The curve should approach one for large correlation distances (or weak correlation).</p> <p>The default value is 0.</p> </dd> 
<dt>-o</dt> 
<dd>Oriented strand option. Requiring oriented strand processing means reverting the chromosome axis when the reference feature is on the - strand.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>chipextract</b>(1), <b>chipcenter</b>(1), <b>chippeak</b>(1) <b>chippart</b>(1) <b>chipscore</b>(1)</p>
