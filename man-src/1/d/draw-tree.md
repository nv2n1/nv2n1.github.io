---
title: "draw-tree(1)"
name: "draw-tree"
section: "1"
letter: "d"
url: "/docs/linux/man/1-draw-tree/"
description: "draw-tree – Draw NEWICK (and some other) formatted files."
---

<p><b>draw-tree</b> - Draw NEWICK (and some other) formatted files.</p> <h2>SYNOPSIS</h2>
<pre><code>draw-tree [OPTIONS] tree file</code></pre><h2>DESCRIPTION</h2>
<p>Draw NEWICK (and some other) formatted files.</p> <h2>INPUT OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>Produce help message</dd> 
<dt><b>-W</b> <i>arg</i> (=8.5), <b>–width</b> <i>arg</i> (=8.5)</dt> 
<dd>Page width in inches</dd> 
<dt><b>-H</b> <i>arg</i> (=11), <b>–height</b> <i>arg</i> (=11)</dt> 
<dd>Page height in inches</dd> 
<dt><b>–file</b> <i>arg</i></dt> 
<dd>predicates to examine</dd> 
<dt><b>–output</b> <i>arg</i> (=pdf)</dt> 
<dd>Type of output to write: tree, topology, mtree, lengths, dot, ps, pdf, svg</dd> 
<dt><b>–out</b> <i>arg</i></dt> 
<dd>Output filename (without extension)</dd> 
<dt><b>–full</b></dt> 
<dd>Consider only full splits by collapsing any partial splits.</dd> 
<dt><b>–iterations</b> <i>arg</i> (=2)</dt> 
<dd>Number of iterations for layout algorithm</dd> 
<dt><b>–font-size</b> <i>arg</i> (=10)</dt> 
<dd>Font size for taxon names</dd> 
<dt><b>–angle_iterations</b> <i>arg</i> (=0)</dt> 
<dd>Number of iterations for layout algorithm with small-angle penalties</dd> 
<dt><b>–labels</b> <i>arg</i> (=horizontal)</dt> 
<dd>Are the names horizontal or angled?</dd> 
<dt><b>–collapse</b></dt> 
<dd>Give node lengths evenly to neighboring branches and zero the node lengths.</dd> 
<dt><b>–layout</b> <i>arg</i> (=graph)</dt> 
<dd>Layout method: graph, equal-angle, equal-daylight, etc.</dd> 
<dt><b>–greedy</b></dt> 
<dd>For equal-daylight layout: take as much daylight as possible?</dd> 
<dt><b>–tree-layout-initial</b></dt> 
<dd>Start an energy layout with positions from the equal-angle layout - only for multifurcating trees</dd> 
<dt><b>–no-shade</b></dt> 
<dd>For equal-daylight layout: reject rotations that shade other groups?</dd> 
<dt><b>–draw-clouds</b> <i>arg</i></dt> 
<dd>Draw wandering-ranges in MC trees as clouds.</dd> 
<dt><b>–seed</b> <i>arg</i></dt> 
<dd>Random seed</dd> 
<dt><b>–verbose</b></dt> 
<dd>Output more log messages on stderr.</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
