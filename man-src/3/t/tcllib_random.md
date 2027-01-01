---
title: "tcllib_random(3)"
name: "tcllib_random"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcllib_random/"
description: "tcl::chan::random – Random channel"
---

<p>tcl::chan::random – Random channel</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require TclOO</p><p>package require tcl::chan::events ?1.1?</p><p>package require tcl::chan::random ?1.1?</p><p>::tcl::chan::random seed</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::chan::random</b> package provides a command creating random channels, i.e. read-only channels which return an infinite stream of pseudo-random characters upon reading. This is similar to the random channels provided by the package <b>Memchan</b>, except that this is written in pure Tcl, not C, and uses a much simpler generator as well. On the other hand, <b>Memchan</b> is usable with Tcl 8.4 and before, whereas this package requires Tcl 8.5 or higher, and TclOO.</p>
<p>The internal <b>TclOO</b> class implementing the channel handler is a sub-class of the <b>tcl::chan::events</b> framework.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::chan::random</b> <i>seed</i></dt> 
<dd>This command creates a new random channel and returns its handle. The seed is a list of integer numbers used to initialize the internal feedback shift register of the generator.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>/dev/random, random, reflected channel, tip 219, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
