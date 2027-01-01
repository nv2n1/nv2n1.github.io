---
title: "pt_util(3)"
name: "pt_util"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_util/"
description: "pt::util – General utilities"
---

<p>pt::util – General utilities</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pt::ast ?1.2?</p><p>::pt::util error2readable error text</p><p>::pt::util error2position error text</p><p>::pt::util error2text error</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package provides general utility commands.</p>
<p>This is a supporting package in the Core Layer of Parser Tools.</p>
<p>IMAGE: arch_core_support</p> <h2>API</h2>
<dl> 
<dt><b>::pt::util</b> <b>error2readable</b> <i>error</i> <i>text</i></dt> 
<dd>This command takes the structured form of a syntax <i>error</i> as thrown by parser runtimes and the input <i>text</i> to the parser which caused that error and returns a string describing the error in a human-readable form. <p>The input <i>text</i> is required to convert the character position of the error into a more readable line/column format, and to provide excerpts of the input around the error position.</p> </dd> 
<dt><b>::pt::util</b> <b>error2position</b> <i>error</i> <i>text</i></dt> 
<dd>This command takes the structured form of a syntax <i>error</i> as thrown by parser runtimes and the input <i>text</i> to the parser which caused that error and returns a 2-element list containing the line number and column index for the error's character position in the input, in this order.</dd> 
<dt><b>::pt::util</b> <b>error2text</b> <i>error</i></dt> 
<dd>This command takes the structured form of a syntax <i>error</i> as thrown by parser runtimes and returns a list of strings, each describing a possible expected input in a human-readable form.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EBNF, LL(k), PEG, TDPL, context-free languages, expression, grammar, matching, parser, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer</p> <h2>CATEGORY</h2>
<p>Parsing and Grammars</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
