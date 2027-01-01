---
title: "ansi_cattr(3)"
name: "ansi_cattr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ansi_cattr/"
description: "term::ansi::code::attr – ANSI attribute sequences"
---

<p>term::ansi::code::attr – ANSI attribute sequences</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require term::ansi::code ?0.2?</p><p>package require term::ansi::code::attr ?0.2?</p><p>::term::ansi::code::attr::names</p><p>::term::ansi::code::attr::import ?ns? ?arg...?</p><p>::term::ansi::code::attr::fgblack</p><p>::term::ansi::code::attr::fgred</p><p>::term::ansi::code::attr::fggreen</p><p>::term::ansi::code::attr::fgyellow</p><p>::term::ansi::code::attr::fgblue</p><p>::term::ansi::code::attr::fgmagenta</p><p>::term::ansi::code::attr::fgcyan</p><p>::term::ansi::code::attr::fgwhite</p><p>::term::ansi::code::attr::fgdefault</p><p>::term::ansi::code::attr::bgblack</p><p>::term::ansi::code::attr::bgred</p><p>::term::ansi::code::attr::bggreen</p><p>::term::ansi::code::attr::bgyellow</p><p>::term::ansi::code::attr::bgblue</p><p>::term::ansi::code::attr::bgmagenta</p><p>::term::ansi::code::attr::bgcyan</p><p>::term::ansi::code::attr::bgwhite</p><p>::term::ansi::code::attr::bgdefault</p><p>::term::ansi::code::attr::bold</p><p>::term::ansi::code::attr::dim</p><p>::term::ansi::code::attr::italic</p><p>::term::ansi::code::attr::underline</p><p>::term::ansi::code::attr::blink</p><p>::term::ansi::code::attr::revers</p><p>::term::ansi::code::attr::hidden</p><p>::term::ansi::code::attr::strike</p><p>::term::ansi::code::attr::nobold</p><p>::term::ansi::code::attr::noitalic</p><p>::term::ansi::code::attr::nounderline</p><p>::term::ansi::code::attr::noblink</p><p>::term::ansi::code::attr::norevers</p><p>::term::ansi::code::attr::nohidden</p><p>::term::ansi::code::attr::nostrike</p><p>::term::ansi::code::attr::reset</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides symbolic names for the ANSI attribute control codes. For each control code a single command is provided which returns this code as its result. None of the commands of this package write to a channel; that is handled by higher level packages, like <b>term::ansi::send</b>.</p> <h2>API</h2> <h3>INTROSPECTION</h3>
<dl> 
<dt><b>::term::ansi::code::attr::names</b></dt> 
<dd>This command is for introspection. It returns as its result a list containing the names of all attribute commands.</dd> 
<dt><b>::term::ansi::code::attr::import</b> ?<i>ns</i>? ?<i>arg</i>...?</dt> 
<dd>This command imports some or all attribute commands into the namespace <i>ns</i>. This is by default the namespace <i>attr</i>. Note that this is relative namespace name, placing the imported command into a child of the current namespace. By default all commands are imported, this can howver be restricted by listing the names of the wanted commands after the namespace argument.</dd>
</dl> <h3>ATTRIBUTES</h3>
<dl> 
<dt><b>::term::ansi::code::attr::fgblack</b></dt> 
<dd>Set text color to <i>Black</i>.</dd> 
<dt><b>::term::ansi::code::attr::fgred</b></dt> 
<dd>Set text color to <i>Red</i>.</dd> 
<dt><b>::term::ansi::code::attr::fggreen</b></dt> 
<dd>Set text color to <i>Green</i>.</dd> 
<dt><b>::term::ansi::code::attr::fgyellow</b></dt> 
<dd>Set text color to <i>Yellow</i>.</dd> 
<dt><b>::term::ansi::code::attr::fgblue</b></dt> 
<dd>Set text color to <i>Blue</i>.</dd> 
<dt><b>::term::ansi::code::attr::fgmagenta</b></dt> 
<dd>Set text color to <i>Magenta</i>.</dd> 
<dt><b>::term::ansi::code::attr::fgcyan</b></dt> 
<dd>Set text color to <i>Cyan</i>.</dd> 
<dt><b>::term::ansi::code::attr::fgwhite</b></dt> 
<dd>Set text color to <i>White</i>.</dd> 
<dt><b>::term::ansi::code::attr::fgdefault</b></dt> 
<dd>Set default text color (<i>Black</i>).</dd> 
<dt><b>::term::ansi::code::attr::bgblack</b></dt> 
<dd>Set background to <i>Black</i>.</dd> 
<dt><b>::term::ansi::code::attr::bgred</b></dt> 
<dd>Set background to <i>Red</i>.</dd> 
<dt><b>::term::ansi::code::attr::bggreen</b></dt> 
<dd>Set background to <i>Green</i>.</dd> 
<dt><b>::term::ansi::code::attr::bgyellow</b></dt> 
<dd>Set background to <i>Yellow</i>.</dd> 
<dt><b>::term::ansi::code::attr::bgblue</b></dt> 
<dd>Set background to <i>Blue</i>.</dd> 
<dt><b>::term::ansi::code::attr::bgmagenta</b></dt> 
<dd>Set background to <i>Magenta</i>.</dd> 
<dt><b>::term::ansi::code::attr::bgcyan</b></dt> 
<dd>Set background to <i>Cyan</i>.</dd> 
<dt><b>::term::ansi::code::attr::bgwhite</b></dt> 
<dd>Set background to <i>White</i>.</dd> 
<dt><b>::term::ansi::code::attr::bgdefault</b></dt> 
<dd>Set default background (Transparent).</dd> 
<dt><b>::term::ansi::code::attr::bold</b></dt> 
<dd>Bold on.</dd> 
<dt><b>::term::ansi::code::attr::dim</b></dt> 
<dd>Dim on.</dd> 
<dt><b>::term::ansi::code::attr::italic</b></dt> 
<dd>Italics on.</dd> 
<dt><b>::term::ansi::code::attr::underline</b></dt> 
<dd>Underscore on.</dd> 
<dt><b>::term::ansi::code::attr::blink</b></dt> 
<dd>Blink on.</dd> 
<dt><b>::term::ansi::code::attr::revers</b></dt> 
<dd>Reverse on.</dd> 
<dt><b>::term::ansi::code::attr::hidden</b></dt> 
<dd>Hidden on.</dd> 
<dt><b>::term::ansi::code::attr::strike</b></dt> 
<dd>Strike-through on.</dd> 
<dt><b>::term::ansi::code::attr::nobold</b></dt> 
<dd>Bold off.</dd> 
<dt><b>::term::ansi::code::attr::noitalic</b></dt> 
<dd>Italics off.</dd> 
<dt><b>::term::ansi::code::attr::nounderline</b></dt> 
<dd>Underscore off.</dd> 
<dt><b>::term::ansi::code::attr::noblink</b></dt> 
<dd>Blink off.</dd> 
<dt><b>::term::ansi::code::attr::norevers</b></dt> 
<dd>Reverse off.</dd> 
<dt><b>::term::ansi::code::attr::nohidden</b></dt> 
<dd>Hidden off.</dd> 
<dt><b>::term::ansi::code::attr::nostrike</b></dt> 
<dd>Strike-through off.</dd> 
<dt><b>::term::ansi::code::attr::reset</b></dt> 
<dd>Reset all attributes to their default values.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>term</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>ansi, attribute control, color control, control, terminal</p> <h2>CATEGORY</h2>
<p>Terminal control</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
