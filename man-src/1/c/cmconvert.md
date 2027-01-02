---
title: "cmconvert(1)"
name: "cmconvert"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmconvert/"
description: "cmconvert – convert Infernal covariance model files"
---

<p>cmconvert – convert Infernal covariance model files</p>
 <h2>SYNOPSIS</h2>
<pre><code>cmconvert [options] &lt;cmfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmconvert</b> utility converts an input covariance model file to different Infernal formats.</p>

<p>By default, the input CM file can be any CM file created by Infernal version 1.0 or later; the output CM file is a current Infernal format. Files from versions older than version 1.0 cannot be converted.</p>

<p><i>&lt;cmfile&gt;</i> may be '-' (dash), which means reading this input from <i>stdin</i> rather than a file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.  </dd> 
<dt><b>-a</b></dt> 
<dd>Output profiles in ASCII text format. This is the default.  </dd> 
<dt><b>-b</b></dt> 
<dd>Output profiles in binary format.  </dd> 
<dt><b>-1</b></dt> 
<dd>Output in legacy Infernal1 (Infernal v1.0 through v1.0.2) ASCII text format. Due to important changes between version v1.0.2 and v1.1, any E-value statistic parameters calculated by <b>cmcalibrate</b> in <b>&lt;cmfile&gt;</b> will not be written to the converted output file.  </dd> 
<dt><b>--mlhmm</b></dt> 
<dd>Do not output a CM file. Instead, output one maximum likelihood p7 HMM built from each CM in <b>&lt;cmfile&gt;</b> in HMMER3 ASCII text format. The HMM will have been constructed to be as similar as possible to the CM, without modeling secondary structure. This option could be useful for comparative studies of Infernal and HMMER3.  </dd> 
<dt><b>--fhmm</b></dt> 
<dd>Do not output a CM file. Instead, output the filter p7 HMM for each CM in <b>&lt;cmfile&gt;</b> in HMMER3 ASCII text format.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>infernal(1)</b> for a master man page with a list of all the individual man pages for programs in the Infernal package.</p>

<p>For complete documentation, see the user guide that came with your Infernal distribution (Userguide.pdf); or see the Infernal web page (http://eddylab.org/infernal/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your Infernal source distribution, or see the Infernal web page (http://eddylab.org/infernal/).</p>
 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
