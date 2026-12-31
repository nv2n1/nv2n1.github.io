---

title: "happrox(1)"
name: "happrox"
section: "1"
letter: "h"
url: "/docs/linux/man/1-happrox/"
description: "happrox – returns a simplified triangulation of a set of points using algorithm III of Garland and Heckbert (1995)."
---

<p>happrox – returns a simplified triangulation of a set of points using algorithm III of Garland and Heckbert (1995).</p>
 <h2>SYNOPSIS</h2>
<pre><code>happrox [OPTIONS] &lt; [input.pgm|input] &gt; output.gts</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>happrox</b> command.</p>
 <h2>OPTIONS</h2>
<p>This program follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-n </b><i>N, </i><b>--number=</b><i>N</i></dt> 
<dd>Stop the refinement process if the number of vertices is larger than <i>N</i>.</dd> 
<dt><b>-c </b><i>C, </i><b>--cost=</b><i>C</i></dt> 
<dd>Stop the refinement process if the cost of insertion of a vertex is smaller than <i>C</i>.</dd> 
<dt><b>-f</b>, <b>--flat</b></dt> 
<dd>Input is a flat file with three x,y,z columns (default is PGM file).</dd> 
<dt><b>-r </b><i>Z, </i><b>--relative=</b><i>Z</i></dt> 
<dd>Use relative height cost for all heights larger than <i>Z</i>.</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>Keep enclosing triangle.</dd> 
<dt><b>-C</b>, <b>--closed</b></dt> 
<dd>Close the surface.</dd> 
<dt><b>-l</b>, <b>--log</b></dt> 
<dd>Log evolution of cost.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display surface statistics.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>happrox was written by Stephane Popinet &lt;popinet@users.sourceforge.net&gt;.</p>
<p>This manual page was written by Ruben Molina &lt;rmolina@udea.edu.co&gt;, for the Debian project (but may be used by others).</p>
