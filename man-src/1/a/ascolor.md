---
title: "ascolor(1)"
name: "ascolor"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ascolor/"
description: "ascolor – create color schemes for AfterStep"
---

<p>ascolor – create color schemes for AfterStep</p> <h2>SYNOPSIS</h2>
<pre><code>ascolor [-b|--base-color color] [-a|--angle angle] [-f|--file file] [-s|--string xmlstring] [-i|--save-image file] [-t|--type type] [-c|--compress level] [-o|--output file] [-n|--no-display] [-r|--root-window] [-h|--help] [-v|--version] [-V|--verbose] [-D|--debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>ascolor</b> is a simple GUI to create color schemes for AfterStep. <b>ascolor</b> writes the result into a file named color scheme in current directory or in the directory given with <b>-o</b> option (see below).</p>
<p>There are 4 parameters to the color scheme: Angle, Hue, Saturation and Value. Pressing arrow keys in <b>ascolor</b> window will change the currently selected parameter. To select parameter press <i>'a'</i>, <i>'h'</i>, <i>'s'</i> or <i>'v'</i> keys.</p>
<p><b>ascolor</b> will also create <i>.mini</i> file suitable to be used as minipixmap in the AfterStep menu.</p>
<p>Rename and copy both <i>colorscheme</i> and <i>.mini</i> files into <i>~/.afterstep/colorschemes</i> directory and refresh AfterStep menu. New entry should show up. Select it to apply new color scheme.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <b>--base_color</b> color</dt> 
<dd>base color to use</dd> 
<dt><b>-a</b> <b>--angle</b> angle</dt> 
<dd>initial angle</dd> 
<dt><b>-f</b> <b>--file</b> file</dt> 
<dd>an XML file to use as input</dd> 
<dt><b>-s</b> <b>--string</b> xmlstring</dt> 
<dd>an XML string to use as input</dd> 
<dt><b>-i</b> <b>--save-image</b> file</dt> 
<dd>save image to given file</dd> 
<dt><b>-t</b> <b>--type</b> type</dt> 
<dd>type of image to save</dd> 
<dt><b>-c</b> <b>--compress</b> level</dt> 
<dd>compression level of image</dd> 
<dt><b>-o</b> <b>--output</b> file</dt> 
<dd>output to file</dd> 
<dt><b>-n</b> <b>--no-display</b></dt> 
<dd>do not display the GUI</dd> 
<dt><b>-r</b> <b>--root-window</b></dt> 
<dd>draw result image on root window</dd> 
<dt><b>-z</b> <b>--default-scheme</b></dt> 
<dd>use color and angle from default scheme</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-V</b> <b>--verbose</b></dt> 
<dd>increase verbosity</dd> 
<dt><b>-D</b> <b>--debug</b></dt> 
<dd>show debug messages</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>afterstep</b>(1x).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Robert Luberda &lt;robert@debian.org&gt;, using <b><a href="/docs/linux/man/1-help2man/">help2man</a></b>(1) program, for the Debian GNU/Linux system (but may be used by others).</p>
