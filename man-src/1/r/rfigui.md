---
title: "rfigui(1)"
name: "rfigui"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rfigui/"
description: "AOFlagger – analyze the time-frequency information in radio astronomical observations"
---

<p>AOFlagger – analyze the time-frequency information in radio astronomical observations</p> <h2>SYNOPSIS</h2>
<pre><code>rfigui [-option1 [-option2 ...]] [measurement set]</code></pre><h2>DESCRIPTION</h2>
<p>The RFIGui is a program to analyze the time-frequency information in radio astronomical observations.</p>
<p>The main window will be opened when no parameters are specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Display AOFlagger version and exit.</dd> 
<dt><b>-save-baseline</b> &lt;filename&gt; &lt;antenna1&gt; &lt;antenna2&gt; &lt;band&gt; &lt;sequence index&gt;</dt> 
<dd>Save the selected baseline to the given filename. The parameter can be specified multiple times to save multiple baselines in one run. When this parameter is specified, the main window will not open and the program will exit after saving the requested baselines.</dd> 
<dt><b>-data-column</b> &lt;columnname&gt;</dt> 
<dd>Open the selected column name.</dd>
</dl>
