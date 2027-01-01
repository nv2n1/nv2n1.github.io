---
title: "vt_base64(3)"
name: "vt_base64"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vt_base64/"
description: "tcl::transform::base64 – Base64 encoding transformation"
---

<p>tcl::transform::base64 – Base64 encoding transformation</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require tcl::transform::core ?1.1?</p><p>package require tcl::transform::base64 ?1.1?</p><p>::tcl::transform::base64 chan</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::transform::base64</b> package provides a command creating a channel transformation which base64 encodes data written to it, and decodes the data read from it.</p>
<p>A related transformations in this module is <b>tcl::transform::hex</b>.</p>
<p>The internal <b>TclOO</b> class implementing the transform handler is a sub-class of the <b>tcl::transform::core</b> framework.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::transform::base64</b> <i>chan</i></dt> 
<dd>This command creates a base64 transformation on top of the channel <i>chan</i> and returns its handle.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>base64, channel transformation, reflected channel, tip 230, tip 317, transformation, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
