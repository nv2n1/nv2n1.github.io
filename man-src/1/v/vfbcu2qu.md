---
title: "vfbcu2qu(1)"
name: "vfbcu2qu"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfbcu2qu/"
description: "vfbcu2qu – convert a FontLab Studio 5 VFB file from cubic to quadratic curves"
---

<p>vfbcu2qu – convert a FontLab Studio 5 VFB file from cubic to quadratic curves</p> <h2>SYNOPSIS</h2>
<pre><code>vfbcu2qu [options] inputpath [outputpath]</code></pre><h2>DESCRIPTION</h2>
<p><b>vfbcu2qu</b> converts a FontLab Studio 5 VFB file to quadratic curves using the <i>cu2qu</i> library. Multiple masters are converted together, preserving compatibility between the masters.</p>
<p>Unless the <b>-p</b> option is given, the converted file is saved with the suffix <i>.qu.vfb</i> in the same directory as the input file. If the <b>-p</b> option is given, the file is saved with the suffix <i>.vfb</i> in the output folder.</p>
<p>Existing output files are not overwritten unless <b>-fo</b> is specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a help message and exit.</dd> 
<dt><b>-p</b>, <b>--path</b> <b><i>PATH</i></b></dt> 
<dd>Output folder for the converted file.</dd> 
<dt><b>-fo</b>, <b>--force-overwrite</b></dt> 
<dd>Force overwrite of existing output files.</dd> 
<dt><b>-m</b>, <b>--max-err-em</b> <b><i>MAX_ERR_EM</i></b></dt> 
<dd>Maximum allowed error, relative to the font's units per em. The default is 0.001.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>inputpath</i></dt> 
<dd>Input file path (.vfb).</dd> 
<dt><i>outputpath</i></dt> 
<dd>Optional output file path (.vfb).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vfb3ufo</b>(1), <b>vfb2json</b>(1), <b>vfb2tth</b>(1), <b>vfbdiff</b>(1)</p>
