---
title: "g.gui.tplot(1)"
name: "g-gui-tplot"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gui-tplot/"
description: "g.gui.tplot – Plots the values of temporal datasets."
---

<p><i></i><b>g.gui.tplot</b> - Plots the values of temporal datasets.</p> <h2>KEYWORDS</h2>
<p>general, GUI, temporal, plot</p> <h2>SYNOPSIS</h2>
<p>g.gui.tplot g.gui.tplot --help g.gui.tplot [-hl] [stvds=name[,name,...]] [strds=name[,name,...]] [coordinates=east,north] [cats=string] [attr=string] [output=name] [csv=name] [title=string] [xlabel=string] [ylabel=string] [size=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-h</b></dt> 
<dd>Set the header of CSV file, to be used with csv option</dd> 
<dt><b>-l</b></dt> 
<dd>Show simple linear regression model line</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>stvds</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of the input space time vector datasets</dd> 
<dt><b>strds</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of the input space time raster datasets</dd> 
<dt><b>coordinates</b>=<i>east,north</i></dt> 
<dd>Coordinates</dd> 
<dt><b>cats</b>=<i>string</i></dt> 
<dd>Categories of vectors features <br/> To use only with stvds</dd> 
<dt><b>attr</b>=<i>string</i></dt> 
<dd>Name of attribute <br/> Name of attribute which represent data for plotting</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output graphical file <br/> Full path for output file containing the plot, ddd extension to specify format (.png, .pdf, .svg)</dd> 
<dt><b>csv</b>=<i>name</i></dt> 
<dd>Name for output CSV file <br/> Full path for the CSV file containing the plotted data</dd> 
<dt><b>title</b>=<i>string</i></dt> 
<dd>Title for plot <br/> The title for the output plot</dd> 
<dt><b>xlabel</b>=<i>string</i></dt> 
<dd>Label for x axis <br/> The x axis label for the output plot</dd> 
<dt><b>ylabel</b>=<i>string</i></dt> 
<dd>Label for y axis <br/> The y axis label for the output plot</dd> 
<dt><b>size</b>=<i>string</i></dt> 
<dd>Size of output image as width,height in pixels <br/> It works only with output parameter</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>Temporal Plot Tool</b> is a <i>wxGUI</i> component that queries and plots the values of a point, defined by a coordinate pair, in one or more temporal datasets (strds, stvds, str3ds).</p>
<p>Supported features:</p> <ul> <li>temporal datasets with interval/point and absolute/relative time,</li> <li>show simple linear regression model line with calculated formula <br/> <pre>y = a + b*x (y is dependent variable, a is intercept, b is slope, x is explanatory variable)
    </pre> and <br/> <pre>r-squared (parameter of goodness-of-fit measure for linear regression model)
    </pre> </li> <li>pop-up annotations with values information,</li> <li>query and plot multiple points via the command line,</li> <li>zoom and pan,</li> <li>change labels to x and y axes,</li> <li>add title to the plot, and</li> <li>export the time series values to a CSV file (x axis data has date time string format, if you want to use for calculating simple regression model in the R environment, LibreOffice etc., you will obtain a different calculated formula <br/> <pre>y = a + b*x
    </pre> because these software packages use a reference date other than the UNIX Epoch time (00:00:00 UTC on 1 January 1970)).</li>
</ul><p><br/>
<i>Figure: Temporal Plot Tool</i> To optionally add a title to the temporal plot and/or change the x and y axes labels, first type the desired text and then click <i>Draw</i> as showed below.
<br/>
<i>Figure: Add title and labels to a time series plot</i> To export the time series data to a text file (date and data values), type a name for the file and click <i>Draw</i> again. Optionally, set the check-box to print headers, as well.
<br/>
<i>Figure: Export time series values to a text file</i></p><h2>NOTES</h2>
<p><i>g.gui.tplot</i> requires the Python plotting library Matplotlib.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>Temporal data processing,</i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p> <h2>AUTHOR</h2>
<p>Luca Delucchi, Fondazione Edmund Mach, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI Temporal Plot Tool source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:56:22 2026</p>
<p>Main index | GUI index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
