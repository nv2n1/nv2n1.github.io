---
title: "aoqplot(1)"
name: "aoqplot"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aoqplot/"
description: "AOQplot – Plot statistics from AOFlagger"
---

<p>AOQplot – Plot statistics from AOFlagger</p> <h2>SYNOPSIS</h2>
<pre><code>aoqplot [&lt;options&gt;] [&lt;observation&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>&lt;observation&gt; can be a measurement set for opening a single observation. To get statistics for a (remote) observation consisting of multiple measurement sets, specify a measurement set specifier instead (generally a .ref, .vds .gvds or .gds file).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Show syntax help.</dd> 
<dt><b>-version</b></dt> 
<dd>Print version info and exit.</dd> 
<dt><b>-save</b> [filename prefix] [statistic name]</dt> 
<dd>Save every plot for the given kind of statistic as a PDF file. This will prevent the GUI from opening. You can repeat this parameter to save multiple kinds at once. A list of allowed names can be retrieved with 'aoquality liststats'. Some common ones are: StandardDeviation, Variance, Mean, RFIPercentage, RFIRatio, Count.</dd>
</dl>
