---
title: "phasefilt.doris(1)"
name: "phasefilt-doris"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phasefilt-doris/"
description: "phasefilt.doris – Filter mph file using Doris"
---

<p>phasefilt.doris – Filter mph file using Doris</p> <h2>DESCRIPTION</h2>
<p>phasefilt.doris v1.1, FMR software, Bert Kampes, (c)2000</p>
<dl> 
<dt>SYNOPSIS:</dt> 

<dd>phasefilt.doris <b>-l</b> numlines [-o .filtered] [-a 0.25] [-e 3]</dd> 
 
<dd>[-b 32] [-m goldstein] [-k kernel | <b>-K</b> file] [--] infile</dd> 
 
<dd>OPTIONS:</dd></dl>
<dl> 
<dt><b>-l</b> numlines</dt> 
<dd>Number of lines in inputfile.</dd> 
<dt><b>-m</b> method</dt> 
<dd>method either: &quot;goldstein&quot;, &quot;spectral&quot;, or &quot;spatialconv&quot;.</dd> 
<dt><b>-o</b> filename</dt> 
<dd>Output file name.</dd> 
<dt><b>-a</b> A</dt> 
<dd>Alpha filter parameter A e{0,1} (Goldstein method).</dd> 
<dt><b>-e</b> E</dt> 
<dd>Use overlap of 2*E pixels, so partially the same complex data are used to estimate the spectrum.</dd> 
<dt><b>-b</b> B</dt> 
<dd>Filter in blocks of size (B,B). Should be power of 2.</dd> 
<dt><b>-k</b> kernel</dt> 
<dd>1D KERNEL, use underscores for space. For example <b>-k</b> 5_1_2_3_4_5</dd> 
<dt><b>-K</b> file</dt> 
<dd>Name of ascii input file containing a 2D kernel for method spatialconv or spectral. 1 header line with: &quot;height&quot;, &quot;width&quot; and &quot;scalefactor&quot;, for example:</dd> 
<dt>3 3 0.111111111111</dt> 
<dd>1 1 1 1 1 1 1 1 1</dd> 
<dt>infile</dt> 
<dd>Name of input file with numlines (complexr4).</dd>
<dd>BUGS:</dd> 
 
<dd>-</dd> 
 
<dd>EXAMPLES:</dd> 
 
<dd>-</dd> 
 
<dd>SEE ALSO:</dd> 
 
<dd>Doris user's manual, e.g. online, at: www.geo.tudelft.nl/doris/</dd></dl>
<p>infile: does not exist</p>
<dl> 
<dt>PROGRAM:</dt> 
<dd>phasefilt.doris <b>--</b> Filter mph file using Doris.</dd>
<dd>SYNOPSIS:</dd> 
 
<dd>phasefilt.doris <b>-l</b> numlines [-o .filtered] [-a 0.25] [-e 3]</dd> 
 
<dd>[-b 32] [-m goldstein] [-k kernel | <b>-K</b> file] [--] infile</dd> 
 
<dd>OPTIONS:</dd></dl>
<dl> 
<dt><b>-l</b> numlines</dt> 
<dd>Number of lines in inputfile.</dd> 
<dt><b>-m</b> method</dt> 
<dd>method either: &quot;goldstein&quot;, &quot;spectral&quot;, or &quot;spatialconv&quot;.</dd> 
<dt><b>-o</b> filename</dt> 
<dd>Output file name.</dd> 
<dt><b>-a</b> A</dt> 
<dd>Alpha filter parameter A e{0,1} (Goldstein method).</dd> 
<dt><b>-e</b> E</dt> 
<dd>Use overlap of 2*E pixels, so partially the same complex data are used to estimate the spectrum.</dd> 
<dt><b>-b</b> B</dt> 
<dd>Filter in blocks of size (B,B). Should be power of 2.</dd> 
<dt><b>-k</b> kernel</dt> 
<dd>1D KERNEL, use underscores for space. For example <b>-k</b> 5_1_2_3_4_5</dd> 
<dt><b>-K</b> file</dt> 
<dd>Name of ascii input file containing a 2D kernel for method spatialconv or spectral. 1 header line with: &quot;height&quot;, &quot;width&quot; and &quot;scalefactor&quot;, for example:</dd> 
<dt>3 3 0.111111111111</dt> 
<dd>1 1 1 1 1 1 1 1 1</dd> 
<dt>infile</dt> 
<dd>Name of input file with numlines (complexr4).</dd>
<dd>BUGS:</dd> 
 
<dd>-</dd> 
 
<dd>EXAMPLES:</dd> 
 
<dd>-</dd> 
 
<dd>SEE ALSO:</dd> 
 
<dd>Doris user's manual, e.g. online, at: www.geo.tudelft.nl/doris/</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>phasefilt.doris</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>phasefilt.doris</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info phasefilt.doris</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
