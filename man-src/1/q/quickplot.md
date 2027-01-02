---
title: "quickplot(1)"
name: "quickplot"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quickplot/"
description: "quickplot – a fast interactive 2D plotter"
---

<p>quickplot – a fast interactive 2D plotter</p> <h2>SYNOPSIS</h2>
<pre><code>quickplot [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><i>Quickplot</i> is an interactive 2D plotter. It's primary focus is to interactively display 2D plots. It can generate PNG image files. <i>Quickplot</i> has a graphical user interface, lots of command line options, and a command line shell interface as well. <i>Quickplot</i> can load ASCII text files and many sound file formats using the libsndfile library. <i>Quickplot</i> can read standard input as a pipe or regular file.</p>
<p>The full documentation for <i>Quickplot</i> is maintained as a HTML document in a file named help.html. You can get the latest version at &lt;http://quickplot.sourceforge.net/help.html&gt;. The options part in this man page is generated from the same source as the options part of the HTML document.</p>
<p>The order of argument options matters. Options take effect in the order that they are given with later options overriding earlier ones. The options that cause actions like graph &quot;something&quot; must come after the option that says to read the file that has &quot;something&quot; in it. In general, the order of argument options gives the order in which things happen as Quickplot starts up.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>FILE</b></dt> 
<dd>read data from file FILE. If FILE is - (dash) then standard input will be read. This is the same as the <b>--file</b> option. See also <b>--pipe</b>.</dd> 
<dt><b>--about</b> or <b>-a</b></dt> 
<dd>display introductory information about Quickplot in a browser and exit</dd> 
<dt><b>--auto-scale</b> or <b>-A</b></dt> 
<dd>automatically select the X and Y scales for graphs containing more than one plot. This is the default. See also <b>--same-x-scale</b>, <b>--same-y-scale</b>, <b>--same-scale</b> <b>--different-scale</b>.</dd> 
<dt><b>--background-color</b> <b>RGBA</b> or <b>-C</b> <b>RGBA</b></dt> 
<dd>set the color of the graph background. RGBA may be any string that GTK+ can parse into a RGB or RGBA color. For examples <b>--background-color='rgba(0,0,255,0.5)'</b> will make translucent blue, and <b>-C '#050'</b> will make a dark green.</dd> 
<dt><b>--border</b> or <b>-b</b></dt> 
<dd>add a border to main window. This is the default. See also <b>--no-border</b>.</dd> 
<dt><b>--buttons</b></dt> 
<dd>show the button bar in the main window. This is the default. See also <b>--no-buttons</b>.</dd> 
<dt><b>--cairo-draw</b> or <b>-c</b></dt> 
<dd>draw graphs using the Cairo API. Cairo drawing may be slower, but you get translucent colors and anti-aliasing in all aspects of the graph and in saved image files. See also <b>--x11-draw</b>.</dd> 
<dt><b>--default-graph</b> or <b>-D</b></dt> 
<dd>create the default graph for the current file and turn default graphing for future files read. If you give a <b>--graph</b> or <b>--graph-file</b> after this option you will generate an additional graph. A default graph will be made each time this option is encountered, so this can be used to control when, in the sequence of command line options, graphs are made. See also <b>--no-default-graph</b>.</dd> 
<dt><b>--different-scale</b> or <b>-d</b></dt> 
<dd>graphs with more than one plot will have different scales if the extreme values in each plot are not all the same. See also <b>--same-scale</b>, <b>--same-x-scale</b> and <b>--same-y-scale</b>.</dd> 
<dt><b>--file</b> <b>FILE</b> or <b>-f</b> <b>FILE</b></dt> 
<dd>read data from file FILE. If FILE is - (dash) then standard input will be read. See also <b>--pipe</b>.</dd> 
<dt><b>--fullscreen</b> or <b>-F</b></dt> 
<dd>make the main window fullscreen. See also <b>--no-fullscreen</b> and <b>--maximize</b>.</dd> 
<dt><b>--gaps</b></dt> 
<dd>interpret NAN, -NAN, INF, -INF, and double overflow numbers as a gap in the plot, and don't draw a connecting line to adjacent non-gap points. This is the default. See also <b>--no-gaps</b>.</dd> 
<dt><b>--geometry</b> <b>GEO</b></dt> 
<dd>specify the position and size of the main window. To set the geometry back to the default just set GEO to NONE. Example <b>--geometry=1000x300-0+30</b></dd> 
<dt><b>--graph</b> <b>LIST</b> or <b>-g</b> <b>LIST</b></dt> 
<dd>make a graph with plots <b>LIST</b>. The <b>LIST</b> is of the form <b>&quot;x0 y0 x1 y1 x2 y2 ...&quot;</b>. For example: <b>--graph &quot;0 1 3 4&quot;</b> will make two plots in a graph. It will plot channel 1 vs channel 0 and channel 4 vs channel 3 in the same graph. Data channels are numbered, starting at 0, in the order that they are created as files are read. A separate graph tab will be created for each <b>--graph</b> option given. This <b>--graph</b> option must be after the file loading options that load the channels that it lists to plot. See also <b>--graph-file</b>.</dd> 
<dt><b>--graph-file</b> <b>LIST</b> or <b>-G</b> <b>LIST</b></dt> 
<dd>make a graph with plots <b>LIST</b>. The <b>LIST</b> is of the form <b>&quot;x0 y0 x1 y1 x2 y2 ...&quot;</b>. Example: <b>--graph-file &quot;0 1 3 4&quot;</b> will make two plots in a graph. It will plot channel 1 vs channel 0 and channel 4 vs channel 3 in the same graph. A separate graph tab will be created for each <b>--graph-file</b> option given. This is like the <b>--graph</b> option except that the channel numbers start at zero for the last file read. They are relative channel numbers. So channel numbers for <b>---graph-file</b> may be negative to refer to channels that came from files before the last file. This is handy if you load a lots of files and lose count of the number of channels loaded in each file.</dd> 
<dt><b>--grid</b></dt> 
<dd>draw a grid with the graph. This is the default. See also <b>--no-grid</b>.</dd> 
<dt><b>--grid-font</b> <b>FONT</b> or <b>-T</b> <b>FONT</b></dt> 
<dd>set the font used to in the grid label numbers. Example: <b>--grid-font='Sans Bold 12'</b>. The default grid font is &quot;Sans 10&quot;.</dd> 
<dt><b>--grid-line-color</b> <b>RGBA</b></dt> 
<dd>set the graph grid lines color. RGBA may be any string that GTK+ can parse into a RGB or RGBA color. For example <b>--grid_line_color='rgba(255,0,0,0.5)'</b> will make a translucent red.</dd> 
<dt><b>--grid-line-width</b> <b>PIXELS</b> or <b>-W</b> <b>PIXELS</b></dt> 
<dd>set the width of the grid lines if there are any</dd> 
<dt><b>--grid-numbers</b></dt> 
<dd>show grid numbers. This is the default. The grid must be showing to show grid numbers too. See also <b>--no-grid-numbers</b>.</dd> 
<dt><b>--grid-text-color</b> <b>RGBA</b></dt> 
<dd>set the graph grid text color. RGBA may be any string that GTK+ can parse into a RGB or RGBA color. For example <b>--grid_text_color='rgba(0,255,0,0.5)'</b> will make translucent green.</dd> 
<dt><b>--grid-x-space</b> <b>PIXELS</b> or <b>-X</b> <b>PIXELS</b></dt> 
<dd>set the maximum x space between vertical grid lines. The minimum will be about half this. This distance varies as the scale changes due to zooming. This distance cannot be fixed due to the way Quickplot scales your graphs and always picks reasonable grid line spacing. See also <b>--grid-x-space</b>.</dd> 
<dt><b>--grid-y-space</b> <b>PIXELS</b> or <b>-Y</b> <b>PIXELS</b></dt> 
<dd>set the maximum y space between horizontal grid lines. See also <b>--grid-x-space</b> above.</dd> 
<dt><b>--gtk-version</b></dt> 
<dd>print the version of GTK+ that Quickplot was built with and then exit</dd> 
<dt><b>--gui</b></dt> 
<dd>show the menu bar, button bar, tabs bar, and the status bar. This is the default. See also <b>--no-gui</b>.</dd> 
<dt><b>--help</b> or <b>-h</b></dt> 
<dd>display help in a browser and exit</dd> 
<dt><b>--label-separator</b> <b>STR</b> or <b>-p</b> <b>STR</b></dt> 
<dd>specifies the label separator string STR if labels are read in from the top of a text data plot file. The default value of <b>STR</b> is <b>&quot; &quot;</b> (a single space). See option: <b>--labels</b>.</dd> 
<dt><b>--labels</b> or <b>-L</b></dt> 
<dd>read labels from the first line of a text file that is not skipped. See also: <b>--skip-lines</b>, <b>--label-separator</b> and <b>--no-labels</b>.</dd> 
<dt><b>--libsndfile-version</b></dt> 
<dd>print the version of libsndfile that Quickplot was built with and then exit</dd> 
<dt><b>--line-width</b> <b>PIXELS</b> or <b>-I</b> <b>PIXELS</b></dt> 
<dd>specify the plot line widths in pixels. May be set to AUTO to let Quickplot select the line width based on the plot point density. AUTO is the default.</dd> 
<dt><b>--linear-channel</b> <b>[OPTS]</b> or <b>-l</b> <b>[OPTS]</b></dt> 
<dd><b>OPTS</b> are <b>START|[STEP]</b>. This option prepends a linear series channel to the file being read. <p><b>START</b> set the first value in the sequence to <b>START</b>. The default <b>START</b> value is <b>0</b>.</p> <p><b>STEP</b> set the sequence step size to <b>STEP</b>. The default <b>STEP</b> is 1. There must be a <b>START</b> before <b>STEP</b>. For example: <b>--linear-channel='100 0.2'</b> will make a linear channel that starts at 100 and steps 0.2. Sound files will always have a linear channel that contains the time prepended. Using this option with a sound file would prepend an additional channel. Any file loaded that contains just a single channel will automatically have a channel prepended. Using this option with a single channel file will not prepend an additional channel, but will let you set the start and step values for that prepended channel. See also <b>--no-linear-channel</b>.</p> </dd> 
<dt><b>--lines</b> <b>Y|N|A</b> or <b>-j</b> <b>Y|N|A</b></dt> 
<dd> <p><b>Y</b> yes show lines.</p> <p><b>N</b> no don't show lines. Same as <b>--no-lines</b>.</p> <p><b>A</b> auto, be smart about it. This is the default.</p> </dd> 
<dt><b>--local-menubars</b></dt> 
<dd>disable that darn Ubuntu Unity globel menu bar. This will do nothing if not running with Unity.</dd> 
<dt><b>--maximize</b> or <b>-m</b></dt> 
<dd>maximize the main window. See also <b>--no-maximize</b> and <b>--fullscreen</b>.</dd> 
<dt><b>--menubar</b></dt> 
<dd>show the menu bar. This is the default. See also <b>--no-menubar</b>. This will do nothing if not running with the Ubuntu Unity window manager.</dd> 
<dt><b>--new-window</b> or <b>-w</b></dt> 
<dd>make a new main window for each graph</dd> 
<dt><b>--no-border</b> or <b>-B</b></dt> 
<dd>display graphs main windows with no borders</dd> 
<dt><b>--no-buttons</b></dt> 
<dd>hide the button bar in the main window. See also <b>--buttons</b>.</dd> 
<dt><b>--no-default-graph</b> or <b>-U</b></dt> 
<dd>stop making the default graph for each file loaded. See also <b>--default-graph</b>.</dd> 
<dt><b>--no-fullscreen</b></dt> 
<dd>don't make the main window fullscreen. This is the default. See also <b>--fullscreen</b>.</dd> 
<dt><b>--no-gaps</b> or <b>-J</b></dt> 
<dd>draw a line across NAN (-NAN, INF, -INF and overflow double) values if there are finite values on both sides. See also <b>--gaps</b>.</dd> 
<dt><b>--no-grid</b> or <b>-H</b></dt> 
<dd>don't draw graph grid lines in the graph. See also <b>--grid</b>.</dd> 
<dt><b>--no-grid-numbers</b></dt> 
<dd>don't show grid numbers. See also <b>--grid-numbers</b>.</dd> 
<dt><b>--no-gui</b> or <b>-z</b></dt> 
<dd>don't show the menu bar, button bar, tabs bar, and status bar. See also <b>--gui</b>.</dd> 
<dt><b>--no-labels</b> or <b>-Q</b></dt> 
<dd>don't read channel labels from the file. This is the default. See also <b>--labels</b>.</dd> 
<dt><b>--no-linear-channel</b> or <b>-k</b></dt> 
<dd>turn off adding a linear channel for up coming files. See also <b>--linear-channel</b>.</dd> 
<dt><b>--no-lines</b> or <b>-i</b></dt> 
<dd>plot without drawing lines in the graph. See also --lines.</dd> 
<dt><b>--no-maximize</b></dt> 
<dd>don't maximize the main window. This is the default. See also <b>--maximize</b>.</dd> 
<dt><b>--no-menubar</b> or <b>-M</b></dt> 
<dd>don't display the menu bar in the main window. See also <b>--menubar</b>. This will do nothing if not running with the Ubuntu Unity window manager.</dd> 
<dt><b>--no-new-window</b> or <b>-Z</b></dt> 
<dd>don't make a new main window for the graph. This is the default. See also <b>--new-window</b>.</dd> 
<dt><b>--no-pipe</b> or <b>-N</b></dt> 
<dd>don't read data in from standard input even if there is input to read. See also <b>--pipe</b>.</dd> 
<dt><b>--no-points</b> or <b>-o</b></dt> 
<dd>plot without drawing points in the graph. See also --points.</dd> 
<dt><b>--no-readline</b></dt> 
<dd>don't use GNU readline with the Quickplot command shell if you run with the <b>--shell</b> option. This will disable the use of line editing, shell history, and tab command completion. This option has no effect if Quickplot is not built with GNU readline.</dd> 
<dt><b>--no-shape</b></dt> 
<dd>turn off the use of the X11 shape extension. See also <b>--shape</b>.</dd> 
<dt><b>--no-statusbar</b></dt> 
<dd>hide the status bar in the main window. See also <b>--statusbar</b>.</dd> 
<dt><b>--no-tabs</b></dt> 
<dd>don't show the graph tabs in the main window. See also <b>--tabs</b>.</dd> 
<dt><b>--number-of-plots</b> <b>NUM</b> or <b>-n</b> <b>NUM</b></dt> 
<dd>set the default maximum number of plots for each graph to NUM</dd> 
<dt><b>--pipe</b> or <b>-P</b></dt> 
<dd>read graph data from standard input. By default Quickplot looks for data from standard input and stops looking if no data is found in some short amount of time. This option will cause Quickplot to wait for standard input indefinitely. If you would like to type data in from the terminal use <b>--pipe</b>. This option is the same as <b>--file=-</b>.</dd> 
<dt><b>--point-size</b> <b>PIXELS</b> or <b>-O</b> <b>PIXELS</b></dt> 
<dd>start Quickplot using plot point size <b>PIXELS</b> wide in pixels. This may be set to <b>AUTO</b> to have quickplot automatically set the point size depending on the point density that is in graph. <b>AUTO</b> is the default.</dd> 
<dt><b>--points</b></dt> 
<dd>show points in the plots in the graph. This is the default.</dd> 
<dt><b>--print-about</b></dt> 
<dd>prints the About document to standard output andthen exits. Use option <b>--about</b> to display an HTML version of the Quickplot About information.</dd> 
<dt><b>--print-help</b></dt> 
<dd>prints this Help document as ASCII text to standard output and then exits. Use option <b>--help</b> for displaying an HTML version of this help.</dd> 
<dt><b>--read-pipe-here</b> or <b>-R</b></dt> 
<dd>this is a place holder that tells Quickplot when to read the data from standard input. This is intended to give the option of telling Quickplot when to read standard input when Quickplot automatically determines whether to read standard input or not. See options <b>--file</b>, <b>--pipe</b> and <b>--no-pipe</b>.</dd> 
<dt><b>--same-scale</b> or <b>-s</b></dt> 
<dd>plot all plots in the same graph scale. See also <b>--different-scale</b>, <b>--same-x-scale</b> and <b>--same-y-scale</b>.</dd> 
<dt><b>--same-x-scale</b> <b>Y|N|A</b> or <b>-x</b> <b>Y|N|A</b></dt> 
<dd>use in place of <b>--same-scale</b> or <b>--auto-scale</b> for finer control over how the x values of the plots are scaled when you have more than one plot on a graph <p><b>Y</b> yes same x scale</p> <p><b>N</b> no different x scales</p> <p><b>A</b> auto, be smart about it. This is the default. See also <b>--same-y-scale</b>.</p> </dd> 
<dt><b>--same-y-scale</b> <b>Y|N|A</b> or <b>-y</b> <b>Y|N|A</b></dt> 
<dd>use in place of <b>--same-scale</b> or <b>--auto-scale</b> for finer control over how the x values of the plots are scaled when you have more than one plot on a graph <p><b>Y</b> yes same y scale</p> <p><b>N</b> no different y scales</p> <p><b>A</b> auto, be smart about it. This is the default. See also <b>--same-x-scale</b>.</p> </dd> 
<dt><b>--shape</b></dt> 
<dd>make graphs see through. It uses the X11 shape extension which was made famous by xeyes. The X11 shape extension may be a little flashy on some systems. Try using <b>--shape</b> with the <b>--no-gui</b>, <b>--no-grid</b>, and <b>--no-border</b> options to make a floating graph on your display. The use of the X11 shape extension is a property of the main window, not each graph tab. This option may not work well with fullscreen view. This will slow down graph drawing considerably. You can toggle this on and off with the <b>x</b> key. See option <b>--no-shape</b>.</dd> 
<dt><b>--shell</b> or <b>-e</b></dt> 
<dd>run a Quickplot command shell that reads commands from standard input and writes out to standard output. The default is no shell and standard input will be read as graph data. If Quickplot is reading standard input for plot data Quickplot will read shell commands from the controlling terminal (/dev/tty) after all the standard input has been read. You may use <b>--no-pipe</b> to stop standard input from being read as graph data. The shell can do most all the things that command-line options can do and a lot more. Run an interactive shell with <b>quickplot --shell</b> and use the help and tab completion to see how it works. You can also connect a Quickplot command shell to a running Quickplot program with the program <b>quickplot_shell</b>.</dd> 
<dt><b>--signal</b> <b>PID</b></dt> 
<dd>signal SIGUSR1 to process PID after Quickplot is running.</dd> 
<dt><b>--silent</b></dt> 
<dd>don't spew even on error. The <b>--silent</b> option will override the effect of the <b>--verbose</b> option.</dd> 
<dt><b>--skip-lines</b> <b>NUM</b> or <b>-S</b> <b>NUM</b></dt> 
<dd>skip the first <b>NUM</b> lines when reading the file. This applies of all types of files that quickplot can read. Set <b>NUM</b> to zero to stop skipping lines.</dd> 
<dt><b>--statusbar</b></dt> 
<dd>show the status bar below the graph. This is the default. See also <b>--no-statusbar</b>.</dd> 
<dt><b>--tabs</b></dt> 
<dd>show the graph tabs. This is the default. See also <b>--no-tabs</b>.</dd> 
<dt><b>--verbose</b> or <b>-v</b></dt> 
<dd>spew more to standard output. See also <b>--silent</b>.</dd> 
<dt><b>--version</b> or <b>-V</b></dt> 
<dd>print the Quickplot version number and then exit returning 0 exit status</dd> 
<dt><b>--x11-draw</b> or <b>-q</b></dt> 
<dd>draw points and lines using the X11 API. This is the default. Drawing may be much faster than with Cairo, but there will be no translucent colors and no anti-aliasing in the drawing of the plot lines and points. There will be translucent colors and anti-aliasing in the background and grid. Also, saved images will not have translucent colors like they do with the Cairo draw mode. You can start drawing with X11 and switch to drawing with Cairo when you want to save an image. Use the <b>r</b> key or the View menu to switch back and forth between drawing with X11 and Cairo. See also <b>--cairo-draw</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>quickplot_shell</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2011 Lance Arsenault</p>
<p>Quickplot is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Quickplot is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Quickplot. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
 <h2>AUTHOR</h2>
<p>Lance Arsenault &lt;lanceman@users.sourceforge.net&gt; <br/> Send bug reports or comments to the above address. <br/> For more information, see the Quickplot homepage at <br/> &lt;http://quickplot.sourceforge.net/&gt;.</p>
