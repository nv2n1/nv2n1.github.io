---
title: "coro_auto(3)"
name: "coro_auto"
section: "3"
letter: "c"
url: "/docs/linux/man/3-coro_auto/"
description: "coroutine::auto – Automatic event and IO coroutine awareness"
---

<p>coroutine::auto – Automatic event and IO coroutine awareness</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require coroutine::auto 1.3</p><p>package require coroutine 1.4</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>coroutine::auto</b> package provides no commands or other directly visible functionality. Built on top of the package <b>coroutine</b>, it intercepts various builtin commands of the Tcl core to make any code using them coroutine-oblivious, i.e. able to run inside and outside of a coroutine without changes.</p>
<p>The commands so affected by this package are</p>
<dl> 
<dt><b>after</b></dt> 
 
<dt><b>exit</b></dt> 
 
<dt><b>gets</b></dt> 
 
<dt><b>global</b></dt> 
 
<dt><b>puts</b></dt> 
 
<dt><b>read</b></dt> 
 
<dt><b>socket</b></dt> 
 
<dt><b>update</b></dt> 
 
<dt><b>vwait</b></dt> 

</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>coroutine</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>after, channel, coroutine, events, exit, gets, global, green threads, read, threads, update, vwait</p> <h2>CATEGORY</h2>
<p>Coroutine</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2010-2014 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
