---
title: "gmk_msh(1)"
name: "gmk_msh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmk_msh/"
description: "gmk_msh – create source graph from source mesh"
---

<p><b>gmk_msh </b>- create source graph from source mesh <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>gmk_msh [options] [mfile] [gfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gmk_msh</b> program creates a source graph from a source mesh. The vertices of the graph are the nodes of the mesh, and all mesh elements are turned into cliques, that is, there exists an edge between two vertices in the graph if there exists at least an element in the mesh which comprises the two associated nodes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Create a source graph brol.grf from a source mesh brol.msh:</p>

<pre>    $ gmk_msh brol.msh brol.grf
</pre> <h2>SEE ALSO</h2>
<p>dgmap (1), <b>dgord</b>(1), <b>gbase</b>(1), <b>gmap</b>(1), <b>gord</b>(1), <b>gtst</b>(1), <b>mmk_m2</b>(1), <b>mord</b>(1), <b>mcv</b>(1), <b>mtst</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
