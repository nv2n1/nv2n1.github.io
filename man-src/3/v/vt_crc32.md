---
title: "vt_crc32(3)"
name: "vt_crc32"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vt_crc32/"
description: "tcl::transform::crc32 – Crc32 transformation"
---

<p>tcl::transform::crc32 – Crc32 transformation</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require tcl::transform::core ?1.1?</p><p>package require tcl::transform::crc32 ?1.1?</p><p>::tcl::transform::crc32 chan -option value...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::transform::crc32</b> package provides a command creating a channel transformation which passes the read and written bytes through unchanged (like <b>tcl::transform::identity</b>), but additionally continuously computes the crc32 checksums of the data it has seen for each direction and stores them in Tcl variables specified at construction time. The checksum in question is zlib's crc32.</p>
<p>Related transformations in this module are <b>tcl::transform::adler32</b>, <b>tcl::transform::counter</b>, <b>tcl::transform::identity</b>, and <b>tcl::transform::observe</b>.</p>
<p>The internal <b>TclOO</b> class implementing the transform handler is a sub-class of the <b>tcl::transform::core</b> framework.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::transform::crc32</b> <i>chan</i> <b>-option</b> <i>value</i>...</dt> 
<dd>This command creates a crc32 checksumming transformation on top of the channel <i>chan</i> and returns its handle. The accepted options are</dd>
</dl> <dl> 
<dt><b>-read-variable</b> varname</dt> 
<dd>The value of the option is the name of a global or namespaced variable, the location where the transformation has to store the crc32 checksum of the data read from the channel. <p>If not specified, or the empty string, the checksum of the read direction is not saved.</p> </dd> 
<dt><b>-write-variable</b> varname</dt> 
<dd>The value of the option is the name of a global or namespaced variable, the location where the transformation has to store the crc32 checksum of the data written to the channel. <p>If not specified, or the empty string, the checksum of the write direction is not saved.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>channel transformation, checksum, crc32, reflected channel, tip 230, transformation, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
