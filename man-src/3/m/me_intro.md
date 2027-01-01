---
title: "me_intro(3)"
name: "me_intro"
section: "3"
letter: "m"
url: "/docs/linux/man/3-me_intro/"
description: "grammar::me_intro – Introduction to virtual machines for parsing token streams"
---

<p>grammar::me_intro – Introduction to virtual machines for parsing token streams</p> <h2>DESCRIPTION</h2>
<p>This document is an introduction to and overview of the basic facilities for the parsing and/or matching of <i>token</i> streams. One possibility often used for the token domain are characters.</p>
<p>The packages themselves all provide variants of one <i>virtual machine</i>, called a <i>match engine</i> (short <i>ME</i>), which has all the facilities needed for the matching and parsing of a stream, and which are either controlled directly, or are customized with a match program. The virtual machine is basically a pushdown automaton, with additional elements for backtracking and/or handling of semantic data and construction of abstract syntax trees (<i>AST</i>).</p>
<p>Because of the high degree of similarity in the actual implementations of the aforementioned virtual machine and the data structures they receive and generate these common parts are specified in a separate document which will be referenced by the documentation for packages actually implementing it.</p>
<p>The relevant documents are:</p>
<dl> 
<dt><b>grammar::me_vm</b></dt> 
<dd>Virtual machine specification.</dd> 
<dt><b>grammar::me_ast</b></dt> 
<dd>Specification of various representations used for abstract syntax trees.</dd> 
<dt><b>grammar::me::util</b></dt> 
<dd>Utility commands.</dd> 
<dt><b>grammar::me::tcl</b></dt> 
<dd>Singleton ME virtual machine implementation tied to Tcl for control flow and stacks. Hardwired for pull operation. Uninteruptible during processing.</dd> 
<dt><b>grammar::me::cpu</b></dt> 
<dd>Object-based ME virtual machine implementation with explicit control flow, and stacks, using bytecodes. Suspend/Resumable. Push/pull operation.</dd> 
<dt><b>grammar::me::cpu::core</b></dt> 
<dd>Core functionality for state manipulation and stepping used in the bytecode based implementation of ME virtual machines.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>grammar_me</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>CFG, CFL, LL(k), PEG, TPDL, context-free grammar, context-free languages, expression, grammar, matching, parsing, parsing expression grammar, push down automaton, recursive descent, top-down parsing languages, transducer, virtual machine</p> <h2>CATEGORY</h2>
<p>Grammars and finite automata</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
