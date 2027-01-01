---
title: "tcllib_interp(3)"
name: "tcllib_interp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcllib_interp/"
description: "interp – Interp creation and aliasing"
---

<p>interp – Interp creation and aliasing</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require interp ?0.1.3?</p><p>::interp::createEmpty ?path?</p><p>::interp::snitLink path methodlist</p><p>::interp::snitDictLink path methoddict</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a number of commands for the convenient creation of Tcl interpreters for highly restricted execution.</p> <h2>API</h2>
<dl> 
<dt><b>::interp::createEmpty</b> ?<i>path</i>?</dt> 
<dd>This commands creates an empty Tcl interpreter and returns it name. Empty means that the new interpreter has neither namespaces, nor any commands. It is useful only for the creation of aliases. <p>If a <i>path</i> is specified then it is taken as the name of the new interpreter.</p> </dd> 
<dt><b>::interp::snitLink</b> <i>path</i> <i>methodlist</i></dt> 
<dd>This command assumes that it was called from within a method of a snit object, and that the command <b>mymethod</b> is available. <p>It extends the interpreter specified by <i>path</i> with aliases for all methods found in the <i>methodlist</i>, with the alias directing execution to the same-named method of the snit object invoking this command. Each element of <i>methodlist</i> is actually interpreted as a command prefix, with the first word of each prefix the name of the method to link to.</p> <p>The result of the command is the empty string.</p> </dd> 
<dt><b>::interp::snitDictLink</b> <i>path</i> <i>methoddict</i></dt> 
<dd>This command behaves like <b>::interp::snitLink</b>, except that it takes a dictionary mapping from commands to methods as its input, and not a list of methods. Like for <b>::interp::snitLink</b> the method references are actually command prefixes. This command allows the creation of more complex command-method mappings than <b>::interp::snitLink</b>. <p>The result of the command is the empty string.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>interp</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>alias, empty interpreter, interpreter, method, snit</p> <h2>CATEGORY</h2>
<p>Programming tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
