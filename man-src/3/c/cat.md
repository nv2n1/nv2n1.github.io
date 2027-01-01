---
title: "cat(3)"
name: "cat"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cat/"
description: "tcl::chan::cat – Concatenation channel"
---

<p>tcl::chan::cat – Concatenation channel</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require TclOO</p><p>package require tcl::chan::core ?1.1?</p><p>package require tcl::chan::cat ?1.0.4?</p><p>::tcl::chan::cat chan...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::chan::cat</b> package provides a command creating concatenation channels. These are non-seekable channels owning a list of subordinate channels whose contents they return in order, until all are exhausted. In this manner the channel is the concatentation of the contents of all the sub-ordinate channels.</p>
<p>Note that the created channels take ownership of the channels they were constructed with. Whenever they have exhausted one of their channel it will be closed. Similarly, closing the cat channel will close all the sub-ordinates it still has.</p>
<p>The internal <b>TclOO</b> class implementing the channel handler is a sub-class of the <b>tcl::chan::core</b> framework.</p>
<p>Event handling is delegated to the currently active sub-channel.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::chan::cat</b> <i>chan</i>...</dt> 
<dd>This command creates the concatenation channel using all the provided channels, and returns its handle.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>concatenation channel, reflected channel, tip 219, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
