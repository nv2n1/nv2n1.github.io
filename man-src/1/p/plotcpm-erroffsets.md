---
title: "plotcpm.erroffsets(1)"
name: "plotcpm-erroffsets"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plotcpm-erroffsets/"
description: "plotcpm.erroffsets – plot error offset data from Doris"
---

<p>plotcpm.erroffsets – plot error offset data from Doris</p> <h2>DESCRIPTION</h2>
<p>plotcpm.erroffsets v1.3, FMR software, TUDelft Radar Group (c)1999-2008</p>
<dl> 
 
<dd>input file: CPM_Data cannot be read.</dd> 
 
<dd>plotcpm.erroffsets <b>--</b> program to plot data from Doris</dd> 
 
<dd>Usage:</dd> 
 
<dd>plotcpm.erroffsets [[[ifile [linelo hi pixlo hi [slcfile]]]</dd> 
 
<dd>tip: plotcpm.erroffsets CPM_Data 1 25000 1 4900 slcfile.raw</dd>
</dl>
<dl> 
<dt>infile</dt> 
<dd>is a data file from doris, see this script for details.</dd> 
<dt>linelo</dt> 
<dd>is first line.</dd> 
<dt>linehi</dt> 
<dd>is last line.</dd>
<dd>pixello is first pixel. pixello is last pixel. slcfile is filename of SLC data for background of magnitude.</dd> 
 
<dd>format must be ci2 or cr4 of SLC data.</dd> 
 
<dd>Defaults:</dd></dl>
<dl> 
<dt>ifile</dt> 
<dd>== CPM_Data</dd>
<dd>linelo == 1 linehi == 25000 pixlo == 1 pixhi == 4900</dd> 
 
<dd>If magnitude background calls to GMT and cpxfiddle.</dd> 
 
<dd>input file: CPM_Data cannot be read.</dd> 
 
<dd>plotcpm.erroffsets <b>--</b> program to plot data from Doris</dd> 
 
<dd>Usage:</dd> 
 
<dd>plotcpm.erroffsets [[[ifile [linelo hi pixlo hi [slcfile]]]</dd> 
 
<dd>tip: plotcpm.erroffsets CPM_Data 1 25000 1 4900 slcfile.raw</dd></dl>
<dl> 
<dt>infile</dt> 
<dd>is a data file from doris, see this script for details.</dd> 
<dt>linelo</dt> 
<dd>is first line.</dd> 
<dt>linehi</dt> 
<dd>is last line.</dd>
<dd>pixello is first pixel. pixello is last pixel. slcfile is filename of SLC data for background of magnitude.</dd> 
 
<dd>format must be ci2 or cr4 of SLC data.</dd> 
 
<dd>Defaults:</dd></dl>
<dl> 
<dt>ifile</dt> 
<dd>== CPM_Data</dd>
<dd>linelo == 1 linehi == 25000 pixlo == 1 pixhi == 4900</dd> 
 
<dd>If magnitude background calls to GMT and cpxfiddle.</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>plotcpm.erroffsets</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>plotcpm.erroffsets</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info plotcpm.erroffsets</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
