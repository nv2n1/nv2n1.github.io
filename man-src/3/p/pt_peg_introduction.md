---
title: "pt_peg_introduction(3)"
name: "pt_peg_introduction"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_peg_introduction/"
description: "pt::pegrammar – Introduction to Parsing Expression Grammars"
---

<p>pt::pegrammar – Introduction to Parsing Expression Grammars</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>Welcome to the introduction to <i>Parsing Expression Grammar</i>s (short: <i>PEG</i>), the formalism used by the Parser Tools. It is assumed that the reader has a basic knowledge of parsing theory, i.e. <i>Context-Free Grammars</i> (short: <i>CFG</i>), <i>languages</i>, and associated terms like <i>LL(k)</i>, <i>LR(k)</i>, <i>terminal</i> and <i>nonterminal</i> <i>symbols</i>, etc. We do not intend to recapitulate such basic definitions or terms like <i>useful</i>, <i>reachable</i>, (left/right) <i>recursive</i>, <i>nullable</i>, first/last/follow sets, etc. Please see the <b>References</b> at the end instead if you are in need of places and books which provide such background information.</p>
<p>PEGs are formally very similar to CFGs, with terminal and nonterminal symbols, start symbol, and rules defining the structure of each nonterminal symbol. The main difference lies in the choice(sic!) of <i>choice</i> operators. Where CFGs use an <i>unordered choice</i> to represent alternatives PEGs use <i>prioritized choice</i>. Which is fancy way of saying that a parser has to try the first alternative first and can try the other alternatives if only if it fails for the first, and so on.</p>
<p>On the CFG side this gives rise to LL(k) and LR(k) for making the choice <i>deterministic</i> with a bounded <i>lookahead</i> of k terminal symbols, where LL is in essence <i>topdown</i> aka <i>recursive descent</i> parsing, and LR <i>bottomup</i> aka <i>shift reduce</i> parsing.</p>
<p>On the PEG side we can parse input with recursive descent and <i>backtracking</i> of failed choices, the latter of which amounts to unlimited lookahead. By additionally recording the success or failure of nonterminals at the specific locations they were tried at and reusing this information after backtracking we can avoid the exponential blowup of running time usually associated with backtracking and keep the parsing linear. The memory requirements are of course higher due to this cache, as we are trading space for time.</p>
<p>This is the basic concept behind <i>packrat parsers</i>.</p>
<p>A limitation pure PEGs share with LL(k) CFGs is that <i>left-recursive</i> grammars cannot be parsed, with the associated recursive descent parser entering an infinite recursion. This limitation is usually overcome by extending pure PEGs with explicit operators to specify repetition, zero or more, and one or more, or, formally spoken, for the <i>kleene closure</i> and <i>positive kleene closure</i>. This is what the Parser Tools are doing.</p>
<p>Another extension, specific to Parser Tools, is a set of operators which map more or less directly to various character classes built into Tcl, i.e. the classes reachable via <b>string is</b>.</p>
<p>The remainder of this document consists of the formal definition of PEGs for the mathematically inclined, and an appendix listing references to places with more information on PEGs specifically, and parsing in general.</p> <h2>FORMAL DEFINITION</h2>
<p>For the mathematically inclined, a Parsing Expression Grammar is a 4-tuple (VN,VT,R,eS) where</p>
<ul> <li>VN is a set of <i>nonterminal symbols</i>,</li> <li>VT is a set of <i>terminal symbols</i>,</li> <li>R is a finite set of rules, where each rule is a pair (A,e), A in VN, and <i>e</i> a <i>parsing expression</i>.</li> <li>eS is a parsing expression, the <i>start expression</i>.</li>
</ul>
<p>Further constraints are</p>
<ul> <li>The intersection of VN and VT is empty.</li> <li>For all A in VT exists exactly one pair (A,e) in R. In other words, R is a function from nonterminal symbols to parsing expressions.</li>
</ul>
<p>Parsing expressions are inductively defined via</p>
<ul> <li>The empty string (epsilon) is a parsing expression.</li> <li>A terminal symbol <i>a</i> is a parsing expression.</li> <li>A nonterminal symbol <i>A</i> is a parsing expression.</li> <li><i>e1</i><i>e2</i> is a parsing expression for parsing expressions <i>e1</i> and <i>2</i>. This is called <i>sequence</i>.</li> <li><i>e1</i>/<i>e2</i> is a parsing expression for parsing expressions <i>e1</i> and <i>2</i>. This is called <i>ordered choice</i>.</li> <li><i>e</i>* is a parsing expression for parsing expression <i>e</i>. This is called <i>zero-or-more repetitions</i>, also known as <i>kleene closure</i>.</li> <li><i>e</i>+ is a parsing expression for parsing expression <i>e</i>. This is called <i>one-or-more repetitions</i>, also known as <i>positive kleene closure</i>.</li> <li>!<i>e</i> is a parsing expression for parsing expression <i>e1</i>. This is called a <i>not lookahead predicate</i>.</li> <li>&amp;<i>e</i> is a parsing expression for parsing expression <i>e1</i>. This is called an <i>and lookahead predicate</i>.</li>
</ul>
<p>PEGs are used to define a grammatical structure for streams of symbols over VT. They are a modern phrasing of older formalisms invented by Alexander Birham. These formalisms were called TS (TMG recognition scheme), and gTS (generalized TS). Later they were renamed to TPDL (Top-Down Parsing Languages) and gTPDL (generalized TPDL).</p>
<p>They can be easily implemented by recursive descent parsers with backtracking. This makes them relatives of LL(k) Context-Free Grammars.</p> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>The Packrat Parsing and Parsing Expression Grammars Page</i> [http://www.pdos.lcs.mit.edu/~baford/packrat/], by Bryan Ford, Massachusetts Institute of Technology. This is the main entry page to PEGs, and their realization through Packrat Parsers.</dd> 
<dt>[2]</dt> 
<dd><i>http://en.wikipedia.org/wiki/Parsing_expression_grammar</i> Wikipedia's entry about Parsing Expression Grammars.</dd> 
<dt>[3]</dt> 
<dd><i>Parsing Techniques - A Practical Guide </i> [http://www.cs.vu.nl/~dick/PTAPG.html], an online book offering a clear, accessible, and thorough discussion of many different parsing techniques with their interrelations and applicabilities, including error recovery techniques.</dd> 
<dt>[4]</dt> 
<dd><i>Compilers and Compiler Generators</i> [http://scifac.ru.ac.za/compilers/], an online book using CoCo/R, a generator for recursive descent parsers.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EBNF, LL(k), PEG, TDPL, context-free languages, expression, grammar, matching, parser, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer</p> <h2>CATEGORY</h2>
<p>Parsing and Grammars</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
