---
title: "d.mon(1)"
name: "d-mon"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-mon/"
description: "d.mon – Controls graphics display monitors from the command line."
---

<p><i></i><b>d.mon</b> - Controls graphics display monitors from the command line.</p> <h2>KEYWORDS</h2>
<p>display, graphics, monitors</p> <h2>SYNOPSIS</h2>
<p>d.mon d.mon --help d.mon [-lpcgsrtux] [start=string] [stop=string] [select=string] [width=value] [height=value] [resolution=value] [bgcolor=name] [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-l</b></dt> 
<dd>List running monitors and exit</dd> 
<dt><b>-p</b></dt> 
<dd>Print name of currently selected monitor and exit</dd> 
<dt><b>-c</b></dt> 
<dd>Print commands for currently selected monitor and exit</dd> 
<dt><b>-g</b></dt> 
<dd>Print path to support files of currently selected monitor and exit</dd> 
<dt><b>-s</b></dt> 
<dd>Do not automatically select when starting</dd> 
<dt><b>-r</b></dt> 
<dd>Release and stop currently selected monitor and exit</dd> 
<dt><b>-t</b></dt> 
<dd>Disable true colors</dd> 
<dt><b>-u</b></dt> 
<dd>Open output file in update mode <br/> Requires --overwrite flag</dd> 
<dt><b>-x</b></dt> 
<dd>Launch light-weight wx monitor without toolbars and statusbar <br/> Requires ’start=wx0-7’</dd> 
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
<dt><b>start</b>=<i>string</i></dt> 
<dd>Name of monitor to start <br/> Options: <i>wx0, wx1, wx2, wx3, wx4, wx5, wx6, wx7, png, ps, html, cairo</i></dd> 
<dt><b>stop</b>=<i>string</i></dt> 
<dd>Name of monitor to stop <br/> Options: <i>wx0, wx1, wx2, wx3, wx4, wx5, wx6, wx7, png, ps, html, cairo</i></dd> 
<dt><b>select</b>=<i>string</i></dt> 
<dd>Name of monitor to select <br/> Options: <i>wx0, wx1, wx2, wx3, wx4, wx5, wx6, wx7, png, ps, html, cairo</i></dd> 
<dt><b>width</b>=<i>value</i></dt> 
<dd>Width for display monitor if not set by GRASS_RENDER_WIDTH <br/> Default value: 720</dd> 
<dt><b>height</b>=<i>value</i></dt> 
<dd>Height for display monitor if not set by GRASS_RENDER_HEIGHT <br/> Default value: 480</dd> 
<dt><b>resolution</b>=<i>value</i></dt> 
<dd>Dimensions of display monitor versus current size <br/> Example: resolution=2 enlarge display monitor twice to 1280x960</dd> 
<dt><b>bgcolor</b>=<i>name</i></dt> 
<dd>Background color <br/> Either a standard color name, R:G:B triplet, or &quot;none&quot; <br/> Default: <i>white</i></dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file (when starting new monitor) <br/> Ignored for ’wx’ monitors</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.mon</i> allows the user to start, select, list, release, and stop available graphics monitors.</p> <h3>Starting a monitor</h3>
<p>In order to display on-screen GRASS graphics, the user must <b>start</b> and <b>select</b> a graphics monitor. By default, the <b>start</b> command actually runs two commands, to both start and select whatever monitor is named by the user. The user can get a list of running monitors by setting the <b>-l</b> flag on the command line. Note that some monitor drivers use environment <i>variables</i> or the specific <i>driver documentation</i>.</p>
<p>When a monitor is <i>started</i>, it is therefore also (automatically) <i>selected</i> for output, unless the <b>-s</b> flag is set by the user; the user can also explicitly <b>select</b> a monitor that has been started.</p>
<p>The desired monitor should be started once and need not be restarted unless it is stopped for some reason. A monitor may continue to run for any length of time, even when no GRASS session is being run.</p> <h3>Stopping a monitor</h3>
<p>A graphics monitor has two different types of status: monitor program <i>not running</i>, and monitor <i>running</i>. A monitor that has been started and/or selected will be listed as running; a monitor that has been stopped (or not started) will be listed as not running. The <b>-l</b> flag will list all currently running monitors.</p> <h3>Selecting a monitor</h3>
<p>When the user <i>starts</i> a monitor, it is also (automatically) <i>selected</i> for graphics output unless the user sets the <b>-s</b> flag. In order to use (direct graphics output to) a monitor, the user must <i>select</i> that monitor for use, either by simply starting the monitor without the <b>-s</b> flag or by explicitly selecting the monitor for output. Only running monitors can be selected for graphics output.</p>
<p>The user can run multiple graphics monitors by simply starting each of the graphics monitors the user wishes to direct output to.</p> <h3>Releasing (unselecting) a monitor</h3>
<p>Currently <i>selected</i> a monitor can be released by <b>-r</b> flag.</p> <h2>NOTES</h2>
<p><i>d.mon</i> is designed for interactive use. If non-interactive use is needed (e.g., in a script) set GRASS_RENDER_IMMEDIATE=png (or =cairo) and use the related environment variables to control output size etc.</p> <h2>EXAMPLES</h2> <h3>wx0 monitor</h3>
<p>To start the interactive <i>wxGUI map</i> <i>display</i>, run <br/>
</p>
<pre>d.mon start=wx0
</pre><p><i>Figure: The initialization of display monitor wx0</i> All subsequently displayed data will be rendered on monitor wx0. <br/>
</p>
<pre>g.region raster=elevation -p
d.rast map=elevation
</pre><p><i>Figure: The display wx0 showing an elevation raster map</i></p> <h3>CAIRO file renderer monitor</h3>
<p>A CAIRO monitor can be started (and selected) by <br/>
</p>
<pre>d.mon start=cairo output=out.pdf
</pre>
<p>From this moment on all displayed data will be rendered into file output.pdf.</p> <h3>List running monitors</h3>
<p>To list the currently running monitors, use <br/>
</p>
<pre>d.mon -l
List of running monitors:
wx0
cairo
</pre> <h3>Show currently selected monitor</h3>
<p>To identify the currently selected monitor, use <br/>
</p>
<pre>d.mon -p
cairo
</pre> <h3>Switching between monitors</h3>
<p>To switch back to interactive display mode, here to an earlier started and still running wxGUI monitor, use <br/>
</p>
<pre>d.mon select=wx0
</pre> <h3>Stopping a monitor</h3>
<p>To close the wxGUI monitor, run <br/>
</p>
<pre>d.mon stop=wx0
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>d.erase,</i> <i>d.redraw,</i> <i>d.rast,</i> <i>d.vect,</i> <i>d.frame</i> <i></i></p>
<p>See also list of variables for rendering, display drivers</p> <h2>AUTHOR</h2>
<p>Martin Landa, OSGeoREL, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: d.mon source code (history)</p>
<p>Latest change: Monday Nov 03 07:16:48 2025 in commit: c96796774942e46bbababcd652d3986d4e295665</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
