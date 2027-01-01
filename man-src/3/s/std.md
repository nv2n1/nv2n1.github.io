---
title: "std(3)"
name: "std"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std/"
description: "tcl::chan::std – Standard I/O, unification of stdin and stdout"
---

<p>tcl::chan::std – Standard I/O, unification of stdin and stdout</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require TclOO</p><p>package require tcl::chan::core ?1.1?</p><p>package require tcl::chan::std ?1.1?</p><p>::tcl::chan::std</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::chan::std</b> package provides a command creating a standard channel which unifies stdin and stdout into a single read- and writable channel. The result is not seek-able, like the original standard channels.</p>
<p>The internal <b>TclOO</b> class implementing the channel handler is a sub-class of the <b>tcl::chan::core</b> framework.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::chan::std</b></dt> 
<dd>This command creates the std channel and returns its handle. <p>The channel is created only once, on the first call, and all future calls simply return this handle.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>reflected channel, standard io, stdin, stdout, tip 219, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2011 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
