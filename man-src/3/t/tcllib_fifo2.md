---
title: "tcllib_fifo2(3)"
name: "tcllib_fifo2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcllib_fifo2/"
description: "tcl::chan::fifo2 – In-memory interconnected fifo channels"
---

<p>tcl::chan::fifo2 – In-memory interconnected fifo channels</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require TclOO</p><p>package require tcl::chan::events ?1.1?</p><p>package require tcl::chan::halfpipe ?1.1?</p><p>package require tcl::chan::fifo2 ?1.1?</p><p>::tcl::chan::fifo2</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::chan::fifo2</b> package provides a command creating pairs of channels which live purely in memory and are connected to each other in a fifo manner. What is written to one half of the pair can be read from the other half, in the same order. One particular application for this is communication between threads, with one half of the pair moved to the thread to talk to. This is equivalent to the fifo2 channels provided by the package <b>Memchan</b>, except that this is written in pure Tcl, not C. On the other hand, <b>Memchan</b> is usable with Tcl 8.4 and before, whereas this package requires Tcl 8.5 or higher, and <b>TclOO</b>.</p>
<p>The internal <b>TclOO</b> class implementing the channel handler is a sub-class of the <b>tcl::chan::events</b> framework.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::chan::fifo2</b></dt> 
<dd>This command creates a new connected pair of fifo channels and returns their handles, as a list containing two elements.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>connected fifos, fifo, in-memory channel, inter-thread communication, reflected channel, tip 219, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
