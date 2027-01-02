---
title: "chippeak(1)"
name: "chippeak"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chippeak/"
description: "chippeak – Locates signal peaks within a set of tags positions produced by a ChIP-Seq experiment"
---

<p>chippeak – Locates signal peaks within a set of tags positions produced by a ChIP-Seq experiment</p> <h2>SYNOPSIS</h2>
<pre><code>chippeak [ options ] [ -f &lt;feature name&gt; ] -t &lt;threshold&gt; -w &lt;window&gt; -v &lt;vicinity&gt; [ &lt; ] [ SGA file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>chippeak</b> reads a ChIP-seq data file (or from stdin [&lt;]) in SGA format (&lt;SGA file&gt;), and detects signal peaks for ChIP-tag positions corresponding to a specific feature &lt;feature name&gt; when given. If no feature is given then all input tags are processed.</p>
<p>Launching <b>chippeak</b> without any arguments will print the options list, along with their default values.</p>
<p>The &lt;feature&gt; parameter is a name that corresponds to the second field of the SGA file. It might optionally include the strand specification (+|-). If no feature is given then all input tags are processed.</p>
<p>The SGA input file MUST BE sorted by sequence name (or chromosome id), position, and strand. One should check the input SGA file with the following command:</p>
<p>sort -s -c -k1,1 -k3,3n -k4,4 &lt;SGA file&gt;</p>
<p>The output is an SGA-formatted list containing signal peak locations.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-c &lt;cut-off&gt;</dt> 
<dd>A value can be specified as a cut-off for the input tag counts. <p>This parameter is optional. Its default value is 1.</p> </dd> 
<dt>-d</dt> 
<dd>Show debug info. The program performs the sorting order check of the input data file.</dd> 
<dt>-f &lt;feature name&gt;</dt> 
<dd>This parameter is used to select all or a sub-set of chIP-seq input tags. The feature name is specified in the second field of the SGA-formatted input file. <p>If no feature name is given, then all features are selected.</p> </dd> 
<dt>-h</dt> 
<dd>Show the usage message.</dd> 
<dt>-o</dt> 
<dd>Oriented strand processing. If this option is selected, peaks are separately detected on plus and minus strands, respectively.</dd> 
<dt>-r</dt> 
<dd>Refine Peak Positions. If this option is selected, a post-processing step is turned on in order to improve peak location. For initially selected peaks, the position is recomputed as the center of gravity of the counts in the regin defined by the &lt;window&gt; parameter.</dd> 
<dt>-t &lt;threshold&gt;</dt> 
<dd>Peak Threshold. Cumulative tag count within a range w should be bigger or equal Threshold t. The default value is 50. <p>This parameter is optional.</p> </dd> 
<dt>-v &lt;vicinity&gt;</dt> 
<dd>It defines the minimal distance (in bp) amongst a group of local maxima (high count values). <p>This parameter is mandatory.</p> </dd> 
<dt>-w &lt;window&gt;</dt> 
<dd>It defines the integration range (in bp) of signal (or tag) counts. <p>This parameter is mandatory.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>chipcor</b>(1) <b>chipextract</b>(1) <b>chipcenter</b>(1), <b>chippart</b>(1) <b>chipscore</b>(1),</p>
