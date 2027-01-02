---
title: "draw_tree(1)"
name: "draw_tree"
section: "1"
letter: "d"
url: "/docs/linux/man/1-draw_tree/"
description: "draw_tree – Produces a simple postscript rendering of a tree"
---

<p>draw_tree – Produces a simple postscript rendering of a tree</p> <h2>SYNOPSIS</h2>
<pre><code>draw_tree [-dbvs] &lt;tree.nh&gt;|&lt;tree.mod&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>&lt;tree_fname&gt;</dt> 
<dd>(Required) File name of tree (expected to be in Newick format, unless filename ends with '.mod', in which case expected to be a tree model file).</dd> 
<dt><b>-d</b></dt> 
<dd>Print &quot;diagonal&quot; branches, instead of &quot;right-angle&quot; or &quot;square&quot; ones (produces a &quot;cladogram&quot;, as opposed to a &quot;phenogram&quot;). This option implies <b>-s</b>.</dd> 
<dt><b>-b</b></dt> 
<dd>Suppress branch lengths.</dd> 
<dt><b>-v</b></dt> 
<dd>Vertical layout.</dd> 
<dt><b>-s</b></dt> 
<dd>Don't draw branches to scale.</dd>
</dl>
