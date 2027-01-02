---
title: "chipcenter(1)"
name: "chipcenter"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chipcenter/"
description: "chipcenter – Feature Centering Tool for ChIP-seq data analysis"
---

<p>chipcenter – Feature Centering Tool for ChIP-seq data analysis</p> <h2>SYNOPSIS</h2>
<pre><code>chipcenter [ options ] [ -f &lt;feature name&gt; ] -s &lt;shift&gt; [ &lt; ] [ SGA file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>chipcenter</b> reads a ChIP-seq data file (or from stdin [&lt;]) in SGA format (&lt;SGA file&gt;), and shifts (by &lt;shift&gt;) ChIP-tag positions corresponding to a specific feature (&lt;feature name&gt;) to the estimated center-positions of DNA fragments. If no feature specification is set, the program accepts all oriented lines of the input SGA. Strandless features are ignored. If -r &lt;new feature&gt; is specified, the feature field is replaced with the &lt;new feature&gt; string.</p>
<p>Launching <b>chipcenter</b> without any arguments will print the options list, along with their default values.</p>
<p>The &lt;feature&gt; parameter is a name that corresponds to the second field of the SGA file. It might optionally include the strand specification (+|-). If no feature is given then all input tags are processed.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-c &lt;cut-off&gt;</dt> 
<dd>A value can be specified as a cut-off for the input tag counts. <p>This parameter is optional. Its default value is 1.</p> </dd> 
<dt>-d</dt> 
<dd>Show debug info.</dd> 
<dt>-f &lt;feature name&gt;</dt> 
<dd>This parameter is used to select all or a sub-set of chIP-seq input tags. The feature name is specified in the second field of the SGA-formatted input file. <p>If no feature name is given, then all features are selected.</p> </dd> 
<dt>-h</dt> 
<dd>Show the usage message.  </dd> 
<dt>-r &lt;new feature&gt;</dt> 
<dd>It defines a new feature name for feature replacement.  </dd> 
<dt>-s &lt;shift&gt;</dt> 
<dd>It defines the relative shift (in bp) of observed ChIP-tags to estimated center-positions of DNA fragments. <p>This parameter is mandatory.</p> </dd> 
<dt>-z </dt> 
<dd>Set (output) strand to zero. <p>This parameter is optional.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>chipcor</b>(1), <b>chipextract</b>(1), <b>chippeak</b>(1) <b>chippart</b>(1) <b>chipscore</b>(1),</p>
