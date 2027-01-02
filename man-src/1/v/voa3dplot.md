---
title: "voa3DPlot(1)"
name: "voa3dplot"
section: "1"
letter: "v"
url: "/docs/linux/man/1-voa3dplot/"
description: "voa3DPlot – Plot the contents of VOACAP output files in a 3D format"
---

<p>voa3DPlot – Plot the contents of VOACAP output files in a 3D format</p> <h2>SYNOPSIS</h2>
<pre><code>voa3DPlot [options] file</code></pre><h2>DESCRIPTION</h2>
<p><b>voa3DPlot</b> A python script used to graphically display the contents of output files produced by VOACAP.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>Shows program version number and exit.</dd> 
<dt>-h, --help</dt> 
<dd>Shows a help message and exit.</dd> 
<dt>-b band, --band=band</dt> 
<dd>Displays a band plan indicated by 'band', an integer value from 1 to 3 (1:SWL, 2:UK AMATEUR BANDS and 3:KSA AMATEUR BANDS).</dd> 
<dt>-f max_frequency, --freqmax=max_frequency</dt> 
<dd>Specifies the maximum frequency (MHz) to display on the Y axis.</dd> 
<dt>-g group, --group=group</dt> 
<dd>Specifies the group(s) within a file containing multiple groups to plot. Multiple groups must be separated by commas, e.g. '-g 1,3,4' (default = 1).</dd> 
<dt>-l 'label', --label='label'</dt> 
<dd>Specifies the text label to be printed as a main title at the top of the plot.</dd> 
<dt>-m colourmap, --cmap=colourmap</dt> 
<dd>Specifies the colourmap to use. Supported colour maps are 'autumn', 'bone', 'cool', 'copper',', 'hot', 'hsv', 'jet', 'pink', 'spring', 'summer', 'winter' (default = 'jet').</dd> 
<dt>-o outputfile, --outfile=outputfile</dt> 
<dd>Used to specify an output file to save the plot to.</dd> 
<dt>-q, --quiet</dt> 
<dd>Process quietly, don't produce a graph on the screen. This only makes sense when used in conjunction with the -o option.</dd> 
<dt>-t type, --datatype=type</dt> 
<dd>Specifies the type of image to plot. Supported image types are 0:None 1:MUFday 2:REL 3:SNR 4:S DBW (default = 1).</dd> 
<dt>-z timezone, --timezone=timezone</dt> 
<dd>Specifies the timezone to shift the plots to.</dd>
</dl> <h2>AUTHORS</h2>
<p>This program was written by James Watson (M0DNS) &lt;jimwatson at mac dot com&gt;.</p>
<p>This manual page was written by David da Silva Polverari &lt;polverari@debian.org&gt; for the Debian Project (but may be used by others).</p>
