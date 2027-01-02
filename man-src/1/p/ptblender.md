---
title: "PTblender(1)"
name: "ptblender"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptblender/"
description: "PTblender – Colour and brightness correction of panoramas"
---

<p>PTblender – Colour and brightness correction of panoramas</p> <h2>SYNOPSIS</h2>
<pre><code>PTblender [options] tiff_file(s)</code></pre><h2>DESCRIPTION</h2>
<p><b>PTblender</b> is a command-line tool that only implements the colour and brightness correction functionality of <b>PTmender</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b> <i>prefix</i></dt> 
<dd>Prefix for output filename. Defaults to <i>blended%4d</i>.</dd> 
<dt><b>-k</b> <i>index</i></dt> 
<dd>Index of the image to use as a reference (0-based, defaults to 0).</dd> 
<dt><b>-t</b> <i>[0,1,2]</i></dt> 
<dd>Type of colour correction: 0 full (default), 1 brightness only, 2 colour only.</dd> 
<dt><b>-c</b></dt> 
<dd>Output curves smooth (output one per each corrected file).</dd> 
<dt><b>-m</b></dt> 
<dd>Output curves arbitrary map (output one per each corrected file).</dd> 
<dt><b>-f</b></dt> 
<dd>Force processing (ignore warnings).</dd> 
<dt><b>-x</b></dt> 
<dd>Delete source files (use with care).</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet run.</dd> 
<dt><b>-h</b></dt> 
<dd>Output help summary.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://wiki.panotools.org/PTblender&gt;, <b>PTmender</b>(1)</p> <h2>AUTHORS</h2>
<p>Panorama Tools was originally created by Professor Helmut Dersch, it's now maintained by Bruno Postle &lt;bruno@postle.net&gt;.</p>
<p>PTblender was written by Daniel M German &lt;dmgerman@uvic.ca&gt;.</p>
<p>This manpage was written by Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt; and is licensed under the same terms as the libpano13 package itself.</p>
