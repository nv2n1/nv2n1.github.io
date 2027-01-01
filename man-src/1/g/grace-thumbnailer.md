---
title: "grace-thumbnailer(1)"
name: "grace-thumbnailer"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grace-thumbnailer/"
description: "grace – command line interface xmgrace – full-featured GUI mode gracebat - batch mode - print and exit"
---

<p>grace – command line interface <br/> xmgrace - full-featured GUI mode <br/> gracebat - batch mode - print and exit</p>
 <h2>DESCRIPTION</h2>
<p>Grace is a WYSIWYG tool to make two-dimensional plots of scientific data.</p>
 <h2>SYNOPSIS</h2>
<pre><code>grace [ option | filename ]...
xmgrace [ option | filename ]...
gracebat [ option | filename ]...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-autoscale </b><i>x|y|xy|none</i></dt> 
<dd>Set autoscale type</dd> 
<dt><b>-barebones </b></dt> 
<dd>Turn off all toolbars</dd> 
<dt><b>-batch </b><i>file</i></dt> 
<dd>Execute batch <i>file</i> on start up (i.e., after all other options have been processed and the UI initialized)</dd> 
<dt><b>-block </b><i>file</i></dt> 
<dd>Assume the data <i>file</i> is block data</dd> 
<dt><b>-bxy </b><i>x:y:etc.</i></dt> 
<dd>Form a set from the current block data set using the current set type from columns given in the argument</dd> 
<dt><b>-datehint </b><i>iso|european|us|days|seconds|nohint</i></dt> 
<dd>Set the hint for dates analysis</dd> 
<dt><b>-dpipe </b><i>descriptor</i></dt> 
<dd>Read data from descriptor on startup</dd> 
<dt><b>-fixed </b><i>width height</i></dt> 
<dd>Set canvas size fixed to width*height</dd> 
<dt><b>-free</b></dt> 
<dd>Use free page layout</dd> 
<dt><b>-graph </b><i>number</i></dt> 
<dd>Set the current graph number</dd> 
<dt><b>-graphtype </b><i>xy|chart|fixed|polar|pie</i></dt> 
<dd>Set the type of the current graph</dd> 
<dt><b>-hardcopy</b></dt> 
<dd>No interactive session, just print and quit</dd> 
<dt><b>-hdevice </b><i>device_name</i></dt> 
<dd>Set default hardcopy device. See <b>xmgrace -version</b> for a list of supported devices.</dd> 
<dt><b>-install</b></dt> 
<dd>Install private colormap</dd> 
<dt><b>-legend load</b></dt> 
<dd>Turn the graph legend on</dd> 
<dt><b>-log </b><i>x|y|xy</i></dt> 
<dd>Set the axis scaling of the current graph to logarithmic</dd> 
<dt><b>-maxpath </b><i>length</i></dt> 
<dd>Set the maximal drawing path length</dd> 
<dt><b>-mono</b></dt> 
<dd>Run grace in monochrome mode (affects the display only)</dd> 
<dt><b>-netcdf </b><i>file</i></dt> 
<dd>Assume data file is in netCDF format. This option is present only if the netCDF support was compiled in</dd> 
<dt><b>-netcdfxy </b><i>X_var Y_var</i></dt> 
<dd>If -netcdf was used previously, read from the netCDF file X_var and Y_var variables and create a set. If X_var is &quot;null&quot; then load the index of Y to X. This option is present only if the netCDF support was compiled in</dd> 
<dt><b>-noask</b></dt> 
<dd>Assume the answer is yes to all requests, if the operation would overwrite a file, grace will do so without prompting</dd> 
<dt><b>-noinstall</b></dt> 
<dd>Don't use private colormap</dd> 
<dt><b>-noprint</b></dt> 
<dd>In batch mode, do not print</dd> 
<dt><b>-nosafe</b></dt> 
<dd>Disable safe mode</dd> 
<dt><b>-nosigcatch</b></dt> 
<dd>Don't catch signals</dd> 
<dt><b>-npipe </b><i>file</i></dt> 
<dd>Read data from named pipe on startup</dd> 
<dt><b>-nxy </b><i>file</i></dt> 
<dd>Assume data file is in X Y1 Y2 Y3 ... format</dd> 
<dt><b>-param </b><i>file</i></dt> 
<dd>Load parameters from <i>file</i> to the current graph</dd> 
<dt><b>-pexec </b><i>string</i></dt> 
<dd>Interpret string as a parameter setting</dd> 
<dt><b>-pipe</b></dt> 
<dd>Read data from stdin on startup</dd> 
<dt><b>-printfile </b><i>file</i></dt> 
<dd>Save print output to <i>file</i></dd> 
<dt><b>-remove</b></dt> 
<dd>Remove data file(s) after read</dd> 
<dt><b>-results </b><i>file</i></dt> 
<dd>Write results of some data manipulations to <i>file</i></dd> 
<dt><b>-rvideo</b></dt> 
<dd>Exchange the color indices for black and white</dd> 
<dt><b>-safe</b></dt> 
<dd>Run in the safe mode (default)</dd> 
<dt><b>-saveall </b><i>file</i></dt> 
<dd>Save all to <i>file</i></dd> 
<dt><b>-seed </b><i>value</i></dt> 
<dd>Integer seed for random number generator</dd> 
<dt><b>-settype </b><i>xy|xydx|...</i></dt> 
<dd>Set the type of the next data file</dd> 
<dt><b>-source </b><i>disk|pipe</i></dt> 
<dd>Source type of next data file</dd> 
<dt><b>-timer </b><i>delay</i></dt> 
<dd>Set allowed time slice for real time inputs to <i>delay</i> ms</dd> 
<dt><b>-timestamp</b></dt> 
<dd>Add timestamp to plot</dd> 
<dt><b>-version</b></dt> 
<dd>Show the program version, registered devices and build time configuration information. <p>[DEBIAN] Direct PDF output has been disabled since the PDF library is not free software. There is an easy workaround - just use the epstopdf script from the texlive-font-utils package.</p> </dd> 
<dt><b>-viewport </b><i>xmin ymin xmax ymax</i></dt> 
<dd>Set the viewport for the current graph</dd> 
<dt><b>-wd </b><i>path</i></dt> 
<dd>Set the working directory</dd> 
<dt><b>-world </b><i>xmin ymin xmax ymax</i></dt> 
<dd>Set the world coordinates for the current graph</dd> 
<dt><b>-usage|-help</b></dt> 
<dd>This message  </dd>
</dl> <h2>RESOURCES</h2>
<dl> 
<dt>When run in the GUI mode, the interface is a subject to X resource settings.</dt> 
<dd>Please refer to the User's Guide for a list of important ones.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GRACE_HOME</b></dt> 
<dd>Specifies the directory where the Grace docs and libs are stored. Default is <b>/usr/local/grace</b></dd> 
<dt><b>GRACE_HELPVIEWER</b></dt> 
<dd>The shell command to run an HTML viewer for on-line browsing of the help documents. Must include at least one instance of &quot;%s&quot; which will be replaced with the actual URL by Grace. Default is <b>mozilla %s</b></dd> 
<dt><b>GRACE_EDITOR</b></dt> 
<dd>Specifies the editor which is used to edit sets. Default is <b>xterm -e vi</b></dd> 
<dt><b>GRACE_PRINT_CMD</b></dt> 
<dd>The print command.</dd> 
<dt><b>GRACE_FFTW_RAM_WISDOM</b></dt> 
<dd>and <b>GRACE_FFTW_WISDOM_FILE</b> A flag (0 or 1) and a file name which determine whether a FFT should use `wisdom' when using the FFTW libraries.  </dd>
</dl> <h2>FILES</h2>
<p>In many cases, when Grace needs to access a file given with a relative <i>pathname</i>, it searches for the file along the following path: <br/> <i> ./pathname:./.grace/pathname:~/.grace/pathname:$GRACE_HOME/pathname</i></p>
<p>The following files are of a special importance:</p>
<p><b>gracerc</b> - init file loaded upon start up.</p>
<p><b>templates/Default.agr</b> - the default template, loaded whenever a new project is started.</p>
<p><b>fonts/FontDataBase</b> - the file responsible for font configuration.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-grconvert/">grconvert</a>(1), X(1) [or <a href="/docs/linux/man/1-xorg/">Xorg</a>(1)], Grace User's Guide</p>
 <h2>HOME PAGE</h2>
<p>http://plasma-gate.weizmann.ac.il/Grace/</p>
 <h2>BUGS</h2>
<p>The best way to submit a bug report is using the &quot;Help/Comments&quot; menu entry. Alternatively, see the home page.</p>
 <h2>AUTHORS</h2>
<p><b>Grace</b> is derived from <b>ACE/gr</b> (a.k.a <b>Xmgr</b> ) written by Paul J Turner. From version number 4.00, the development was taken over by a team of volunteers under the coordination of Evgeny Stambulchik.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991-1995 Paul J Turner, Portland, OR <br/> Copyright (c) 1996-2007 Grace Development Team</p>
 <h2>LICENSE</h2>
<p>The program is distributed under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
