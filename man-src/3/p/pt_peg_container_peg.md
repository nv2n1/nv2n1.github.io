---
title: "pt_peg_container_peg(3)"
name: "pt_peg_container_peg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_peg_container_peg/"
description: "pt::peg::container::peg – PEG Storage. Canned PEG grammar specification"
---

<p>pt::peg::container::peg – PEG Storage. Canned PEG grammar specification</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require snit</p><p>package require pt::peg::container::peg ?1?</p><p>package require pt::peg::container</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package provides a sub-type of <b>pt::peg::container</b> which is preloaded with a parsing expression grammar describing a textual format for parsing expression grammars.</p>
<p>The sub-type provides the exact same API as <b>pt::peg::container</b>. Instead of duplicating its contents the reader is asked to read the referenced document.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EBNF, LL(k), PEG, TDPL, context-free languages, expression, grammar, matching, parser, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer</p> <h2>CATEGORY</h2>
<p>Parsing and Grammars</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
