---

title: "transform(1)"
name: "transform"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transform/"
description: "transform – apply geometric transformations to the input."
---

<p>transform – apply geometric transformations to the input.</p>
 <h2>SYNOPSIS</h2>
<pre><code>transform [OPTIONS] &lt; file.gts</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>transform</b> command.</p>
 <h2>OPTIONS</h2>
<p>This program follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-r </b><i>ANGLE, </i><b>--rx=</b><i>ANGLE</i></dt> 
<dd>Rotate around x-axis (<i>ANGLE</i> in degrees).</dd> 
<dt><b>-m </b><i>ANGLE, </i><b>--ry=</b><i>ANGLE</i></dt> 
<dd>Rotate around y-axis.</dd> 
<dt><b>-m </b><i>ANGLE, </i><b>--rz=</b><i>ANGLE</i></dt> 
<dd>Rotate around z-axis.</dd> 
<dt><b>-s </b><i>FACTOR, </i><b>--scale=</b><i>FACTOR</i></dt> 
<dd>Scale by <i>FACTOR</i>.</dd> 
<dt><b>-R </b><i>FACTOR, </i><b>--sx=</b><i>FACTOR</i></dt> 
<dd>Scale x-axis by <i>FACTOR</i>.</dd> 
<dt><b>-M </b><i>FACTOR, </i><b>--sy=</b><i>FACTOR</i></dt> 
<dd>Scale y-axis by <i>FACTOR</i>.</dd> 
<dt><b>-N </b><i>FACTOR, </i><b>--sz=</b><i>FACTOR</i></dt> 
<dd>Scale z-axis by <i>FACTOR</i>.</dd> 
<dt><b>-t </b><i>V, </i><b>--tx=</b><i>V</i></dt> 
<dd>Translate of <i>V</i> along x-axis.</dd> 
<dt><b>-u </b><i>V, </i><b>--ty=</b><i>V</i></dt> 
<dd>Translate of <i>V</i> along y-axis.</dd> 
<dt><b>-w </b><i>V, </i><b>--tz=</b><i>V</i></dt> 
<dd>Translate of <i>V</i> along z-axis.</dd> 
<dt><b>-i</b>, <b>--revert</b></dt> 
<dd>Turn surface inside out.</dd> 
<dt><b>-o</b>, <b>--normalize</b></dt> 
<dd>Fit the resulting surface in a cube of size 1 centered at the origin.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print statistics about the surface.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>transform was written by Stephane Popinet &lt;popinet@users.sourceforge.net&gt;.</p>
<p>This manual page was written by Ruben Molina &lt;rmolina@udea.edu.co&gt;, for the Debian project (but may be used by others).</p>
