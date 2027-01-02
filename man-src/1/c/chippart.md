---
title: "chippart(1)"
name: "chippart"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chippart/"
description: "chippart – Partitioning Tool for ChIP-seq data analysis"
---

<p>chippart – Partitioning Tool for ChIP-seq data analysis</p> <h2>SYNOPSIS</h2>
<pre><code>chippart [ options ] -f &lt;feature name&gt; -p &lt;transition penalty&gt; -s &lt;density threshold&gt; [ &lt; ] [ SGA file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>chippart</b> reads a ChIP-seq data file (or from stdin [&lt;]) in SGA format (&lt;SGA file&gt;), and finds signal-enriched regions across the whole file for ChIP-tag positions corresponding to a specific feature &lt;feature name&gt;, or all features.</p>
<p>Launching <b>chippart</b> without any arguments will print the options list, along with their default values.</p>
<p>The &lt;feature&gt; parameter is a name that corresponds to the second field of the SGA file. It might optionally include the strand specification (+|-). If no feature is given then all input tags are processed.</p>
<p>The SGA input file MUST BE sorted by sequence name (or chromosome id), position, and strand. One should check the input SGA file with the following command:</p>
<p>sort -s -c -k1,1 -k3,3n -k4,4 &lt;SGA file&gt;</p>
<p>The output is an SGA-formatted list containing the regions of interest.</p>
<p>The program also generates (to stderr) a statistical report with the following information:</p>
<p> <br/> - Total number of processed sequences, total DNA length, and <br/> total number of fragments; <br/> - Total length of fragments, average fragment length, and <br/> percentage of total DNA length; <br/> - Percentage of total counts, average number of counts, and <br/> number of count per bp (count density).</p>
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
<dt>-p &lt;transition penalty&gt; </dt> 
<dd>It assigns a (negative) score to a transition between signal-enriched and signal-poor regions. This parameter needs to be <b>negative.</b> It therefore controls the fragment length, i.e high penalty -&gt; long fragments. <p>This parameter is mandatory.</p> </dd> 
<dt>-s &lt;density threshold&gt;</dt> 
<dd>A region must have a count density higher than the value specified by the &lt;density threshold&gt; in order to be considered as a <b>signal-enriched</b> DNA stretch. <p>This parameter is mandatory.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>chipcor</b>(1) <b>chipextract</b>(1) <b>chipcenter</b>(1), <b>chippeak</b>(1) <b>chipscore</b>(1)</p>
