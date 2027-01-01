---
title: "observe(3)"
name: "observe"
section: "3"
letter: "o"
url: "/docs/linux/man/3-observe/"
description: "tcl::transform::observe – Observer transformation, stream copy"
---

<p>tcl::transform::observe – Observer transformation, stream copy</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require tcl::transform::core ?1.1?</p><p>package require tcl::transform::observe ?1.1?</p><p>::tcl::transform::observe chan logw logr</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::transform::observer</b> package provides a command creating a channel transformation which passes the read and written bytes through unchanged (like <b>tcl::transform::identity</b>), but additionally copies the data it has seen for each direction into channels specified at construction time.</p>
<p>Related transformations in this module are <b>tcl::transform::adler32</b>, <b>tcl::transform::counter</b>, <b>tcl::transform::crc32</b>, and <b>tcl::transform::identity</b>.</p>
<p>The internal <b>TclOO</b> class implementing the transform handler is a sub-class of the <b>tcl::transform::core</b> framework.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::transform::observe</b> <i>chan</i> <i>logw</i> <i>logr</i></dt> 
<dd>This command creates an observer transformation on top of the channel <i>chan</i> and returns its handle. The channel handles <i>logr</i> and <i>logw</i> are there the data is copied to.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>channel transformation, observer, reflected channel, stream copy, tip 230, transformation, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
