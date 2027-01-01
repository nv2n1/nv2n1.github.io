---
title: "tcllib_zlib(3)"
name: "tcllib_zlib"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcllib_zlib/"
description: "tcl::transform::zlib – zlib (de)compression"
---

<p>tcl::transform::zlib – zlib (de)compression</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require tcl::transform::core ?1.1?</p><p>package require tcl::transform::zlib ?1.1?</p><p>::tcl::transform::zlib chan ?level?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::transform::zlib</b> package provides a command creating a channel transformation which zlib compresses the written data, and decompresses on reading.</p>
<p>The internal <b>TclOO</b> class implementing the transform handler is a sub-class of the <b>tcl::transform::core</b> framework.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::transform::zlib</b> <i>chan</i> ?<i>level</i>?</dt> 
<dd>This command creates a zlib compressor transformation on top of the channel <i>chan</i> and returns its handle. <p>The <i>level</i> specifies how much effort is put into the compression, from <b>0</b> to <b>9</b>, and defaults to <b>4</b>.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>channel transformation, compression, decompression, reflected channel, tip 230, tip 234, transformation, virtual channel, zlib</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
