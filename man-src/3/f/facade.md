---
title: "facade(3)"
name: "facade"
section: "3"
letter: "f"
url: "/docs/linux/man/3-facade/"
description: "tcl::chan::facade – Facade channel"
---

<p>tcl::chan::facade – Facade channel</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require TclOO</p><p>package require logger</p><p>package require tcl::chan::core ?1.1?</p><p>package require tcl::chan::facade ?1.1?</p><p>::tcl::chan::facade chan</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::chan::facade</b> package provides a command creating facades to other channels. These are channels which own a single subordinate channel and delegate all operations to.</p>
<p>The main use for facades is the debugging of actions on a channel. While most of the information could be tracked by a virtual channel transformation it does not have access to the event-related operation, and furthermore they are only available in Tcl 8.6.</p>
<p>Therefore this channel, usable with Tcl 8.5, and having access to everything going on for a channel.</p>
<p>The intercepted actions on channel are logged through package <b>logger</b>.</p>
<p>Beyond that facades provide the following additional channel configuration options:</p>
<dl> 
<dt><b>-self</b></dt> 
<dd>The TclOO object handling the facade.</dd> 
<dt><b>-fd</b></dt> 
<dd>The handle of the subordinate, i.e. wrapped channel.</dd> 
<dt><b>-used</b></dt> 
<dd>The last time the wrapped channel was read from or written to by the facade, as per <b>clock milliseconds</b>. A value of <b>0</b> indicates that the subordinate channel was not accessed at all, yet.</dd> 
<dt><b>-created</b></dt> 
<dd>The time the facade was created, as per <b>clock milliseconds</b>.</dd> 
<dt><b>-user</b></dt> 
<dd>A free-form value identifying the user of the facade and its wrapped channel.</dd>
</dl>
<p>Of these only option <b>-user</b> is writable.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::chan::facade</b> <i>chan</i></dt> 
<dd>This command creates the facade channel around the provided channel <i>chan</i>, and returns its handle.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>concatenation channel, reflected channel, tip 219, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
