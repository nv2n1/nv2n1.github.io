---
title: "hex(3)"
name: "hex"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hex/"
description: "tcl::transform::hex – Hexadecimal encoding transformation"
---

<p>tcl::transform::hex – Hexadecimal encoding transformation</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require tcl::transform::core ?1.1?</p><p>package require tcl::transform::hex ?1.1?</p><p>::tcl::transform::hex chan</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::transform::hex</b> package provides a command creating a channel transformation which hex encodes data written to it, and decodes the data read from it.</p>
<p>A related transformations in this module is <b>tcl::transform::base64</b>.</p>
<p>The internal <b>TclOO</b> class implementing the transform handler is a sub-class of the <b>tcl::transform::core</b> framework.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::transform::hex</b> <i>chan</i></dt> 
<dd>This command creates a hex transformation on top of the channel <i>chan</i> and returns its handle.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>channel transformation, hexadecimal, reflected channel, tip 230, transformation, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
