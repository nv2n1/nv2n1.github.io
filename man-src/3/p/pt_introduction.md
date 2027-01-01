---
title: "pt_introduction(3)"
name: "pt_introduction"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pt_introduction/"
description: "pt_introduction – Introduction to Parser Tools"
---

<p>pt_introduction – Introduction to Parser Tools</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Welcome to the Parser Tools, a system for the creation and manipulation of parsers and the grammars driving them.</p>
<p>What are your goals which drove you here ?</p>
<dl> 
<dt>[1]</dt> 
<dd>Do you simply wish to create a parser for some language ? <p>In that case have a look at our parser generator application, <b>pt</b>, or, for a slightly deeper access, the package underneath it, <b>pt::pgen</b>.</p> </dd> 
<dt>[2]</dt> 
<dd>Do you wish to know more about the architecture of the system ? <p>This is described in the section <b>Parser Tools Architecture</b>, below</p> </dd> 
<dt>[3]</dt> 
<dd>Is your interest in the theoretical background upon which the packages and tools are build ? <p>See the <i>Introduction to Parsing Expression Grammars</i>.</p> </dd>
</dl> <h2>PARSER TOOLS ARCHITECTURE</h2>
<p>The system can be split into roughly three layers, as seen in the figure below</p>
<p>IMAGE: architecture</p>
<p>These layers are, from high to low:</p>
<dl> 
<dt>[1]</dt> 
<dd>At the top we have the application and the packages using the packages of the layer below to implement common usecases. One example is the aforementioned <b>pt::pgen</b> which provides a parser generator. <p>The list of packages belonging to this layer can be found in section <b>User Packages</b></p> </dd> 
<dt>[2]</dt> 
<dd>In this layer we have the packages which provide the core of the functionality for the whole system. They are, in essence, a set of blocks which can be combined in myriad ways, like Lego (tm). The packages in the previous level are 'just' pre-fabricated combinations to cover the most important use cases. <p>The list of packages belonging to this layer can be found in section <b>Core Packages</b></p> </dd> 
<dt>[3]</dt> 
<dd>Last, but not least is the layer containing support packages providing generic functionality which not necessarily belong into the module. <p>The list of packages belonging to this layer can be found in section <b>Support Packages</b></p> </dd>
</dl> <h3>USER PACKAGES</h3>
<dl> 
<dt><b>pt::pgen</b></dt> 

</dl> <h3>CORE PACKAGES</h3>
<p>This layer is further split into six sections handling the storage, import, export, transformation, and execution of grammars, plus grammar specific support packages.</p>
<dl> 
<dt>Storage</dt> 

</dl> <dl> 
<dt><b>pt::peg::container</b></dt> 

</dl> <dl> 
<dt>Export</dt> 

</dl> <dl> 
<dt><b>pt::peg::export</b></dt> 
 
<dt><b>pt::peg::export::container</b></dt> 
 
<dt><b>pt::peg::export::json</b></dt> 
 
<dt><b>pt::peg::export::peg</b></dt> 
 
<dt><b>pt::peg::to::container</b></dt> 
 
<dt><b>pt::peg::to::json</b></dt> 
 
<dt><b>pt::peg::to::peg</b></dt> 
 
<dt><b>pt::peg::to::param</b></dt> 
 
<dt><b>pt::peg::to::tclparam</b></dt> 
 
<dt><b>pt::peg::to::cparam</b></dt> 

</dl> <dl> 
<dt>Import</dt> 

</dl> <dl> 
<dt><b>pt::peg::import</b></dt> 
 
<dt><b>pt::peg::import::container</b></dt> 
 
<dt><b>pt::peg::import::json</b></dt> 
 
<dt><b>pt::peg::import::peg</b></dt> 
 
<dt><b>pt::peg::from::container</b></dt> 
 
<dt><b>pt::peg::from::json</b></dt> 
 
<dt><b>pt::peg::from::peg</b></dt> 

</dl> <dl> 
<dt>Transformation</dt> 
 
<dt>Execution</dt> 

</dl> <dl> 
<dt><b>pt::peg::interp</b></dt> 
 
<dt><b>pt::rde</b></dt> 

</dl> <dl> 
<dt>Support</dt> 

</dl> <dl> 
<dt><b>pt::tclparam::configuration::snit</b></dt> 
 
<dt><b>pt::tclparam::configuration::tcloo</b></dt> 
 
<dt><b>pt::cparam::configuration::critcl</b></dt> 
 
<dt><b>pt::ast</b></dt> 
 
<dt><b>pt::pe</b></dt> 
 
<dt><b>pt::peg</b></dt> 

</dl> <h3>SUPPORT PACKAGES</h3>
<dl> 
<dt><b>pt::peg::container::peg</b></dt> 
 
<dt><b>text::write</b></dt> 
 
<dt><b>configuration</b></dt> 
 
<dt><b>paths</b></dt> 
 
<dt><b>char</b></dt> 

</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>pt</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>EBNF, LL(k), PEG, TDPL, context-free languages, expression, grammar, matching, parser, parsing expression, parsing expression grammar, push down automaton, recursive descent, state, top-down parsing languages, transducer</p> <h2>CATEGORY</h2>
<p>Parsing and Grammars</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
