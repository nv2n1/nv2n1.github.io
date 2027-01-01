---
title: "ansi_cmacros(3)"
name: "ansi_cmacros"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ansi_cmacros/"
description: "term::ansi::code::macros – Macro sequences"
---

<p>term::ansi::code::macros – Macro sequences</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require textutil::repeat</p><p>package require textutil::tabify</p><p>package require term::ansi::code::macros ?0.2?</p><p>::term::ansi::code::macros::names</p><p>::term::ansi::code::macros::import ?ns? ?arg...?</p><p>::term::ansi::code::macros::menu menu</p><p>::term::ansi::code::macros::frame string</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides higher level control sequences for more complex shapes.</p> <h2>API</h2> <h3>INTROSPECTION</h3>
<dl> 
<dt><b>::term::ansi::code::macros::names</b></dt> 
<dd>This command is for introspection. It returns as its result a list containing the names of all attribute commands.</dd> 
<dt><b>::term::ansi::code::macros::import</b> ?<i>ns</i>? ?<i>arg</i>...?</dt> 
<dd>This command imports some or all attribute commands into the namespace <i>ns</i>. This is by default the namespace <i>macros</i>. Note that this is relative namespace name, placing the imported command into a child of the current namespace. By default all commands are imported, this can howver be restricted by listing the names of the wanted commands after the namespace argument.</dd>
</dl> <h3>SEQUENCES</h3>
<dl> 
<dt><b>::term::ansi::code::macros::menu</b> <i>menu</i></dt> 
<dd>The description of a menu is converted into a formatted rectangular block of text, with the menu command characters highlighted using bold red text. The result is returned as the result of the command. <p>The description, <i>menu</i>, is a dictionary mapping from menu label to command character.</p> </dd> 
<dt><b>::term::ansi::code::macros::frame</b> <i>string</i></dt> 
<dd>The paragraph of text contained in the string is padded with spaces at the right margin, after normalizing internal tabs, and then put into a frame made of box-graphics. The result is returned as the result of the command.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>term</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>ansi, control, frame, menu, terminal</p> <h2>CATEGORY</h2>
<p>Terminal control</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
