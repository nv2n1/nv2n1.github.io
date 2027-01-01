---
title: "page_util_norm_peg(3)"
name: "page_util_norm_peg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-page_util_norm_peg/"
description: "page_util_norm_peg – page AST normalization, PEG"
---

<p>page_util_norm_peg – page AST normalization, PEG</p> <h2>SYNOPSIS</h2>
<p>package require page::util::norm_peg ?0.2?</p><p>package require snit</p><p>::page::util::norm::peg tree</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a single utility command which takes an AST for a parsing expression grammar and normalizes it in various ways. The result is called a <i>Normalized PE Grammar Tree</i>.</p>
<p><i>Note</i> that this package can only be used from within a plugin managed by the package <b>page::pluginmgr</b>.</p> <h2>API</h2>
<dl> 
<dt><b>::page::util::norm::peg</b> <i>tree</i></dt> 
<dd>This command assumes the <i>tree</i> object contains for a parsing expression grammar. It normalizes this tree in place. The result is called a <i>Normalized PE Grammar Tree</i>. <p>The following operations are performd</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The data for all terminals is stored in their grandparental nodes. The terminal nodes and their parents are removed. Type information is dropped.</dd> 
<dt>[2]</dt> 
<dd>All nodes which have exactly one child are irrelevant and are removed, with the exception of the root node. The immediate child of the root is irrelevant as well, and removed as well.</dd> 
<dt>[3]</dt> 
<dd>The name of the grammar is moved from the tree node it is stored in to an attribute of the root node, and the tree node removed. <p>The node keeping the start expression separate is removed as irrelevant and the root node of the start expression tagged with a marker attribute, and its handle saved in an attribute of the root node for quick access.</p> </dd> 
<dt>[4]</dt> 
<dd>Nonterminal hint information is moved from nodes into attributes, and the now irrelevant nodes are deleted. <p><i>Note:</i> This transformation is dependent on the removal of all nodes with exactly one child, as it removes the all 'Attribute' nodes already. Otherwise this transformation would have to put the information into the grandparental node.</p> <p>The default mode given to the nonterminals is <b>value</b>.</p> <p>Like with the global metadata definition specific information is moved out out of nodes into attributes, the now irrelevant nodes are deleted, and the root nodes of all definitions are tagged with marker attributes. This provides us with a mapping from nonterminal names to their defining nodes as well, which is saved in an attribute of the root node for quick reference.</p> <p>At last the range in the input covered by a definition is computed. The left extent comes from the terminal for the nonterminal symbol it defines. The right extent comes from the rightmost child under the definition. While this not an expression tree yet the location data is sound already.</p> </dd> 
<dt>[5]</dt> 
<dd>The remaining nodes under all definitions are transformed into proper expression trees. First character ranges, followed by unary operations, characters, and nonterminals. At last the tree is flattened by the removal of superfluous inner nodes. <p>The order matters, to shed as much nodes as possible early, and to avoid unnecessary work later.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>page</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>PEG, graph walking, normalization, page, parser generator, text processing, tree walking</p> <h2>CATEGORY</h2>
<p>Page Parser Generator</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
