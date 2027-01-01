---
title: "peg_interp(3)"
name: "peg_interp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-peg_interp/"
description: "grammar::peg::interp – Interpreter for parsing expression grammars"
---

<p>grammar::peg::interp – Interpreter for parsing expression grammars</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require grammar::mengine ?0.1?</p><p>package require grammar::peg::interp ?0.1.2?</p><p>::grammar::peg::interp::setup peg</p><p>::grammar::peg::interp::parse nextcmd errorvar astvar</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands for the controlled matching of a character stream via a parsing expression grammar and the creation of an abstract syntax tree for the stream and partials.</p>
<p>It is built on top of the virtual machine provided by the package <b>grammar::me::tcl</b> and directly interprets the parsing expression grammar given to it. In other words, the grammar is <i>not</i> pre-compiled but used as is.</p>
<p>The grammar to be interpreted is taken from a container object following the interface specified by the package <b>grammar::peg::container</b>. Only the relevant parts are copied into the state of this package.</p>
<p>It should be noted that the package provides exactly one instance of the interpreter, and interpreting a second grammar requires the user to either abort or complete a running interpretation, or to put them into different Tcl interpreters.</p>
<p>Also of note is that the implementation assumes a pull-type handling of the input. In other words, the interpreter pulls characters from the input stream as it needs them. For usage in a push environment, i.e. where the environment pushes new characters as they come we have to put the engine into its own thread.</p> <h2>THE INTERPRETER API</h2>
<p>The package exports the following API</p>
<dl> 
<dt><b>::grammar::peg::interp::setup</b> <i>peg</i></dt> 
<dd>This command (re)initializes the interpreter. It returns the empty string. This command has to be invoked first, before any matching run. <p>Its argument <i>peg</i> is the handle of an object containing the parsing expression grammar to interpret. This grammar has to be valid, or an error will be thrown.</p> </dd> 
<dt><b>::grammar::peg::interp::parse</b> <i>nextcmd</i> <i>errorvar</i> <i>astvar</i></dt> 
<dd>This command interprets the loaded grammar and tries to match it against the stream of characters represented by the command prefix <i>nextcmd</i>. <p>The command prefix <i>nextcmd</i> represents the input stream of characters and is invoked by the interpreter whenever the a new character from the stream is required. The callback has to return either the empty list, or a list of 4 elements containing the token, its lexeme attribute, and its location as line number and column index, in this order. The empty list is the signal that the end of the input stream has been reached. The lexeme attribute is stored in the terminal cache, but otherwise not used by the machine.</p> <p>The result of the command is a boolean value indicating whether the matching process was successful (<b>true</b>), or not (<b>false</b>). In the case of a match failure error information will be stored into the variable referenced by <i>errorvar</i>. The variable referenced by <i>astvar</i> will always contain the generated abstract syntax tree, however in the case of an error it will be only partial and possibly malformed.</p> <p>The abstract syntax tree is represented by a nested list, as described in section <b>AST VALUES</b> of document <i>grammar::me_ast</i>.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>grammar_peg</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>LL(k), TDPL, context-free languages, expression, grammar, matching, parsing, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer, virtual machine</p> <h2>CATEGORY</h2>
<p>Grammars and finite automata</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005-2011 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
