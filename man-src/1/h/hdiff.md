---
title: "hdiff(1)"
name: "hdiff"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdiff/"
description: "hdiff – compares two HDF files and reports the differences"
---

<p>hdiff – compares two HDF files and reports the differences</p> <h2>SYNOPSIS</h2>
<pre><code>hdiff
[-V] [-b] [-g] [-s] [-d] [-D] [-S] [-v var1[,...]] [-u var1[,...]] [-e count] [-t limit] [-p relative] file1 file2</code></pre><h2>DESCRIPTION</h2>
<p><b>hdiff</b> compares two HDF files and reports the differences.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Display version of the HDF4 library and exit</dd> 
<dt><b>-b</b></dt> 
<dd>Verbose mode</dd> 
<dt><b>-g</b></dt> 
<dd>Compare global attributes only</dd> 
<dt><b>-s</b></dt> 
<dd>Compare SD local attributes only</dd> 
<dt><b>-d</b></dt> 
<dd>Compare SD data only</dd> 
<dt><b>-D</b></dt> 
<dd>Compare Vdata data only</dd> 
<dt><b>-S</b></dt> 
<dd>Print statistics</dd> 
<dt><b>-v</b> <i>var1[,...]</i></dt> 
<dd>Compare SD data on variable(s) <i>var1</i>,... only</dd> 
<dt><b>-u</b> <i>var1[,...]</i></dt> 
<dd>Compare vdata on variable(s) <i>var1</i>,... only</dd> 
<dt><b>-e</b> <i>count</i></dt> 
<dd>Print difference up to count number for each variable</dd> 
<dt><b>-t</b> <i>limit</i></dt> 
<dd>Print difference when it is greater than limit</dd> 
<dt><b>-p</b> <i>relative</i></dt> 
<dd>Print difference when it is greater than a relative limit</dd> 
<dt><i>file1</i></dt> 
<dd>File name of the first HDF file</dd> 
<dt><i>file2</i></dt> 
<dd>File name of the second HDF file</dd>
</dl>
<p>The '<i>count</i>' value must be a positive integer</p>
<p>The '<i>limit</i>' and '<i>relative</i>' values must be positive numbers</p>
<p>The <b>-t</b> compare criteria is |a - b| &gt; limit</p>
<p>The <b>-p</b> compare criteria is |(b-a)/a| &gt; relative</p>
<p>Return codes: 0 (no differences found), 1 (differences found)</p>
