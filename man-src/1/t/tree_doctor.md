---
title: "tree_doctor(1)"
name: "tree_doctor"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tree_doctor/"
description: "tree_doctor – Scale, prune, merge, and otherwise tweak phylogenetic trees."
---

<p>tree_doctor – Scale, prune, merge, and otherwise tweak phylogenetic trees.</p> <h2>DESCRIPTION</h2>
<p>Scale, prune, merge, and otherwise tweak phylogenetic trees. Expects input to be a tree model (.mod) file unless filename ends with '.nh' or <b>-n</b> option is used, in which case it will be expected to be a tree file in Newick format.</p> <h2>USAGE</h2>
<p>tree_doctor [OPTIONS] &lt;file.mod&gt;|&lt;file.nh&gt;</p> <h2>OPTIONS</h2>
<p><b>--prune</b>, <b>-p</b> &lt;list&gt; Remove all leaves whose names are included in the given list (comma-separated), then remove nodes and combine branches to restore as a complete binary tree (i.e., with each node having zero children or two children). This option is applied *before* all other options.</p>
<p><b>--prune-all-but</b>, <b>-P</b> &lt;list&gt;</p>
<dl> 
 
<dd>Like <b>--prune</b>, but remove all leaves *except* the ones specified.</dd>
</dl>
<p><b>--get-subtree</b>, <b>-g</b> &lt;node_name&gt; Like <b>--prune</b>, but remove all leaves who are not descendants of node. (Note: implies <b>--name-ancestors</b> if given node not explicitly named in input tree)</p>
<p><b>--rename</b>, <b>-r</b> &lt;mapping&gt; Rename leaves according to the given mapping. The format of &lt;mapping&gt; must be: &quot;oldname1 -&gt; newname1 ; oldname2 -&gt; newname2 ; ...&quot;. This option is applied *after* all other options (i.e., old names will be used for <b>--prune</b>, <b>--merge</b>, etc.)</p>
<p><b>--scale</b>, <b>-s</b> &lt;factor&gt;</p>
<dl> 
 
<dd>Scale all branches by the specified factor.</dd>
</dl>
<p><b>--name-ancestors</b>, <b>-a</b></p>
<dl> 
<dt>Ensure names are assigned to all ancestral nodes.</dt> 
<dd>If a node</dd>
<dd>is unnamed, create a name by concatenating the names of a leaf from its left subtree and a leaf from its right subtree.</dd></dl>
<p><b>--label-subtree</b>, <b>-L</b> &lt;node[+]:label&gt; Add a label to the subtree of the named node. If the node name</p>
<dl> 
 
<dd>is followed by a &quot;+&quot; sign, then the branch leading to that node is included in the subtree. This may be used multiple times to add more than one label, though a single branch may have only one label. <b>--label-subtree</b> and <b>--label-branches</b> options are parsed in the order given, so that later uses may override earlier ones. Labels are applied *after* all pruning, re-rooting, and re-naming options are applied.</dd>
</dl>
<p><b>--label-branches</b>, <b>-l</b> &lt;branch1,branch2,...:label&gt;</p>
<dl> 
<dt>Add a label to the branches listed.</dt> 
<dd>Branches are named by the name</dd> 
<dt>of the node which descends from that branch.</dt> 
<dd>See <b>--label-subtree</b></dd>
<dd>above for more information.</dd></dl>
<p><b>--tree-only</b>, <b>-t</b> Output tree only in Newick format rather than complete tree model.</p>
<p><b>--no-branchlen</b>, <b>-N</b> (Implies <b>--tree-only</b>). Output only topology in Newick format.</p>
<p><b>--dissect</b>, <b>-d</b> In place of ordinary output, print a description of the id, name, parent, children, and distance to parent for each node of the tree. Sometimes useful for debugging. Can be used with other options.</p>
<p><b>--branchlen</b>, <b>-b</b></p>
<dl> 
 
<dd>In place of ordinary output, print the total branch length of the tree that would have been printed.</dd>
</dl>
<p><b>--depth</b>, <b>-D</b> &lt;node_name&gt; In place of ordinary output, report distance from named node to root</p>
<p><b>--reroot</b>, <b>-R</b> &lt;node_name&gt;</p>
<dl> 
 
<dd>Reroot tree at internal node with specified name.</dd>
</dl>
<p><b>--subtree</b>, <b>-S</b> &lt;node_name&gt; (for use with <b>--scale</b>) Alter only the branches in the subtree beneath the specified node.</p>
<p><b>--with-branch</b>, <b>-B</b> &lt;node_name&gt;</p>
<dl> 
 
<dd>(For use with <b>--reroot</b> or <b>--subtree</b>) include branch above specified node with subtree beneath it.</dd>
</dl>
<p><b>--merge</b>, <b>-m</b> &lt;file2.mod&gt; | &lt;file2.nh&gt; Merge with another tree model or tree. The primary model (&lt;file.mod&gt;) must have a subset of the species (leaves) in the secondary model (&lt;file2.mod&gt;), and the primary tree must be a proper subtree of the secondary tree (i.e., the subtree of the secondary tree beneath the LCA of the species in the primary tree must equal the primary tree in terms of topology and species names). If a full tree model is given for the secondary tree, only the tree will be considered. The merged tree model will have the rate matrix, equilibrium frequencies, and rate distribution of the primary model, but a merged tree that includes all species from both models. The trees will be merged by first scaling the secondary tree such that the subtree corresponding to the primary tree has equal overall length to the primary tree, then combining the primary tree with the non-overlapping portion of the secondary tree. The names of matching species (leaves) must be exactly equal.</p>
<p><b>--extrapolate</b>, <b>-e</b> &lt;phylog.nh&gt; | default Extrapolate to a larger set of species based on the given phylogeny (Newick-format). The primary tree must be a subtree of the phylogeny given in &lt;phylog.nh&gt;, but it need not be a &quot;proper&quot; subtree (see <b>--merge</b>). A copy will be created of the larger phylogeny then scaled such that the total branch length of the subtree corresponding to the primary tree equals the total branch length of the primary tree; this new version will then be used in place of the primary tree. If the string &quot;default&quot; is given instead of a filename, then a phylogeny for 25 vertebrate species, estimated from sequence data for Target 1 (CFTR) of the NISC Comparative Sequencing Program (Thomas et al., Nature 424:788-793, 2003), will be assumed. This option is similar to merge but differs in that the branch length proportions of the output tree come completely from the larger tree and the smaller tree doesn't have to be a proper subset of the larger tree.</p>
<p><b>--newick</b>,-n</p>
<dl> 
 
<dd>The input file is in Newick format (necessary if file name does not end in .nh)</dd>
</dl>
<p><b>--help</b>, <b>-h</b> Print this help message.</p>
