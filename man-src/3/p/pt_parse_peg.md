---
title: "pt_parse_peg(3)"
name: "pt_parse_peg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_parse_peg/"
description: "pt_parse_peg – Parser Tools PEG Parser"
---

<p>pt_parse_peg – Parser Tools PEG Parser</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pt::parse::peg 1</p><p>pt::parse::peg ?objectName?</p><p>objectName destroy</p><p>objectName parse chan</p><p>objectName parset text</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package provides a class whose instances are parsers for parsing expression grammars in textual form.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>pt::parse::peg</b> ?<i>objectName</i>?</dt> 
<dd>The class command constructs parser instances, i.e. objects. The result of the command is the fully-qualified name of the instance command. <p>If no <i>objectName</i> is specified the class will generate and use an automatic name. If the <i>objectName</i> was specified, but is not fully qualified the command will be created in the current namespace.</p> </dd>
</dl> <h2>INSTANCES API</h2>
<p>All parser instances provide at least the methods shown below:</p>
<dl> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>This method destroys the parser instance, releasing all claimed memory and other resources, and deleting the instance command. <p>The result of the command is the empty string.</p> </dd> 
<dt><i>objectName</i> <b>parse</b> <i>chan</i></dt> 
<dd>This method runs the parser using the contents of <i>chan</i> as input (starting at the current location in the channel), until parsing is not possible anymore, either because parsing has completed, or run into a syntax error. <p>Note here that the Parser Tools are based on Tcl 8.5+. In other words, the channel argument is not restricted to files, sockets, etc. We have the full power of <i>reflected channels</i> available.</p> <p>It should also be noted that the parser pulls the characters from the input stream as it needs them. If a parser created by this package has to be operated in a push aka event-driven manner it will be necessary to go to Tcl 8.6+ and use the <b>coroutine::auto</b> to wrap it into a coroutine where <b>read</b> is properly changed for push-operation.</p> <p>Upon successful completion the command returns an abstract syntax tree as its result. This AST is in the form specified in section <b>AST serialization format</b>. As a plain nested Tcl-list it can then be processed with any Tcl commands the user likes, doing transformations, semantic checks, etc. To help in this the package <b>pt::ast</b> provides a set of convenience commands for validation of the tree's basic structure, printing it for debugging, and walking it either from the bottom up, or top down.</p> <p>When encountering a syntax error the command will throw an error instead. This error will be a 4-element Tcl-list, containing, in the order listed below:</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The string <b>pt::rde</b> identifying it as parser runtime error.</dd> 
<dt>[2]</dt> 
<dd>The location of the parse error, as character offset from the beginning of the parsed input.</dd> 
<dt>[3]</dt> 
<dd>The location of parse error, now as a 2-element list containing line-number and column in the line.</dd> 
<dt>[4]</dt> 
<dd>A set of atomic parsing expressions indicating encoding the characters and/or nonterminal symbols the parser expected to see at the location of the parse error, but did not get. For the specification of atomic parsing expressions please see the section <b>PE serialization format</b>.</dd>
</dl> <dl> 
<dt><i>objectName</i> <b>parset</b> <i>text</i></dt> 
<dd>This method runs the parser using the string in <i>text</i> as input. In all other ways it behaves like the method <b>parse</b>, shown above.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EBNF, LL(k), PEG, TDPL, context-free languages, expression, grammar, matching, parser, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer</p> <h2>CATEGORY</h2>
<p>Parsing and Grammars</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
