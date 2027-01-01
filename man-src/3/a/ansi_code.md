---
title: "ansi_code(3)"
name: "ansi_code"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ansi_code/"
description: "term::ansi::code – Helper for control sequences"
---

<p>term::ansi::code – Helper for control sequences</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require term::ansi::code ?0.2?</p><p>::term::ansi::code::esc str</p><p>::term::ansi::code::escb str</p><p>::term::ansi::code::define name escape code</p><p>::term::ansi::code::const name code</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands enabling the definition of control sequences in an easy manner.</p>
<dl> 
<dt><b>::term::ansi::code::esc</b> <i>str</i></dt> 
<dd>This command returns the argument string, prefixed with the ANSI escape character, &quot;\033.&quot;</dd> 
<dt><b>::term::ansi::code::escb</b> <i>str</i></dt> 
<dd>This command returns the argument string, prefixed with a common ANSI escape sequence, &quot;\033[&quot;.</dd> 
<dt><b>::term::ansi::code::define</b> <i>name</i> <i>escape</i> <i>code</i></dt> 
<dd>This command defines a procedure <i>name</i> which returns the control sequence <i>code</i>, beginning with the specified escape sequence, either <b>esc</b>, or <b>escb</b>.</dd> 
<dt><b>::term::ansi::code::const</b> <i>name</i> <i>code</i></dt> 
<dd>This command defines a procedure <i>name</i> which returns the control sequence <i>code</i>.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>term</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>control, declare, define, terminal</p> <h2>CATEGORY</h2>
<p>Terminal control</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
