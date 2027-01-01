---
title: "textwindow(3)"
name: "textwindow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-textwindow/"
description: "tcl::chan::textwindow – Textwindow channel"
---

<p>tcl::chan::textwindow – Textwindow channel</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require TclOO</p><p>package require tcl::chan::events ?1.1?</p><p>package require tcl::chan::textwindow ?1.1?</p><p>::tcl::chan::textwindow widget</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::chan::textwindow</b> package provides a command creating write-only channels connected to text widgets. Anything written to the channel is printed into the associated widget.</p>
<p>The internal <b>TclOO</b> class implementing the channel handler is a sub-class of the <b>tcl::chan::events</b> framework.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::chan::textwindow</b> <i>widget</i></dt> 
<dd>This command creates a new textwindow channel and returns its handle. Data written to this channel will appear in the associated <i>widget</i>.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>Tk, reflected channel, text widget, tip 219, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
