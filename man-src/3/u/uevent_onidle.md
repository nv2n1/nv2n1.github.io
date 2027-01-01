---
title: "uevent_onidle(3)"
name: "uevent_onidle"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uevent_onidle/"
description: "uevent::onidle – Request merging and deferal to idle time"
---

<p>uevent::onidle – Request merging and deferal to idle time</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require uevent::onidle ?0.2?</p><p>package require logger</p><p>::uevent::onidle objectName commandprefix</p><p>objectName request</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides objects which can merge multiple requestes for an action and execute the action the moment the system (event loop) becomes idle. The action to be run is configured during object construction.</p> <h2>API</h2>
<p>The package exports a class, <b>uevent::onidle</b>, as specified below.</p>
<dl> 
<dt><b>::uevent::onidle</b> <i>objectName</i> <i>commandprefix</i></dt> 
<dd>The command creates a new <i>onidle</i> object with an associated global Tcl command whose name is <i>objectName</i>. This command may be used to invoke various operations on the object. <p>The <i>commandprefix</i> is the action to perform when the event loop is idle and the user asked for it using the method <b>request</b> (See below).</p> </dd>
</dl>
<p>The object commands created by the class commands above have the form:</p>
<dl> 
<dt><i>objectName</i> <b>request</b></dt> 
<dd>This method requests the execution of the command prefix specified during the construction of <i>objectName</i> the next time the event loop is idle. Multiple requests are merged and cause only one execution of the command prefix.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Examples of this type of deferal are buried in the (C-level) implementations all the Tk widgets, defering geometry calculations and window redraw activity in this manner.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>uevent</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>callback, deferal, event, idle, merge, on-idle</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2008 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
