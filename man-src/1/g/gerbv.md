---

title: "gerbv(1)"
name: "gerbv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gerbv/"
description: "gerbv – Gerber Viewer"
---

<p>gerbv – Gerber Viewer</p> <h2>SYNOPSIS</h2>
<pre><code>gerbv [OPTIONS] [gerberfile[s]]</code></pre><h2>DESCRIPTION</h2>
<p><i>gerbv</i> is a viewer for RS274-X, commonly known as Gerber, files. RS274-X files are generated from different PCB CAD programs and are used in the printed circuit board manufacturing process. <i>gerbv</i> also supports Excellon/NC drill files as well as XY (centroid) files produced by the program PCB (http://pcb.geda-project.org/).</p>
 <h2>OPTIONS</h2>
<p><b>Warning!</b> On some platforms, which hasn't long option available, only short options are available.</p>
 <h3>gerbv General options:</h3>
<p><b>-V|--version</b> Print the version number of gerbv and exit.</p>
<dl> 
<dt><b>-h|--help</b></dt> 
<dd>Print a brief usage guide and exit.</dd> 
<dt><b>-b&lt;hex&gt;|--background=&lt;hex&gt;</b></dt> 
<dd>Use background color &lt;hex&gt;. &lt;hex&gt; is specified as an html-color code, e.g. #FF0000 for Red.</dd> 
<dt><b>-f&lt;hex&gt;|--foreground=&lt;hex&gt;</b></dt> 
<dd>Use foreground color &lt;hex&gt;. &lt;hex&gt; is specified as an html-color code, e.g. #00FF00 for Green. If a user also wants to set the alpha (rendering with Cairo) it can be specified as an #RRGGBBAA code. Use multiple -f flags to set the color for multiple layers.</dd> 
<dt><b>-l &lt;filename&gt;|--log=&lt;filename&gt;</b></dt> 
<dd>All error messages etc are stored in a file with filename <i>&lt;filename&gt;</i>.</dd> 
<dt><b>-t &lt;filename&gt;|--tools=&lt;filename&gt;</b></dt> 
<dd>Read Excellon tools from the file <i>&lt;filename&gt;</i>.</dd> 
<dt><b>-p &lt;project filename&gt;|--project=&lt;project filename&gt;</b></dt> 
<dd>Load a stored project. Please note that the project file must be stored in the same directory as the Gerber files.  </dd>
</dl> <h3>gerbv Export-specific options:</h3>
<p>The following commands can be used in combination with the -x flag:</p>
<dl> 
<dt><b>-B&lt;b&gt;|--border=&lt;b&gt;</b></dt> 
<dd>Set the border around the image &lt;b&gt; percent of the width and height. Default &lt;b&gt; is 5%.</dd> 
<dt><b>-D&lt;XxY&gt;or&lt;R&gt;|--dpi=&lt;XxY&gt;or&lt;R&gt;</b></dt> 
<dd>Resolution (Dots per inch) for the output bitmap. Use &lt;XxY&gt; for different resolutions for the width and height (only when compiled with Cairo as render engine). Use &lt;R&gt; to have the same resolution in both directions. Defaults to 72 DPI in both directions.</dd> 
<dt><b>-T&lt;XxYrR|X;YrR&gt;|--translate=&lt;XxYrR|X;YrR&gt;</b></dt> 
<dd>Translate image by X and Y and rotate by R degree. Use multiple -T flags to translate multiple files. Distance defaults to inches but may be changed with --units. Only evaluated when exporting as RS274X or drill.</dd> 
<dt><b>-O&lt;XxY|X;Y&gt;|--origin=&lt;XxY|X;Y&gt;</b></dt> 
<dd>Set the lower left corner of the exported image to coordinate &lt;XxY&gt;. Coordinates defaults to inches but may be changed with --units.</dd> 
<dt><b>-a|--antialias</b></dt> 
<dd>Use antialiasing for the generated output-bitmap.</dd> 
<dt><b>-o &lt;filename&gt;|--output=&lt;filename&gt;</b></dt> 
<dd>Export to &lt;filename&gt;.</dd> 
<dt><b>-u&lt;inch/mm/mil&gt;|--units=&lt;inch/mm/mil&gt;</b></dt> 
<dd>Use given unit for coordinates. Default to inches.</dd> 
<dt><b>-W&lt;WxH&gt;|--window_inch=&lt;WxH&gt;</b></dt> 
<dd>Window size in inches &lt;WxH&gt; for the exported image.</dd> 
<dt><b>-w&lt;WxH&gt;|--window=WxH&gt;</b></dt> 
<dd>Window size in pixels &lt;WxH&gt; for the exported image. Autoscales to fit if no resolution is specified (note that the default 72 DPI also changes in that case). If a resolution is specified, it will clip the image to this size.</dd> 
<dt><b>-x&lt;png/pdf/ps/svg/rs274x/drill&gt;|--export=&lt;png/pdf/ps/svg/rs274x/drill&gt;</b></dt> 
<dd>Export to a file and set the format for the output file.  </dd>
</dl> <h3>GTK Options</h3>
<p><b>--gtk-module=</b><i>MODULE</i> Load an additional GTK module</p>
<dl> 
<dt><b>--g-fatal-warnings</b></dt> 
<dd>Make all warnings fatal</dd> 
<dt><b>--gtk-debug=</b><i>FLAGS</i></dt> 
<dd>GTK debugging flags to set</dd> 
<dt><b>--gtk-no-debug=</b><i>FLAGS</i></dt> 
<dd>GTK debugging flags to unset</dd> 
<dt><b>--gdk-debug=</b><i>FLAGS</i></dt> 
<dd>GDK debugging flags to set</dd> 
<dt><b>--gdk-no-debug=</b><i>FLAGS</i></dt> 
<dd>GDK debugging flags to unset</dd> 
<dt><b>--display=</b><i>DISPLAY</i></dt> 
<dd>X display to use</dd> 
<dt><b>--sync</b></dt> 
<dd>Make X call synchronous</dd> 
<dt><b>--no-xshm</b></dt> 
<dd>Don't use X shared memory extension</dd> 
<dt><b>--name=</b><i>NAME</i></dt> 
<dd>Program name as used by the window manager</dd> 
<dt><b>--class=</b><i>CLASS</i></dt> 
<dd>Program class as used by the window manager  </dd>
</dl> <h2>GENERAL</h2>
<p>When you start gerbv you can give the files to be loaded on the command line, either as each file separated with a space or by using wildcards.</p>
<p>The user interface is graphical. Simply press and drag middle mouse button (scroll wheel) and the image will pan as you move the mouse. To manipulate a layer, right-click on one of the rightmost list items. That will bring up a pop-up menu where you can select what you want to do with that layer (reload file, change color, etc).</p>
<p>If you hold the mouse button over one the rightmost button a tooltips will show you the name of the file loaded on that layer.</p>
 <h2>ACTIVATION AND DEACTIVATION OF LAYERS</h2>
<p>You can load several files at one time. You can then turn displaying of the layers on and off by clicking on one of check boxes near the layer names.</p>
<p>You can also control this from the keyboard. Press Ctrl, enter the number on the layer you want activate/deactivate on the numerical keypad and then release the Ctrl key.</p>
 <h2>ALIGNING OF LAYERS</h2>
<p>You can align two layers by selected elements. Select one element on each of two layers and click Align layers from context menu.</p>
 <h2>ZOOMING</h2>
<p>Zooming can be handled by either menu choices, keypressing or mouse scroll wheel. If you press z you will zoom in and if you press Shift+z (i.e. Z) you will zoom out. Scroll wheel works if you enabled that in your X server and mapped it to button 4 and 5. You can make the image fit by pressing f (there is also a menu alternative for this). If Pan, Zoom, or Measure Tool is selected you can press right mouse button for zoom in, and if you press Shift and right mouse button you will zoom out.</p>
<p>You can also do zooming by outline. Select Zoom Tool, press mouse button, draw, release. The dashed line shows how the zooming will be dependent on the resolution of the window. The non-dashed outline will show what you actually selected. If you change your mind when started to mark outline, you can always abort by pressing escape. By holding down the Shift key when you press the mouse button, you will select an area where the point you started at will be the center of your selection.</p>
 <h2>MEASUREMENTS</h2>
<p>You can do measurement on the image displayed. Select Measure Tool, the cursor changes to a plus. By using left mouse button you can draw the lines that you want to measure. The result of the last measurement is also displayed on the statusbar. All measurements are in the drawing until you select other Tool. To measure distance between elements select two of them and switch to Measure Tool.</p>
<p>The statusbar shows the current mouse position on the layer in the same coordinates as in the file. I.e. if you have (0,0) in the middle of the image in the Gerber files, the statusbar will show (0,0) at the same place.</p>
 <h2>SUPERIMPOSING</h2>
<p>When you load several Gerber files, you can display them &quot;on top of each other&quot;, i.e. superimposing. The general way to display them are that upper layers cover the layers beneath, which is called copy (GTK+ terms).</p>
<p>The other ways selectable are and, or, xor and invert. They map directly to corresponding functions in GTK. In GTK they are described as: &quot;For colored images, only GDK_COPY, GDK_XOR and GDK_INVERT are generally useful. For bitmaps, GDK_AND and GDK_OR are also useful.&quot;</p>
 <h2>PROJECTS</h2>
<p>gerbv can also handle projects. A project consist of bunch of loaded layers with their resp. color and the background color. The easiest way to create a project is to load all files you want into the layer you want, set all the colors etc and do a &quot;Save Project As...&quot;.</p>
<p>You load a project either from the menu bar or by using the commandline switches -p or --project.</p>
<p>Currently there is a limit in that the project file must be in the same directory as the Gerber files to be loaded.</p>
 <h2>SCHEME</h2>
<p>The project files are simple Scheme programs that is interpreted by a built in Scheme interpreter. The Scheme interpreter is TinyScheme and needs a Scheme program called init.scm to initialize itself. The search path for init.scm is (in the following order) /usr/share/gerbv/scheme, the directory with the executable gerbv, the directory gerbv was invoked from and finally according to the environment variable GERBV_SCHEMEINIT.</p>
 <h2>TOOLS FILE</h2>
<p>Not every Excellon drill file is self-sufficient. Some CADs produce .drd files where tools are only referenced, but never defined (such as what diameter of the tool is.) Eagle CAD is one of such CADs, and there are more since many board houses require Tools files.</p>
<p>A Tools file is a plain text file which you create in an editor. Each line of the file describes one tool (the name and the diameter, in inches):</p>

<pre>	T01 0.024
	T02 0.040
	...</pre>
<p>These are the same tools (T01 etc.) that are used in the Drill file. A standard practice with Eagle is to create an empty Tools file, run the CAM processor, and the error report tells you which tools you &quot;forgot&quot;. Then you put these tools into the file and rerun the CAM processor.</p>
<p>You load a tool file by using the commandline switches -t or --tools. The file can have any name you wish, but Eagle expects the file type to be &quot;.drl&quot;, so it makes sense to keep it this way. Some board houses are still using CAM software from DOS era, so you may want to exercise caution before going beyond the 8.3 naming convention.</p>
<p>When <i>gerbv</i> reads the Tools file it also checks that there are no duplicate definitions of tools. This does happen from time to time as you edit the file by hand, especially if you, during design, add or remove parts from the board and then have to add new tools into the Tools file. The duplicate tools are a very serious error which will stop (HOLD) your board until you fix the Tools file and maybe the Excellon file. <i>gerbv</i> will detect duplicate tools if they are present, and will exit immediately to indicate such a fatal error in a very obvious way. A message will also be printed to standard error.</p>
<p>If your Excellon file does not contain tool definitions then <i>gerbv</i> will preconfigure the tools by deriving the diameter of the drill bit from the tool number. This is probably not what you want, and you will see warnings printed on the console.</p>
 <h2>PICK&amp;PLACE FILE</h2>
<p>Supported comma separated file (CSV) with fixed order of data:</p>

<pre>	# X,Y in mils.
	Designator,&quot;Description&quot;,&quot;Value&quot;,X,Y,&quot;Rotation (deg)&quot;,top/bottom
	or
	Designator,&quot;Footprint&quot;,&quot;Mid X&quot;,&quot;Mid Y&quot;,&quot;Ref X&quot;,&quot;Ref Y&quot;,
			&quot;Pad X&quot;,&quot;Pad Y&quot;,T/B,&quot;Rotation&quot;,&quot;Comment&quot;</pre>
<p>Units can be specified in format &quot;# X,Y in mils.&quot; or as suffix for X/Y-coordinates, i.e &quot;,10mil,&quot;. Supported units: in, mil, cmil, dmil, km, m, dm, cm, mm, um, nm.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt>GERBV_SCHEMEINIT</dt> 
<dd>Defines where the init.scm file is stored. Used by scheme interpreter, which is used by the project reader.  </dd>
</dl> <h2>AUTHOR</h2>
<pre>Stefan Petersen (spetm at users.sourceforge.net): Overall hacker and project leader
Andreas Andersson (e92_aan at e.kth.se): Drill file support and general hacking
Anders Eriksson (aenfaldor at users.sourceforge.net): X and GTK+ ideas and hacking
</pre> <h2>COPYRIGHT</h2>
<pre>Copyright ©  2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008 Stefan Petersen
This document can be freely redistributed according to the terms of the 
GNU General Public License version 2.0</pre>
