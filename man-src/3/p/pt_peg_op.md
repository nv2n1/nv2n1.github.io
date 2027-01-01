---
title: "pt_peg_op(3)"
name: "pt_peg_op"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_peg_op/"
description: "pt_peg_op – Parser Tools PE Grammar Utility Operations"
---

<p>pt_peg_op – Parser Tools PE Grammar Utility Operations</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pt::peg::op ?1.2.0?</p><p>::peg::peg::op called container</p><p>::peg::peg::op dechain container</p><p>::peg::peg::op drop unreachable container</p><p>::peg::peg::op drop unrealizable container</p><p>::peg::peg::op flatten container</p><p>::peg::peg::op minimize container</p><p>::peg::peg::op modeopt container</p><p>::peg::peg::op reachable container</p><p>::peg::peg::op realizable container</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package provides a number of utility commands manipulating a PE grammar (container) in various ways.</p> <h2>API</h2>
<dl> 
<dt><b>::peg::peg::op</b> <b>called</b> <i>container</i></dt> 
<dd>This command determines the static call structure for the nonterminal symbols of the grammar stored in the <i>container</i>. <p>The result of the command is a dictionary mapping from each symbol to the symbols it calls. The empty string is the key used to represent the start expression of the grammar.</p> <p>The grammar in the container is not modified.</p> <p>The <i>container</i> instance has to expose a method API as is provided by the package <b>pt::peg::container</b>.</p> </dd> 
<dt><b>::peg::peg::op</b> <b>dechain</b> <i>container</i></dt> 
<dd>This command simplifies all symbols which just chain to a different symbol by inlining the right hand side of the called symbol in its callers. This works if and only the modes match properly, per the decision table below.  </dd>
</dl> <pre>caller called | dechain | notes
--------------+---------+-----------------------
value  value  |  yes    |  value is passed
value  leaf   |  yes    |  value is passed
value  void   |  yes    |  caller is implied void
leaf   value  |  no     |  generated value was discarded, inlined would not. called may be implied void.
leaf   leaf   |  no     |  s.a.
leaf   void   |  no     |  s.a.
void   value  |  no     |  caller drops value, inlined would not.
void   leaf   |  no     |  s.a.
void   void   |  yes    |
</pre> <p>The result of the command is the empty string.</p>
<p>The grammar in the container is directly modified. If that is not wanted, a copy of the original container has to be used.</p>
<p>The <i>container</i> instance has to expose a method API as is provided by the package <b>pt::peg::container</b>.</p>
<dl> 
<dt><b>::peg::peg::op</b> <b>drop unreachable</b> <i>container</i></dt> 
<dd>This command removes all symbols from the grammar which are not <b>reachable</b>. <p>The result of the command is the empty string.</p> <p>The grammar in the container is directly modified. If that is not wanted, a copy of the original container has to be used.</p> <p>The <i>container</i> instance has to expose a method API as is provided by the package <b>pt::peg::container</b>.</p> </dd> 
<dt><b>::peg::peg::op</b> <b>drop unrealizable</b> <i>container</i></dt> 
<dd>This command removes all symbols from the grammar which are not <b>realizable</b>. <p>The result of the command is the empty string.</p> <p>The grammar in the container is directly modified. If that is not wanted, a copy of the original container has to be used.</p> <p>The <i>container</i> instance has to expose a method API as is provided by the package <b>pt::peg::container</b>.</p> </dd> 
<dt><b>::peg::peg::op</b> <b>flatten</b> <i>container</i></dt> 
<dd>This command flattens (see <b>pt::pe::op</b>) all expressions in the grammar, i.e. the start expression and the right hand sides of all nonterminal symbols. <p>The result of the command is the empty string.</p> <p>The grammar in the container is directly modified. If that is not wanted, a copy of the original container has to be used.</p> <p>The <i>container</i> instance has to expose a method API as is provided by the package <b>pt::peg::container</b>.</p> </dd> 
<dt><b>::peg::peg::op</b> <b>minimize</b> <i>container</i></dt> 
<dd>This command reduces the provided grammar by applying most of the other methods of this package. <p>After flattening the expressions it removes unreachable and unrealizable symbols, flattens the expressions again, then optimizes the symbol modes before collapsing symbol chains as much as possible.</p> <p>The result of the command is the empty string.</p> <p>The grammar in the container is directly modified. If that is not wanted, a copy of the original container has to be used.</p> <p>The <i>container</i> instance has to expose a method API as is provided by the package <b>pt::peg::container</b>.</p> </dd> 
<dt><b>::peg::peg::op</b> <b>modeopt</b> <i>container</i></dt> 
<dd>This command optimizes the semantic modes of non-terminal symbols according to the two rules below.</dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>If a symbol X with mode <b>value</b> calls no other symbols, i.e. uses only terminal symbols in whatever combination, then this can be represented simpler by using mode <b>leaf</b>.</dd> 
<dt>[2]</dt> 
<dd>If a symbol X is only called from symbols with modes <b>leaf</b> or <b>void</b> then this symbol should have mode <b>void</b> also, as any AST it could generate will be discarded anyway.</dd>
</dl> <p>The result of the command is the empty string.</p>
<p>The grammar in the container is directly modified. If that is not wanted, a copy of the original container has to be used.</p>
<p>The <i>container</i> instance has to expose a method API as is provided by the package <b>pt::peg::container</b>.</p>
<dl> 
<dt><b>::peg::peg::op</b> <b>reachable</b> <i>container</i></dt> 
<dd>This command computes the set of all nonterminal symbols which are reachable from the start expression of the grammar. This is essentially the transitive closure over <b>called</b> and the symbol's right hand sides, beginning with the start expression. <p>The result of the command is the list of reachable symbols.</p> <p>The grammar in the container is not modified.</p> <p>The <i>container</i> instance has to expose a method API as is provided by the package <b>pt::peg::container</b>.</p> </dd> 
<dt><b>::peg::peg::op</b> <b>realizable</b> <i>container</i></dt> 
<dd>This command computes the set of all nonterminal symbols which are realizable, i.e. can derive pure terminal phrases. This is done iteratively, starting with state unrealizable for all and any, and then updating all symbols which are realizable, propagating changes, until nothing changes any more. <p>The result of the command is the list of realizable symbols.</p> <p>The grammar in the container is not modified.</p> <p>The <i>container</i> instance has to expose a method API as is provided by the package <b>pt::peg::container</b>.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EBNF, LL(k), PEG, TDPL, context-free languages, expression, grammar, matching, parser, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer</p> <h2>CATEGORY</h2>
<p>Parsing and Grammars</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
