---
title: "PTuncrop(1)"
name: "ptuncrop"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptuncrop/"
description: "PTuncrop – Uncrop TIFF images"
---

<p>PTuncrop – Uncrop TIFF images</p> <h2>SYNOPSIS</h2>
<pre><code>PTuncrop [options] input_file output_file</code></pre><h2>DESCRIPTION</h2>
<p><b>PTuncrop</b> does the opposite of <b>PTcrop</b>: it takes a cropped file and creates an uncropped one.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b> <i>prefix</i></dt> 
<dd>Prefix for output files (defaults to <i>uncropped%4d</i>).</dd> 
<dt><b>-f</b></dt> 
<dd>Force processing: Overwrite output file if it exists.</dd> 
<dt><b>-x</b></dt> 
<dd>Delete source files (use with care).</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet run.</dd> 
<dt><b>-q</b></dt> 
<dd>Output help summary.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>PTcrop</b>(1)</p> <h2>AUTHORS</h2>
<p>Panorama Tools was originally created by Professor Helmut Dersch, it's now maintained by Bruno Postle &lt;bruno@postle.net&gt;.</p>
<p>PTuncrop was written by Daniel M German &lt;dmgerman@uvic.ca&gt;.</p>
<p>This manpage was written by Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt; and is licensed under the same terms as the libpano13 package itself.</p>
