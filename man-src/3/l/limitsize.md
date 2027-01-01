---
title: "limitsize(3)"
name: "limitsize"
section: "3"
letter: "l"
url: "/docs/linux/man/3-limitsize/"
description: "tcl::transform::limitsize – limiting input"
---

<p>tcl::transform::limitsize – limiting input</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require tcl::transform::core ?1.1?</p><p>package require tcl::transform::limitsize ?1.1?</p><p>::tcl::transform::limitsize chan max</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::transform::limitsize</b> package provides a command creating a channel transformation which limits the number of characters which can be read from the channel. A generator for an artificial EOF.</p>
<p>The internal <b>TclOO</b> class implementing the transform handler is a sub-class of the <b>tcl::transform::core</b> framework.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::transform::limitsize</b> <i>chan</i> <i>max</i></dt> 
<dd>This command creates a size limiting transformation on top of the channel <i>chan</i> and returns its handle. <p><i>max</i> is the number of bytes which can be read from the channel before EOF is signaled by the transformation. Note that popping the transformation clears the EOF it generated as well.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>channel transformation, limitsize, reflected channel, size limit, tip 230, transformation, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
