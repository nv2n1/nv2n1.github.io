---
title: "ansi_ctrlu(3)"
name: "ansi_ctrlu"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ansi_ctrlu/"
description: "term::ansi::ctrl::unix – Control operations and queries"
---

<p>term::ansi::ctrl::unix – Control operations and queries</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require term::ansi::ctrl::unix ?0.1.2?</p><p>::term::ansi::ctrl::unix::import ?ns? ?arg...?</p><p>::term::ansi::ctrl::unix::raw</p><p>::term::ansi::ctrl::unix::cooked</p><p>::term::ansi::ctrl::unix::columns</p><p>::term::ansi::ctrl::unix::rows</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><i>WARNING</i>: This package is unix-specific and depends on the availability of two unix system commands for terminal control, i.e. <b>stty</b> and <b>tput</b>, both of which have to be found in the <b>$PATH</b>. If any of these two commands is missing the loading of the package will fail.</p>
<p>The package provides commands to switch the standard input of the current process between <i>raw</i> and <i>cooked</i> input modes, and to query the size of terminals, i.e. the available number of columns and lines.</p> <h2>API</h2> <h3>INTROSPECTION</h3>
<dl> 
<dt><b>::term::ansi::ctrl::unix::import</b> ?<i>ns</i>? ?<i>arg</i>...?</dt> 
<dd>This command imports some or all attribute commands into the namespace <i>ns</i>. This is by default the namespace <i>ctrl</i>. Note that this is relative namespace name, placing the imported command into a child of the current namespace. By default all commands are imported, this can howver be restricted by listing the names of the wanted commands after the namespace argument.</dd>
</dl> <h3>OPERATIONS</h3>
<dl> 
<dt><b>::term::ansi::ctrl::unix::raw</b></dt> 
<dd>This command switches the standard input of the current process to <i>raw</i> input mode. This means that from then on all characters typed by the user are immediately reported to the application instead of waiting in the OS buffer until the Enter/Return key is received.</dd> 
<dt><b>::term::ansi::ctrl::unix::cooked</b></dt> 
<dd>This command switches the standard input of the current process to <i>cooked</i> input mode. This means that from then on all characters typed by the user are kept in OS buffers for editing until the Enter/Return key is received.</dd> 
<dt><b>::term::ansi::ctrl::unix::columns</b></dt> 
<dd>This command queries the terminal connected to the standard input for the number of columns available for display.</dd> 
<dt><b>::term::ansi::ctrl::unix::rows</b></dt> 
<dd>This command queries the terminal connected to the standard input for the number of rows (aka lines) available for display.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>term</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>ansi, columns, control, cooked, input mode, lines, raw, rows, terminal</p> <h2>CATEGORY</h2>
<p>Terminal control</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006-2011 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
