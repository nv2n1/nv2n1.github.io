---
title: "pfstmo_durand02(1)"
name: "pfstmo_durand02"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfstmo_durand02/"
description: "pfstmo_durand02 – Fast bilateral filtering for the display of HDR images"
---

<p>pfstmo_durand02 – Fast bilateral filtering for the display of HDR images</p> <h2>SYNOPSIS</h2>
<pre><code>pfstmo_durand02 [--sigma-s &lt;val&gt;] [--sigma-r &lt;val&gt;] [--base-contrast &lt;val&gt;] [--quiet] [--verbose] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>This command implements a tone mapping operator as described in:</p>
<dl> 
 
<dd>F. Durand and J. Dorsey.</dd> 
 
<dd>Fast Bilateral Filtering for the Display of High-Dynamic-Range Images.</dd> 
 
<dd>In: In ACM Transactions on Graphics, 2002.</dd>
</dl>
<p>According to paper, results of this TMO require gamma correction.</p>
<p>Unless <b>-g</b> option is specified, this operator also employs color correction mechanism from:</p>
<dl> 
 
<dd>Radoslaw Mantiuk, Rafal Mantiuk, Anna Tomaszewska, Wolfgang Heidrich.</dd> 
 
<dd>Color Correction for Tone Mapping.</dd> 
 
<dd>In: Computer Graphics Forum (Proc. of EUROGRAPHICS'09), 28(2), 2009.</dd> 
 
<dd>http://zgk.wi.ps.pl/color_correction/</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--sigma-s</b> &lt;val&gt;, <b>-s</b> &lt;val&gt;</dt> 
<dd>Sigma value for spatial kernel. Default value: 40</dd> 
<dt><b>--sigma-r</b> &lt;val&gt;, <b>-r</b>&lt;val&gt;</dt> 
<dd>Sigma value for range kernel. Default value: 0.4</dd> 
<dt><b>--base-contrast</b> &lt;val&gt;, <b>-c</b> &lt;val&gt;</dt> 
<dd>Contrast of the base layer. Default value is 5.0f. Lower value causes higher contrast compression and results in darker picture - can help if after tone mapping too many pixels remain saturated.</dd>
<dd>Increasing this value will results in brighter and more 'dynamic' picture.</dd></dl>
<dl> 
<dt><b>--original</b>, <b>-g</b></dt> 
<dd>Use original algorithm as described in the paper with no extensions. For this operator the switch will disable color correction.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print additional information during program execution.</dd> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>Do not display progress report.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Print list of commandline options.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfstmo_durand02 | pfsgamma -g 2.2 | pfsout memorial.png</dt> 
<dd>Tone map image and save it in png format.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsgamma</b>(1) <b>pfsin</b>(1) <b>pfsout</b>(1) <b>pfsview</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to Grzegorz Krawczyk &lt;krawczyk@mpi-sb.mpg.de&gt;.</p>
