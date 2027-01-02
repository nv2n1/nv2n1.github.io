---
title: "chipscore(1)"
name: "chipscore"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chipscore/"
description: "chipcor – Feature Extraction Tool for ChIP-seq data analysis"
---

<p>chipcor – Feature Extraction Tool for ChIP-seq data analysis</p> <h2>SYNOPSIS</h2>
<pre><code>chipscore [ options ] -A &lt;ref feature&gt; -B &lt;tar feature&gt; -b &lt;from&gt; -e &lt;to&gt; [ &lt; ] [ SGA file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>chipscore</b> reads a ChIP-seq data file (or from stdin [&lt;]) in SGA format (&lt;SGA file&gt;), and compares two features, a reference feature (&lt;feature A&gt;) and a target feature (&lt;feature B&gt;), with respect to their relative position. It then extract feature A tags that are enriched in feature B tags according to a given Count Output Threshold or Score (-t).</p>
<p>Launching <b>chipscore</b> without any arguments will print the options list, along with their default values.</p>
<p>The feature specification must have the following format: &lt;feature&gt; = &lt;name&gt; [&lt;+|-&gt;]</p>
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
<dd>A value can be optionally specified as a cut-off for the input tag counts. <p>This parameter is optional. Its default value is 10.</p> </dd> 
<dt>-d</dt> 
<dd>Show debug info. The program performs the sorting order check of the input data file.</dd> 
<dt>-h</dt> 
<dd>Show the usage message.</dd> 
<dt>-o</dt> 
<dd>Oriented strand option. Requiring oriented strand processing means reverting the chromosome axis when the reference feature is on the - strand.</dd> 
<dt>-r</dt> 
<dd>Reverse extraction process. The program extracts sites that are depleted in feature B.</dd> 
<dt>-q</dt> 
<dd>Report feature B tag counts as 'feature_name=&lt;int&gt;'.</dd> 
<dt>-t &lt;thres&gt;</dt> 
<dd>Output threshold or score. The program extracts feature A tags that are enriched in feature B tags according to a given count output threshold. <p>The default value is 0.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>chipcor</b>(1), <b>chipextract</b>(1), <b>chipcenter</b>(1), <b>chippeak</b>(1) <b>chippart</b>(1)</p>
