---
title: "chipextract(1)"
name: "chipextract"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chipextract/"
description: "chipextract – Feature Correlation and Extraction Tool for ChIP-seq data analysis"
---

<p>chipextract – Feature Correlation and Extraction Tool for ChIP-seq data analysis</p> <h2>SYNOPSIS</h2>
<pre><code>chipextract [ options ] -A &lt;ref feature&gt; -B &lt;tar feature&gt; -b &lt;from&gt; -e &lt;to&gt; -w &lt;window&gt; [ &lt; ] [ SGA file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>chipextract</b> reads a ChIP-seq data file (or from stdin [&lt;]) in SGA format (&lt;SGA file&gt;) containing two features, a reference feature (&lt;feature A&gt;) and a target feature (&lt;feature B&gt;), correlates the genomic tag count distributions for the two features, and for each reference feature, it extracts target feature tags that fall into a distance range ([from,to]) relative to the reference feature.</p>
<p>Launching <b>chipextract</b> without any arguments will print the options list, along with their default values.</p>
<p>The feature specification must have the following format:</p>
<p>&lt;feature&gt; = &lt;name&gt; [&lt;+|-|0[strandless]|a[any]|o[oriented]&gt;]</p>
<p>Accepted strand values are the following: +|-|0[strandless]|a[any]|o[oriented]. If the strand is not specified, it is set to a[any] by default.</p>
<p>The &lt;feature&gt; parameter is a name that corresponds to the second field of the SGA file.</p>
<p>The SGA input file MUST BE sorted by sequence name (or chromosome id), position, and strand. One should check the input SGA file with the following command:</p>
<p>sort -s -c -k1,1 -k3,3n -k4,4 &lt;SGA file&gt;</p>
<p>The output is a table in text format consisting of all reference features (rows) with relative target tag counts in bins of a given size defined by &lt;window&gt; width (columns).</p>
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
<dd>A value can be optionally specified as a cut-off for the target feature counts. <p>This parameter is optional. Its default value is 1.</p> </dd> 
<dt>-d</dt> 
<dd>Show debug info. The program performs the sorting order check of the input data file.</dd> 
<dt>-h</dt> 
<dd>Show the usage message.</dd> 
<dt>-w</dt> 
<dd>It indicates the histogram step size (in bp) or bin.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>chipcor</b>(1), <b>chipcenter</b>(1), <b>chippeak</b>(1) <b>chippart</b>(1) <b>chipscore</b>(1)</p>
