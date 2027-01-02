---
title: "voaP2PPlotServer(1)"
name: "voap2pplotserver"
section: "1"
letter: "v"
url: "/docs/linux/man/1-voap2pplotserver/"
description: "voaP2PPlot – Plot VOACAP point-to-point predictions"
---

<p>voaP2PPlot – Plot VOACAP point-to-point predictions</p> <h2>SYNOPSIS</h2>
<pre><code>voaP2PPlot [options] aFile</code></pre><h2>DESCRIPTION</h2>
<p><b>voaP2PPlot</b> A python script used to graphically display the contents of output files produced by VOACAP.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-b band</dt> 
<dd>Where the integer 'band' specifies a band plan to be overlayed on the plot. Supported bandplans are 1:SWL 2:UK Amateur 3:KSA Amateur</dd> 
<dt>-c</dt> 
<dd>Display contour lines on the image</dd> 
<dt>-f max_frequency</dt> 
<dd>A float used to specify the maximum frequency (MHz) to display, e.g. '-f 20' limits the y-axis to 20MHz. Values must be in the range 5-30MHz Autoscaling may be switched on with the value '-f a'.</dd> 
<dt>-g group</dt> 
<dd>Where group is an integer specifying the group within a file containing multiple groups to plot. Multiple groups must be separated by commas, e.g. '-g 1,3,4' will print groups 1, 3 &amp; 4</dd> 
<dt>-h</dt> 
<dd>Prints a help message and quits.</dd> 
<dt>-k, --background</dt> 
<dd>Specify the colour of the background. Any legal HTML color specification is supported e.g '-k red', '-k #eeefff', (default = white)</dd> 
<dt>-l 'label'</dt> 
<dd>Where 'label' is a string printed as a main title at the top of the plot.</dd> 
<dt>-m colour-map</dt> 
<dd>Specifies the colour-map to use. Supported colour maps are 1:Bone, 2:Cool 3:Copper 4:Gray 5:Hot 6:Hsv 7:Jet 8:Pink 9:Spring 10:Summer 11:Winter (default = 8)</dd> 
<dt>-o file-name</dt> 
<dd>Used to specify an output file to save the plot to. The file-name extension defines the output file format. .png/.pdf files are supported.</dd> 
<dt>-q</dt> 
<dd>Process quietly, don't produce a graph on the screen. This only makes sense when used in conjunction with the -o option.</dd> 
<dt>-r resolution</dt> 
<dd>Specifies the size in Dots per Inch (DPI) of the output image. Default = 150</dd> 
<dt>-t type</dt> 
<dd>Specifies the type of image to plot. Supported image types are 0:None 1:MUFday 2:REL 3:SNR 4:S DBW (default = 1)</dd> 
<dt>-z time-Zone</dt> 
<dd>Specifies the timezone to shift the plots to.   </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>voaP2PPlot voacapx.out</dt> 
<dd>Plots the contents of the file voacapx.out.</dd> 
<dt>voaP2PPlot -c -m 3voacapx.out</dt> 
<dd>Plots using colour map 3, adding contour lines to the plot.</dd> 
<dt>voaP2PPlot -b 1 -o plot.pdf voacapx.out</dt> 
<dd>Overlays the plot with the SWL band-plan, saving the plot to the file plot.pdf</dd> 
<dt>voaP2PPlot -t 2 -z 3 voacapx.out</dt> 
<dd>Produces a reliability plot, shifted to a timezone 3 hours ahead of UTC.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>voaP2PPlot does not require or make use of any environmental variables. The program requires the python library matlibplot to run.</p> <h2>BUGS</h2>
<p>No known bugs, that's probably a sign of incomplete testing rather than a bug free program :-). The program is not very tolerant of incorrect arguments, this will be addressed in future versions.</p> <h2>AUTHOR</h2>
<p>This program was written by James Watson (M0DNS) &lt;jimwatson at mac dot com&gt;</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Credit and thanks to Jari Perkiomaki, OH6BG (OH6BG) for program testing and suggestions.</p>
