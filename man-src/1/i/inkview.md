---

title: "inkview(1)"
name: "inkview"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inkview/"
description: "Inkview – an SVG viewer and slideshow program."
---

<p>Inkview – an SVG viewer and slideshow program.</p> <h2>SYNOPSIS</h2>
<p>"inkview [options] [filename ...]"</p><p>options:</p><pre><code>    -h, --help
    -V, --version
    -f, --fullscreen
    -r, --recursive
    -t, --timer=NUMBER
    -s, --scale=NUMBER
    -p, --preload</code></pre><h2>DESCRIPTION</h2>
<p><b>Inkview</b> is an <b>Scalable Vector Graphics (SVG)</b> viewer that can also be used for slideshows or presentations. One or more <b>FILES</b> or <b>FOLDERS</b> can be specified on the command-line for opening. Inkview will display all SVG files in the given order. Folders will be expanded to a list of contained SVG files.</p>
<p>You can also launch Inkview without any command-line arguments, which will bring up a file chooser that allows to select files and folders via a graphical user interface.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print Inkview version and build date (this is usually matches the Inkscape version).</dd> 
<dt><b>-f</b>, <b>--fullscreen</b></dt> 
<dd>Launch Inkview in fullscreen mode.</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>Search folders specified on the command line recursively for SVG files. This means all SVG files in all subfolders of the specified folder will be opened.</dd> 
<dt><b>-t</b>, <b>--timer=NUMBER</b></dt> 
<dd>Change to the next image every NUMBER seconds</dd> 
<dt><b>-s</b>, <b>--scale=NUMBER</b></dt> 
<dd>Show image scaled by a factor of NUMBER instead of using the file's native size.</dd> 
<dt><b>-p</b>, <b>--preload</b></dt> 
<dd>Preloads all SVG files. Inkview still needs to render images upon showing, however this option ensures all SVG files are already parsed and loaded into memory. This option can also be used to verify if all files can be opened properly, without having to cycle through all files manually.</dd>
</dl> <h2>KEYBINDINGS</h2>
<ul> <li>Left, Page Up, or Backspace: show previous image</li> <li>Right, Page Down, or Space: show next image</li> <li>Up, or Home: go to first image</li> <li>Down, or End: go to last image</li> <li>Return: show control window</li> <li>F11: toggle fullscreen mode</li> <li>Escape or Q: quit</li>
</ul> <h2>EXAMPLES</h2>
<p>Open two SVG files for viewing:</p>

<pre>    inkview file1.svg file2.svg
</pre>
<p>Open all SVG files in the examples folder shipped with Inkscape:</p>

<pre>    inkview B&lt;/usr/share&gt;/inkscape/examples
</pre>
<p>Launch a fullscreen slideshow that automatically changes to the next image every 5 seconds:</p>

<pre>    inkview --fullscreen --timer=5 [files/folders ...]
</pre> <h2>SEE ALSO</h2>
<p>inkscape</p>
<p>&lt;http://www.inkscape.org/&gt;</p> <h2>AUTHORS</h2>
<p>See <b><a href="/docs/linux/man/1-inkscape/">inkscape</a></b>(1)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p><b>Copyright (C)</b> 1999-2023 by Authors.</p>
<p><b>Inkscape</b> is free software; you can redistribute it and/or modify it under the terms of the GPL version 3 or later.</p>
