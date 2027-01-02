---
title: "PTmasker(1)"
name: "ptmasker"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptmasker/"
description: "PTmasker – Compute stitching masks"
---

<p>PTmasker – Compute stitching masks</p> <h2>SYNOPSIS</h2>
<pre><code>PTmasker [options] tiff_file(s)</code></pre><h2>DESCRIPTION</h2>
<p><b>PTmasker</b> computes stitching masks. It implements the ability to increase depth-of-field by stacking images.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b> <i>prefix</i></dt> 
<dd>Prefix for output files (defaults to <i>masked%4d</i>).</dd> 
<dt><b>-e</b> <i>feather</i></dt> 
<dd>Size of the feather (defaults to zero).</dd> 
<dt><b>-f</b></dt> 
<dd>Force processing (do not stop on warnings).</dd> 
<dt><b>-x</b></dt> 
<dd>Delete source files (use with care).</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet run.</dd> 
<dt><b>-h</b></dt> 
<dd>Output help summary.</dd> 
<dt><b>-z</b></dt> 
<dd>Enable Extended depth of field.</dd> 
<dt><b>-m</b></dt> 
<dd>Focus estimation mask type.</dd>
</dl> <dl> 
<dt>0 hard-edged masks, mutually exclusive</dt> 
 
<dt>1 hard-edged masks, stack of nested masks</dt> 
 
<dt>2 blended masks, stack of nested masks</dt> 

</dl> <p>2 is default and strongly recommended: This option includes a smoothing computation that seems to help a lot.</p> <dl> 
<dt><b>-w</b> <i>integer</i></dt> 
<dd>Focus estimation window size. Only available if -z. <p>Recommended value is 0.51001114526f image width, e.g. 4 pixels for an 800-pixel image.</p> <p>Computation cost for focus estimation increases proportional to N^2. Defaults to w4.</p> </dd> 
<dt><b>-s</b> <i>integer</i></dt> 
<dd>Smoothing window size. Only available if -z. <p>Recommended value is 0.50f image width, e.g. 4 pixels for an 800-pixel image.</p> <p>Computation cost for focus estimation increases proportional to N^2. Defaults to w4.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Panorama Tools was originally created by Professor Helmut Dersch, it's now maintained by Bruno Postle &lt;bruno@postle.net&gt;.</p>
<p>PTmasker was written by Daniel M German &lt;dmgerman@uvic.ca&gt;.</p>
<p>This manpage was written by Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt; and is licensed under the same terms as the libpano13 package itself.</p>
