---
title: "wxGUI.tplot(1)"
name: "wxgui-tplot"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wxgui-tplot/"
description: "The Temporal Plot Tool is a wxGUI component that queries and plots the values of a point, defined by a coordinate pair, in one or more temporal datasets (strds, stvds, str3ds)."
---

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
