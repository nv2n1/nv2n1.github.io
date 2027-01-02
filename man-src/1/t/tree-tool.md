---
title: "tree-tool(1)"
name: "tree-tool"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tree-tool/"
description: "tree-tool – Perform various operations on Newick trees."
---

<p><b>tree-tool</b> - Perform various operations on Newick trees.</p> <h2>SYNOPSIS</h2>
<pre><code>tree-tool tree-file [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Perform various operations on Newick trees.</p> <h2>GENERAL OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>produce help message</dd> 
<dt><b>-V</b>, <b>–verbose</b></dt> 
<dd>Output more log messages on stderr.</dd>
</dl> <h2>MODIFICATION OPTIONS:</h2>
<dl> 
<dt><b>–prune</b> <i>arg</i></dt> 
<dd>Comma-separated taxa to remove</dd> 
<dt><b>–root</b></dt> 
<dd>Find a root position</dd> 
<dt><b>–resolve</b></dt> 
<dd>Resolve polytomies</dd> 
<dt><b>–remove-root-branch</b></dt> 
<dd>Remove single branch from root.</dd> 
<dt><b>–remove-root-branches</b></dt> 
<dd>Ensure root is not a tip.</dd> 
<dt><b>–remove-knuckles</b></dt> 
<dd>Remove degree-2 nodes.</dd> 
<dt><b>–scale</b> <i>arg</i></dt> 
<dd>Scale branch-lengths by factor</dd> 
<dt><b>–strip-internal-names</b></dt> 
<dd>Remove internal node names</dd> 
<dt><b>–name-all-nodes</b></dt> 
<dd>Add node names</dd>
</dl> <h2>OUTPUT OPTIONS:</h2>
<dl> 
<dt><b>–length</b></dt> 
<dd>Report the total tree length</dd> 
<dt><b>–diameter</b></dt> 
<dd>Report the tree diameter</dd> 
<dt><b>–count-leaves</b></dt> 
<dd>Show the number of leaves</dd> 
<dt><b>–count-nodes</b></dt> 
<dd>Show the number of nodes</dd> 
<dt><b>–show-leaves</b></dt> 
<dd>Show the leaf names</dd> 
<dt><b>–show-nodes</b></dt> 
<dd>Show the node names</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
