---
title: "controlwidget(3)"
name: "controlwidget"
section: "3"
letter: "c"
url: "/docs/linux/man/3-controlwidget/"
description: "controlwidget – Collection of widgets for displaying and controlling numerical values"
---

<p>controlwidget – Collection of widgets for displaying and controlling numerical values</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.5?</p><p>package require Tk ?8.5?</p><p>package require snit ?2.0?</p><p>package require controlwidget ?0.1?</p><p>::controlwidget::meter w args</p><p>::controlwidget::slider w args</p><p>::controlwidget::equalizerBar w args</p><p>::controlwidget::thermometer w args</p><p>::controlwidget::voltmeter w args</p><p>::controlwidget::tachometer w args</p><p>::controlwidget::rdial w args</p><p>$widget get</p><p>$widget set value</p><p>::controlwidget::led w args</p><p>::controlwidget::radioMatrix w args</p><p>$led on</p><p>$led off</p><p>$led setstate state</p><p>$matrix get</p><p>$matrix set index</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The controlwidget package focuses on the display and interactive control of numerical values. It mimicks several of the meters and controls found in laboratory settings but also daily life: volt meters, equalizers and tachometers to name a few. They can be seen as alternatives for the <i>scale widget</i>.</p>
<p><i>Note:</i> The package has not sofar been tested extensively, and that may result in an unexpected appearance if you use sizes that are different than the defaults. Also not all options for the coloring of the various parts and fonts and so on have been tested, so that may be another source of bugs.</p>
<p>A last note: some parts have not been included in any option, most notably the colors of parts that require lighter and darker shades to cooperate.</p> <h2>TYPES OF WIDGETS</h2>
<p>The package distinguishes several typed of widgets:</p>
<ul> <li>Vertical meters: the value of the variable is translated into a vertical position, like with the coloured bars you find on your stereo installation.</li> <li>Angle displays: the value of the variable is related to the angle of a needle, like with tachometers.</li> <li>Interactive widgets: most widgets allow you to change the value of the variable by pressing the mouse button on the needle and shifting it up and down or left and right.</li> <li>Non-interactive widgets: some widgets, like the thermometer widget, do not allow such interaction.</li> <li>Logical or choice widgets: some widgets display the values as either on/off (or true/false) or as one of a set of discrete choices.</li>
</ul>
<p>All widgets have in common, however, that you can connect them to a variable and that changing the variable changes the display. Forthermore, all widgets have the set and get methods to interact with the value that the widget displays (whether that is stored in a global variable or not).</p>
<p>They also have in common that their appearance and behaviour is determined by one or more options that you can set at creation time and often later on as well. The widgets are all based on the <i>snit</i> package, so that the methods <b>configure</b> and <b>cget</b> are available to set and get these options.</p> <h2>COMMANDS</h2>
<p>Currently the package contains these widgets of the <i>vertical meter</i> type:</p>
<dl> 
<dt><b>::controlwidget::meter</b> <i>w</i> <i>args</i></dt> 
<dd>Create a vertical meter consisting of an axis and a moveable arrow.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the widget to be created.</dd> 
<dt>arguments <i>args</i> (in)</dt> 
<dd>List of key-value pairs, controlling the appearance and behaviour of the widget:</dd>
</dl> <dl> 
<dt><b>variable</b> name</dt> 
<dd>Name of the variable to be associated with the meter</dd> 
<dt><b>background</b> color</dt> 
<dd>Background color for the widget</dd> 
<dt><b>height</b> pixels</dt> 
<dd>Height of the widget</dd> 
<dt><b>width</b> pixels</dt> 
<dd>Width of the widget</dd> 
<dt><b>arrowthickness</b> pixels</dt> 
<dd>Thickness of the displayed arrow in pixels</dd> 
<dt><b>arrowcolor</b> color</dt> 
<dd>Color of the displayed arrow</dd> 
<dt><b>readonly</b> boolean</dt> 
<dd>Whether the arrow can be moved interactively or not</dd>
</dl> <dl> 
<dt><b>::controlwidget::slider</b> <i>w</i> <i>args</i></dt> 
<dd>Create a widget containing one or more vertical sliders and an axis. You can shift the slider handles interactively via the mouse.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the widget to be created.</dd> 
<dt>arguments <i>args</i> (in)</dt> 
<dd>List of key-value pairs, controlling the appearance and behaviour of the widget:</dd>
</dl> <dl> 
<dt><b>variable</b> name</dt> 
<dd>Name of the (list) variable to be associated with the widget</dd> 
<dt><b>number</b> integer</dt> 
<dd>Number of sliders in the widget</dd> 
<dt><b>background</b> color</dt> 
<dd>Background color for the widget</dd> 
<dt><b>height</b> pixels</dt> 
<dd>Height of the widget</dd> 
<dt><b>width</b> pixels</dt> 
<dd>Width of the widget</dd> 
<dt><b>sliderthickness</b> pixels</dt> 
<dd>Thickness of the slider handles</dd> 
<dt><b>sliderwidth</b> color</dt> 
<dd>Width of the slider handles</dd> 
<dt><b>troughwidth</b> color</dt> 
<dd>Width of the troughs holding the sliders</dd>
</dl> <dl> 
<dt><b>::controlwidget::equalizerBar</b> <i>w</i> <i>args</i></dt> 
<dd>Create a widget containing one or more vertical bars resembling those found on hifi graphical equalizers. Note that it is a read-only widget.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the widget to be created.</dd> 
<dt>arguments <i>args</i> (in)</dt> 
<dd>List of key-value pairs, controlling the appearance and behaviour of the widget:</dd>
</dl> <dl> 
<dt><b>variable</b> name</dt> 
<dd>Name of the (list) variable to be associated with the widget</dd> 
<dt><b>number</b> integer</dt> 
<dd>Number of bars in the widget</dd> 
<dt><b>background</b> color</dt> 
<dd>Background color for the widget</dd> 
<dt><b>height</b> pixels</dt> 
<dd>Height of the widget</dd> 
<dt><b>width</b> pixels</dt> 
<dd>Width of the widget</dd> 
<dt><b>barwidth</b> pixels</dt> 
<dd>Width of the bars</dd> 
<dt><b>segments</b> integer</dt> 
<dd>Number of segments the bars are divided in</dd> 
<dt><b>safecolor</b> color</dt> 
<dd>Color for values lower than the warning level</dd> 
<dt><b>warningcolor</b> color</dt> 
<dd>Color for values greater than the warning level</dd> 
<dt><b>warninglevel</b> double</dt> 
<dd>Threshold value, determines at what level the color changes</dd>
</dl> <dl> 
<dt><b>::controlwidget::thermometer</b> <i>w</i> <i>args</i></dt> 
<dd>Create a thermometer widget (read-only)</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the widget to be created.</dd> 
<dt>arguments <i>args</i> (in)</dt> 
<dd>List of key-value pairs, controlling the appearance and behaviour of the widget:</dd>
</dl> <dl> 
<dt><b>variable</b> name</dt> 
<dd>Name of the (list) variable to be associated with the widget</dd> 
<dt><b>background</b> color</dt> 
<dd>Background color for the widget</dd> 
<dt><b>height</b> pixels</dt> 
<dd>Height of the widget</dd> 
<dt><b>width</b> pixels</dt> 
<dd>Width of the widget</dd> 
<dt><b>linethickness</b> pixels</dt> 
<dd>Thickness of the line representing the &quot;temperature&quot;</dd> 
<dt><b>linecolor</b> color</dt> 
<dd>Color of the line</dd>
</dl> <p>These widgets all use a vertical axis and have the following options in common for configuring the axis:</p>
<dl> 
<dt><b>axisformat</b> string</dt> 
<dd>Format string for formatting the numbers along the axis</dd> 
<dt><b>axisfont</b> string</dt> 
<dd>Name of the font to be used for the numbers</dd> 
<dt><b>axiscolor</b> color</dt> 
<dd>Color of the axis (including the numbers)</dd> 
<dt><b>from</b> color</dt> 
<dd>Lower value for the axis</dd> 
<dt><b>to</b> color</dt> 
<dd>Upper value for the axis</dd> 
<dt><b>majorticks</b> integer</dt> 
<dd>Number of major tickmarks to draw (each is labelled)</dd> 
<dt><b>minorticks</b> integer</dt> 
<dd>Number of minor tickmarks to draw between two major tickmarks</dd> 
<dt><b>log</b> boolean</dt> 
<dd>Use a logarithmic axis (true) or a linear axis (false)</dd>
</dl>
<p>The package contains the following widget based on angle displays:</p>
<dl> 
<dt><b>::controlwidget::voltmeter</b> <i>w</i> <i>args</i></dt> 
<dd>Create a voltmeter-like widget.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the widget to be created.</dd> 
<dt>arguments <i>args</i> (in)</dt> 
<dd>List of key-value pairs, controlling the appearance and behaviour of the widget:</dd>
</dl> <dl> 
<dt><b>variable</b> name</dt> 
<dd>Name of the variable to be associated with the meter</dd> 
<dt><b>value</b> value</dt> 
<dd>Value for the meter (if not associated with a variable)</dd> 
<dt><b>min</b> value</dt> 
<dd>The minimum value for data in the display</dd> 
<dt><b>max</b> value</dt> 
<dd>The maximum value for data in the display</dd> 
<dt><b>labels</b> list</dt> 
<dd>The labels to be shown along the scale. (These are simply considered texts, so no relation with the minimum and maximum perse)</dd> 
<dt><b>title</b> string</dt> 
<dd>String to be shown below the dial</dd> 
<dt><b>width</b> pixels</dt> 
<dd>The width of the widget</dd> 
<dt><b>height</b> pixels</dt> 
<dd>The height of the widget</dd> 
<dt><b>borderwidth</b> pixels</dt> 
<dd>The width of the border surrounding the entire widget</dd> 
<dt><b>relief</b> string</dt> 
<dd>The relief of the border surrounding the entire widget</dd> 
<dt><b>highlightthickness</b> pixels</dt> 
<dd>The width of the border to indicate the widget has keyboard focus</dd> 
<dt><b>labelfont</b> fontname</dt> 
<dd>Font of the labels to the scale</dd> 
<dt><b>titlefont</b> fontname</dt> 
<dd>Font of the title below the dial</dd> 
<dt><b>dialcolor</b> color</dt> 
<dd>Color of the dial holding the needle</dd> 
<dt><b>needlecolor</b> color</dt> 
<dd>Color of the needle</dd> 
<dt><b>scalecolor</b> color</dt> 
<dd>Color of the scale (arc and tickmarks)</dd> 
<dt><b>labelcolor</b> color</dt> 
<dd>Color of the labels to the scale</dd> 
<dt><b>titlecolor</b> color</dt> 
<dd>Color of the title below the dial</dd>
</dl> <dl> 
<dt><b>::controlwidget::tachometer</b> <i>w</i> <i>args</i></dt> 
<dd>Create a tachometer-like widget.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the widget to be created.</dd> 
<dt>arguments <i>args</i> (in)</dt> 
<dd>List of key-value pairs, controlling the appearance and behaviour of the widget. In addition to the ones given for the voltmeter widget:</dd>
</dl> <dl> 
<dt><b>variable</b> name</dt> 
<dd>Name of the variable to be associated with the meter</dd> 
<dt><b>value</b> value</dt> 
<dd>Value for the meter (if not associated with a variable)</dd> 
<dt><b>dangerlevel</b> value</dt> 
<dd>Level above which values are indicated with a different color</dd> 
<dt><b>dangercolor</b> color</dt> 
<dd>Color for the values above the &quot;danger level&quot;</dd> 
<dt><b>dangerwidth</b> pixels</dt> 
<dd>Width for the colored band indicating the &quot;danger level&quot;</dd> 
<dt><b>pincolor</b> color</dt> 
<dd>Color for the needle and the pin</dd>
</dl> <dl> 
<dt><b>::controlwidget::rdial</b> <i>w</i> <i>args</i></dt> 
<dd>Create a rotating dial. You can drag the dial to change the value. With the shift button depressed the value changes slowly, with the control button depressed it changes fast. Similarly, you can control the dial via the mouse wheel, with the shift and control button working in the same way as with the mouse pointer. <i>Note:</i> The shift and control buttons currently have no effect on Windows.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the widget to be created.</dd> 
<dt>arguments <i>args</i> (in)</dt> 
<dd>List of key-value pairs, controlling the appearance and behaviour of the widget:</dd>
</dl> <dl> 
<dt><b>variable</b> name</dt> 
<dd>Name of the variable to be associated with the dial</dd> 
<dt><b>value</b> value</dt> 
<dd>Value for the dial (if not associated with a variable)</dd> 
<dt><b>orient</b> string</dt> 
<dd>Whether a horizontal disk/dial is required (&quot;horizontal&quot;) or a vertical one (&quot;vertical&quot;)</dd> 
<dt><b>step</b> value</dt> 
<dd>Initial step for incrementing or decrementing the value</dd> 
<dt><b>bindwheel</b> value</dt> 
<dd>Step size for controlling the dial's value via the mouse wheel</dd> 
<dt><b>slow</b> value</dt> 
<dd>Factor on the step size for incrementing or decrementing the value slowly</dd> 
<dt><b>fast</b> value</dt> 
<dd>Factor on the step size for incrementing or decrementing the value fast</dd> 
<dt><b>scale</b> value</dt> 
<dd>Scale value to be applied to the actual value</dd> 
<dt><b>callback</b> command</dt> 
<dd>Command to be called when the value changes</dd> 
<dt><b>width</b> pixels</dt> 
<dd>The width of the widget</dd> 
<dt><b>height</b> pixels</dt> 
<dd>The height of the widget</dd> 
<dt><b>background</b> color</dt> 
<dd>The background color of the widget (coloring of the disk/dial)</dd> 
<dt><b>foreground</b> color</dt> 
<dd>The foreground color of the widget (the marker lines)</dd>
</dl> <p>All these widgets have the following methods:</p>
<dl> 
<dt><b>$widget</b> get</dt> 
<dd>Return the current value or values shown in the widget</dd> 
<dt><b>$widget</b> set <i>value</i></dt> 
<dd>Reset the value or values shown in the widget. If the widget is associated with a variable, that variable is set as well.</dd>
</dl> <dl> 
<dt>value <i>double/list</i></dt> 
<dd>New value or values for the widget</dd>
</dl> <p>Two further widgets are available, meant to display logical values:</p>
<dl> 
<dt><b>::controlwidget::led</b> <i>w</i> <i>args</i></dt> 
<dd>Create a LED-like widget.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the widget to be created.</dd> 
<dt>arguments <i>args</i> (in)</dt> 
<dd>List of key-value pairs, controlling the appearance and behaviour of the widget. In addition to the ones given for the voltmeter widget:</dd>
</dl> <dl> 
<dt><b>variable</b> name</dt> 
<dd>Name of the variable to be associated with the LED</dd> 
<dt><b>size</b> pixels</dt> 
<dd>Diameter of the LED widget</dd> 
<dt><b>on</b> color</dt> 
<dd>Color to use for the &quot;on&quot; state</dd> 
<dt><b>off</b> color</dt> 
<dd>Color to use for the &quot;off&quot; state</dd>
</dl> <dl> 
<dt><b>::controlwidget::radioMatrix</b> <i>w</i> <i>args</i></dt> 
<dd>Create a matrix of radio buttons that behaves as a single widget.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the widget to be created.</dd> 
<dt>arguments <i>args</i> (in)</dt> 
<dd>List of key-value pairs, controlling the appearance and behaviour of the widget. In addition to the ones given for the voltmeter widget:</dd>
</dl> <dl> 
<dt><b>variable</b> name</dt> 
<dd>Name of the variable to be associated with the matrix</dd> 
<dt><b>orient</b> string</dt> 
<dd>The way the radio buttons are to be arranged (horizontal or vertical first)</dd> 
<dt><b>rows</b> integer</dt> 
<dd>Number of rows in the matrix</dd> 
<dt><b>columns</b> integer</dt> 
<dd>Number of columns in the matrix</dd> 
<dt><b>command</b> list</dt> 
<dd>Command associated with the radio buttons. Invoked when the active radio button changes.</dd>
</dl> <p>The LED widget has the following public methods:</p>
<dl> 
<dt><b>$led</b> on</dt> 
<dd>Set the state to &quot;on&quot;</dd> 
<dt><b>$led</b> off</dt> 
<dd>Set the state to &quot;off&quot;</dd> 
<dt><b>$led</b> setstate <i>state</i></dt> 
<dd>Set the state according to the value of &quot;state&quot;</dd>
</dl> <dl> 
<dt>state <i>boolean</i> (in)</dt> 
<dd>New state for the LED widget</dd>
</dl> <p>The radioMatrix widget has two public methods:</p>
<dl> 
<dt><b>$matrix</b> get</dt> 
<dd>Return the index of the currently selected radio button</dd> 
<dt><b>$matrix</b> set <i>index</i></dt> 
<dd>Select the radio button with index &quot;index&quot;</dd>
</dl> <dl> 
<dt>index <i>integer</i></dt> 
<dd>Index of the radio button to be set</dd>
</dl> <h2>ACKNOWLEDGMENTS</h2>
<p>The code for most of these widgets first appeared on the Wiki. In many cases, Arjen Markus merely refactored the code a bit and &quot;snitified&quot; some of them. The original code was developed by the following people:</p>
<ul> <li>Vertical meter, LED display, radio matrix: Ron Fox</li> <li>Rotating dials: Gerhard Reithofer</li> <li>Voltmeter and tachometer: Marco Maggi</li> <li>Code for moving the needle: ?</li>
</ul> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>controlwidget</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>controlling, displaying, numerical values, scale widget</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2010 Ron Fox &lt;rfox@...&gt;
Copyright (c) 2010 Gerhard Reithofer &lt;...@...&gt;
Copyright (c) 2010 Marco Maggi &lt;...@...&gt;
Copyright (c) 2010 Arjen Markus &lt;arjenmarkus@users.sourceforge.net&gt;
</pre>
