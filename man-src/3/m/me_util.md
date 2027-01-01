---
title: "me_util(3)"
name: "me_util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-me_util/"
description: "grammar::me::util – AST utilities"
---

<p>grammar::me::util – AST utilities</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require grammar::me::util ?0.2?</p><p>::grammar::me::util::ast2tree ast tree ?root?</p><p>::grammar::me::util::ast2etree ast mcmd tree ?root?</p><p>mcmd lc location</p><p>mcmd tok from ?to?</p><p>::grammar::me::util::tree2ast tree ?root?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a number of utility command for the conversion between the various representations of abstract syntax trees as specified in the document <b>grammar::me_ast</b>.</p>
<dl> 
<dt><b>::grammar::me::util::ast2tree</b> <i>ast</i> <i>tree</i> ?<i>root</i>?</dt> 
<dd>This command converts an <i>ast</i> from value to object representation. All nodes in the <i>ast</i> will be converted into nodes of this <i>tree</i>, with the root of the AST a child of the node <i>root</i>. If this node is not explicitly specified the root of the tree is used. Existing content of tree is not touched, i.e. neither removed nor changed, with the exception of the specified root node, which will gain a new child.</dd> 
<dt><b>::grammar::me::util::ast2etree</b> <i>ast</i> <i>mcmd</i> <i>tree</i> ?<i>root</i>?</dt> 
<dd>This command is like <b>::grammar::me::util::ast2tree</b>, except that the result is in the extended object representation of the input AST. The source of the extended information is the command prefix <i>mcmd</i>. It has to understand two methods, <b>lc</b>, and <b>tok</b>, with the semantics specified below.</dd>
</dl> <dl> 
<dt><b>mcmd</b> <b>lc</b> <i>location</i></dt> 
<dd>Takes the location of a token given as offset in the input stream and return a 2-element list containing the associated line number and column index, in this order.</dd> 
<dt><b>mcmd</b> <b>tok</b> <i>from</i> ?<i>to</i>?</dt> 
<dd>Takes one or two locations <i>from</i> and <i>to</i> as offset in the input stream and returns a Tcl list containing the specified part of the input stream. Both location are inclusive. If <i>to</i> is not specified it will default to the value of <i>from</i>. <p>Each element of the returned list is a list containing the token, its associated lexeme, the line number, and column index, in this order.</p> </dd>
</dl> <p>Both the ensemble command <b>::grammar::me::tcl</b> provided by the package <b>grammar::me::tcl</b> and the objects command created by the package <b>::grammar::me::cpu</b> fit the above specification.</p>
<dl> 
<dt><b>::grammar::me::util::tree2ast</b> <i>tree</i> ?<i>root</i>?</dt> 
<dd>This command converts an <i>ast</i> in (extended) object representation into a value and returns it. If a <i>root</i> node is specified the AST is generated from that node downward. Otherwise the root of the tree object is used as the starting point.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>grammar_me</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>abstract syntax tree, syntax tree, tree</p> <h2>CATEGORY</h2>
<p>Grammars and finite automata</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
