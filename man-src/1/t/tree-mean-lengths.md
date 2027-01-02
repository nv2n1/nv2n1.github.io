---
title: "tree-mean-lengths(1)"
name: "tree-mean-lengths"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tree-mean-lengths/"
description: "tree-mean-lengths – Compute the mean lengths for branches in the given topology."
---

<p><b>tree-mean-lengths</b> - Compute the mean lengths for branches in the given topology.</p> <h2>SYNOPSIS</h2>
<pre><code>tree-mean-lengths [OPTIONS] tree file1 [file2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Compute the mean lengths for branches in the given topology.</p> <h2>ALLOWED OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>produce help message</dd> 
<dt><b>-T</b> <i>arg</i>, <b>–tree</b> <i>arg</i></dt> 
<dd>tree to re-root</dd> 
<dt><b>–files</b> <i>arg</i></dt> 
<dd>tree samples to examine</dd> 
<dt><b>-s</b> <i>arg</i> (=0), <b>–skip</b> <i>arg</i> (=0)</dt> 
<dd>number of tree samples to skip</dd> 
<dt><b>-u</b> <i>arg</i>, <b>–until</b> <i>arg</i></dt> 
<dd>Read until this number of trees.</dd> 
<dt><b>–ignore</b> <i>arg</i></dt> 
<dd>Comma-separated taxa to remove</dd> 
<dt><b>–simple</b></dt> 
<dd>Ignore all branches not in the query tree</dd> 
<dt><b>-x</b> <i>arg</i> (=1), <b>–subsample</b> <i>arg</i> (=1)</dt> 
<dd>factor by which to sub-sample</dd> 
<dt><b>–var</b></dt> 
<dd>report standard deviation of branch lengths instead of mean</dd> 
<dt><b>–no-node-lengths</b></dt> 
<dd>ignore branches not in the specified topology</dd> 
<dt><b>–safe</b></dt> 
<dd>Don’t die if no trees match the topology</dd> 
<dt><b>–show-node-lengths</b></dt> 
<dd>Output special format</dd> 
<dt><b>-V</b>, <b>–verbose</b></dt> 
<dd>Output more log messages on stderr.</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
