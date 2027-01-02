---
title: "drumstick-guiplayer(1)"
name: "drumstick-guiplayer"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drumstick-guiplayer/"
description: "drumstick-guiplayer – A Drumstick GUI utility for playing MIDI files."
---

<p>drumstick-guiplayer – A Drumstick GUI utility for playing MIDI files.</p> <h2>SYNOPSIS</h2>
<pre><code>drumstick-guiplayer [options...] [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>This program is a Drumstick example and utility program. You can use it to play Standard MIDI Files and Cakewalk WRK files with GUI controls.</p> <h2>ARGUMENTS</h2>
<p>The following arguments are optional:</p>
<p><b>FILE</b></p>
<p>The name of the input (mid/kar/wrk/rmi) file.</p>
<p><b>-p|--port=</b> client:port</p>
<p>MIDI Destination Port.</p>
<p><b>-h|--help</b></p>
<p>Prints a summary of the command-line options and exit.</p>
<p><b>-v|--version</b></p>
<p>Prints the program version number and exit.</p>
<p><b>-style=</b> style</p>
<p>sets the application GUI style. Possible values are motif, windows, and platinum. If you compiled Qt with additional styles or have additional styles as plugins these will be available to the <b>-style</b> command line option</p>
<p><b>-stylesheet=</b> stylesheet</p>
<p>sets the application styleSheet. The value must be a path to a file that contains the Style Sheet. Note: Relative URLs in the Style Sheet file are relative to the Style Sheet file's path.</p>
<p><b>-session=</b> session</p>
<p>restores the application from an earlier session.</p>
<p><b>-widgetcount</b></p>
<p>prints debug message at the end about number of widgets left undestroyed and maximum number of widgets existed at the same time</p>
<p><b>-reverse</b></p>
<p>sets the application's layout direction to <b>Qt::RightToLeft</b></p>
<p><b>-graphicssystem</b></p>
<p>sets the backend to be used for on-screen widgets and QPixmaps. Available options are raster and opengl.</p>
<p><b>-display</b> display</p>
<p>sets the X display (default is $DISPLAY).</p>
<p><b>-geometry</b> geometry</p>
<p>sets the client geometry of the first window that is shown.</p>
<p><b>-fn|-font</b> font</p>
<p>defines the application font. The font should be specified using an X logical font description.</p>
<p><b>-bg|-background</b> color</p>
<p>sets the default background color and an application palette (light and dark shades are calculated).</p>
<p><b>-fg|-foreground</b> color</p>
<p>sets the default foreground color.</p>
<p><b>-btn|-button</b> color</p>
<p>sets the default button color.</p>
<p><b>-name</b> name</p>
<p>sets the application name.</p>
<p><b>-title</b> title</p>
<p>sets the application title.</p>
<p><b>-visual TrueColor</b></p>
<p>forces the application to use a TrueColor visual on an 8-bit display.</p>
<p><b>-ncols</b> count</p>
<p>limits the number of colors allocated in the color cube on an 8-bit display, if the application is using the QApplication::ManyColor color specification. If count is 216 then a 6x6x6 color cube is used (i.e. 6 levels of red, 6 of green, and 6 of blue); for other values, a cube approximately proportional to a 2x3x1 cube is used.</p>
<p><b>-cmap</b></p>
<p>causes the application to install a private color map on an 8-bit display.</p>
<p><b>-im</b></p>
<p>sets the input method server (equivalent to setting the XMODIFIERS environment variable)</p>
<p><b>-inputstyle</b></p>
<p>defines how the input is inserted into the given widget, e.g., onTheSpot makes the input appear directly in the widget, while overTheSpot makes the input appear in a box floating over the widget and is not inserted until the editing is done.</p> <h2>LICENSE</h2>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or any later version published by the Free Software Foundation, considering as source code any files used for the production of this manpage.</p> <h2>SEE ALSO</h2>
<p><b>drumstick-drumgrid</b>(1), <b>drumstick-vpiano</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Pedro Lopez-Cabanillas</b> &lt;plcl@users.sf.net&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2024 Pedro Lopez-Cabanillas</p>
