---

title: "gts2oogl(1)"
name: "gts2oogl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gts2oogl/"
description: "gts2oogl – converts a GTS file to OOGL file format (Geomview)."
---

<p>gts2oogl – converts a GTS file to OOGL file format (Geomview).</p>
 <h2>SYNOPSIS</h2>
<pre><code>gts2oogl [OPTIONS] &lt; input.srf &gt; output.oogl</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gts2oogl</b> command.</p>
 <h2>OPTIONS</h2>
<p>This program follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-G</b>, <b>--gnuplot</b></dt> 
<dd>Writes isolines in gnuplot format.</dd> 
<dt><b>--component</b></dt> 
<dd>Color faces according to the component they belong too.</dd> 
<dt><b>--quality</b></dt> 
<dd>Color faces according to their quality.</dd> 
<dt><b>--area</b></dt> 
<dd>Color faces according to their area.</dd> 
<dt><b>--incomp</b></dt> 
<dd>Color incompatible faces.</dd> 
<dt><b>-f </b><i>VAL, </i><b>--fold=</b><i>VAL</i></dt> 
<dd>Color faces which make an angle smaller than <i>VAL</i> degrees with any of their neighbors.</dd> 
<dt><b>-t</b>, <b>--faces</b></dt> 
<dd>Output individual faces.</dd> 
<dt><b>--epv</b></dt> 
<dd>Color vertices according to number of edges per vertex.</dd> 
<dt><b>-H </b><i>C, </i><b>--height=</b><i>C</i></dt> 
<dd>Color vertices according to their <i>C</i> coordinate.</dd> 
<dt><b>-g</b>, <b>--gaussian</b></dt> 
<dd>Color vertices according to Gaussian curvature.</dd> 
<dt><b>-C</b>, <b>--curvature</b></dt> 
<dd>Color vertices according to mean curvature.</dd> 
<dt><b>--boundary</b></dt> 
<dd>Output boundary edges.</dd> 
<dt><b>-e </b><i>A, </i><b>--feature=</b><i>A</i></dt> 
<dd>Output `feature' edges defined by angle <i>A</i>.</dd> 
<dt><b>--non-manifold</b></dt> 
<dd>Output non-manifold edges.</dd> 
<dt><b>--duplicate</b></dt> 
<dd>Output duplicate edges.</dd> 
<dt><b>-i </b><i>N, </i><b>--isolines=</b><i>N</i></dt> 
<dd>Draw <i>N</i> isolines (levels of constant altitude).</dd> 
<dt><b>-I </b><i>L, </i><b>--isolines=</b><i>L</i></dt> 
<dd>Draw isoline at level <i>L</i>.</dd> 
<dt><b>--cmap=</b><i>FILE</i></dt> 
<dd>Load <i>FILE</i> as colormap.</dd> 
<dt><b>-m </b><i>VAL, </i><b>--min=</b><i>VAL</i></dt> 
<dd>Use <i>VAL</i> as minimum scaling value.</dd> 
<dt><b>-M </b><i>VAL, </i><b>--max=</b><i>VAL</i></dt> 
<dd>Use <i>VAL</i> as maximum scaling value.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Reverse colormap.</dd> 
<dt><b>-n</b>, <b>--nosurface</b></dt> 
<dd>Do not output surface.</dd> 
<dt><b>-F </b><i>C, </i><b>--flatten=</b><i>C</i></dt> 
<dd>Set <i>C</i> coordinate to average value.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display surface statistics.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>gts2oogl was written by Stephane Pipinet &lt;popinet@users.sourceforge.net&gt;.</p>
<p>This manual page was written by Ruben Molina &lt;rmolina@udea.edu.co&gt;, for the Debian project (but may be used by others).</p>
