---
title: "readms(1)"
name: "readms"
section: "1"
letter: "r"
url: "/docs/linux/man/1-readms/"
description: "readms – Read one or more MeasurementSets"
---

<p>readms – Read one or more MeasurementSets</p> <h2>SYNOPSIS</h2>
<pre><code>readms parm=value ...</code></pre><h2>Parameters</h2>
<dl> 
<dt><b>nms</b></dt> 
<dd>Number of MeasurementSets to read (0 means 1 MS without suffix; default)</dd> 
<dt><b>msname</b></dt> 
<dd>Name of the MeasurementSet (suffix _p&lt;i&gt; is added if nms&gt;0)</dd> 
<dt><b>data</b></dt> 
<dd>Read DATA column? (default=true)</dd> 
<dt><b>flag</b></dt> 
<dd>Read FLAG column? (default=true)</dd> 
<dt><b>weightspectrum</b></dt> 
<dd>Read WEIGHT_SPECTRUM column? (default=false)</dd> 
<dt><b>fields</b></dt> 
<dd>Fields to read</dd> 
<dt><b>ntime</b></dt> 
<dd>Number of time steps to read (0=all; default)</dd> 
<dt><b>spw</b></dt> 
<dd>Spectral window numbers to read</dd> 
<dt><b>npol</b></dt> 
<dd>Number of polarizations to read (0=all; default)</dd> 
<dt><b>nchan</b></dt> 
<dd>Number of channels to read (0=all; default)</dd> 
<dt><b>baselines</b></dt> 
<dd>Baselines to read (CASA baseline selection)</dd> 
<dt><b>rowwise</b></dt> 
<dd>Read the data row wise (thus a get per row) (default=true)</dd>
</dl>
