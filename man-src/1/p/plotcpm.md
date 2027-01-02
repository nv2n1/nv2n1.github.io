---
title: "plotcpm(1)"
name: "plotcpm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plotcpm/"
description: "plotcpm – program to plot data from Doris"
---

<p>plotcpm – program to plot data from Doris</p> <h2>SYNOPSIS</h2>
<pre><code>plotcpm [ ifile [ linelo hi pixlo hi [ slcfile ] ] ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>plotcpm</b> command.</p>
<p><b>plotcpm</b> is a program that plots CPM data from Doris.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>infile</b></dt> 
<dd>Is a data file from doris, see this script for details (default: &quot;CPM_Data&quot;).</dd> 
<dt><b>linelo</b></dt> 
<dd>Is first line (default: 1).</dd> 
<dt><b>linehi</b></dt> 
<dd>Is last line (default: 25000).</dd> 
<dt><b>pixello</b></dt> 
<dd>Is first pixel (default: 1).</dd> 
<dt><b>pixello</b></dt> 
<dd>Is last pixel (default: 4900).</dd> 
<dt><b>slcfile</b></dt> 
<dd>Is filename of SLC data for background of magnitude. Format must be ci2 or cr4 of SLC data. <p>If magnitude background calls to GMT and cpxfiddle.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>doris</b>(1), <b>run</b>(1), <b>plotoffsets</b>(1). <br/> The <i>DORIS User Manual</i>, available in /usr/share/doc/doris-doc.</p> <h2>AUTHOR</h2>
<p>plotcpm was written by TUDelft Radar Group (c) 1999-2008.</p>
<p>This manual page was written by Antonio Valentino &lt;antonio.valentino@tiscali.it&gt;, for the Debian project (and may be used by others).</p>
