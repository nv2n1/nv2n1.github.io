---
title: "PTcrop(1)"
name: "ptcrop"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptcrop/"
description: "PTcrop – Crop TIFF images"
---

<p>PTcrop – Crop TIFF images</p> <h2>SYNOPSIS</h2>
<pre><code>PTcrop [options] tiff_file(s)</code></pre><h2>DESCRIPTION</h2>
<p><b>PTcrop</b> is a command-line tool that crops a TIFF image to its bounding rectangle, preserving its original dimensions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b> <i>prefix</i></dt> 
<dd>Prefix for output files (defaults to <i>cropped%4d</i>).</dd> 
<dt><b>-f</b></dt> 
<dd>Force processing: Overwrite output files if they exists (use with care).</dd> 
<dt><b>-x</b></dt> 
<dd>Delete source files (use with care).</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet run</dd> 
<dt><b>-h</b></dt> 
<dd>Output help summary.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>PTuncrop</b>(1)</p> <h2>AUTHORS</h2>
<p>Panorama Tools was originally created by Professor Helmut Dersch, it's now maintained by Bruno Postle &lt;bruno@postle.net&gt;.</p>
<p>PTcrop was written by Daniel M German &lt;dmgerman@uvic.ca&gt;.</p>
<p>This manpage was written by Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt; and is licensed under the same terms as the libpano13 package itself.</p>
