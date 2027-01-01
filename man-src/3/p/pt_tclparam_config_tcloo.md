---
title: "pt_tclparam_config_tcloo(3)"
name: "pt_tclparam_config_tcloo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_tclparam_config_tcloo/"
description: "pt::tclparam::configuration::tcloo – Tcl/PARAM, Canned configuration, Tcloo"
---

<p>pt::tclparam::configuration::tcloo – Tcl/PARAM, Canned configuration, Tcloo</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require pt::tclparam::configuration::tcloo ?1.0.5?</p><p>::pt::tclparam::configuration::tcloo def name pkg version cmdprefix</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Are you lost ? Do you have trouble understanding this document ? In that case please read the overview provided by the <i>Introduction to Parser Tools</i>. This document is the entrypoint to the whole system the current package is a part of.</p>
<p>This package is an adjunct to <b>pt::peg::to::tclparam</b>, to make the use of this highly configurable package easier by providing a canned configuration. When applied this configuration causes the package <b>pt::peg::to::tclparam</b> to generate <b>OO</b>-based parser packages.</p>
<p>It is a supporting package in the Core Layer of Parser Tools.</p>
<p>IMAGE: arch_core_support</p> <h2>API</h2>
<dl> 
<dt><b>::pt::tclparam::configuration::tcloo</b> <b>def</b> <i>name</i> <i>pkg</i> <i>version</i> <i>cmdprefix</i></dt> 
<dd>The command applies the configuration provided by this package to the <i>cmdprefix</i>, causing the creation of <b>OO</b>-based parsers whose class is <i>name</i>, in package <i>pkg</i> with <i>version</i>. <p>The use of a command prefix as API allows application of the configuration to not only <b>pt::peg::to::tclparam</b> (<b>pt::peg::to::tclparam configure</b>), but also export manager instances and PEG containers (<b>$export configuration set</b> and <b>[$container exporter] configuration set</b> respectively).</p> <p>Or anything other command prefix accepting two arguments, option and value.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EBNF, LL(k), PEG, TDPL, context-free languages, expression, grammar, matching, parser, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer</p> <h2>CATEGORY</h2>
<p>Parsing and Grammars</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
