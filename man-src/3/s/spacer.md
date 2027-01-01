---
title: "spacer(3)"
name: "spacer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spacer/"
description: "tcl::transform::spacer – Space insertation and removal"
---

<p>tcl::transform::spacer – Space insertation and removal</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require tcl::transform::core ?1.1?</p><p>package require tcl::transform::spacer ?1.1?</p><p>::tcl::transform::spacer chan n ?space?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::transform::spacer</b> package provides a command creating a channel transformation which adds spacing to the data written to it, and removes such spacing from the data read from it.</p>
<p>The internal <b>TclOO</b> class implementing the transform handler is a sub-class of the <b>tcl::transform::core</b> framework.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::transform::spacer</b> <i>chan</i> <i>n</i> ?<i>space</i>?</dt> 
<dd>This command creates a spacer transformation on top of the channel <i>chan</i> and returns its handle. <p>The <i>space</i> character sequence will be added every <i>n</i> bytes of data written, and on the read side the same is done in reverse, removing the spacing. If <i>space</i> is not specified it defaults to a single space character (ASCII 32).</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>channel transformation, reflected channel, spacing, tip 230, transformation, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
