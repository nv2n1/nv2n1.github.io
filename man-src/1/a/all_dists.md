---
title: "all_dists(1)"
name: "all_dists"
section: "1"
letter: "a"
url: "/docs/linux/man/1-all_dists/"
description: "all_dists – Given a tree in Newick (*.nh) format, report distances"
---

<p>all_dists – Given a tree in Newick (*.nh) format, report distances</p> <h2>DESCRIPTION</h2>
<p>Given a tree in Newick (*.nh) format, report distances between all pairs of leaves. If multiple files are given, then distances are computed by averaging across models, and statistics describing the errors in the estimates are reported (can be useful for bootstrapping; see 'phyloBoot <b>--dump-mods</b>').</p> <h2>USAGE</h2>
<p>all_dists &lt;tree.nh&gt; [&lt;tree2.nh&gt; &lt;tree3.nh&gt;...]</p> <h2>OPTIONS</h2>
<p><b>--mod</b>, <b>-m</b></p>
<dl> 
 
<dd>Read from tree model (*.mod) file(s) instead of Newick file.</dd>
</dl>
<p><b>--tree</b>, <b>-t</b> &lt;file&gt;|&lt;string&gt;</p>
<dl> 
<dt>Use leaf names from given tree.</dt> 
<dd>Useful when primary files</dd>
<dd>use numbers rather than names.</dd></dl>
<p><b>--help</b>, <b>-h</b> Print this help message.</p>
