---
title: "tcllib_variable(3)"
name: "tcllib_variable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcllib_variable/"
description: "tcl::chan::variable – In-memory channel using variable for storage"
---

<p>tcl::chan::variable – In-memory channel using variable for storage</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require TclOO</p><p>package require tcl::chan::events ?1.1?</p><p>package require tcl::chan::variable ?1.0.5?</p><p>::tcl::chan::variable varname</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::chan::variable</b> package provides a command creating channels which live purely in memory. They provide random-access, i.e. are seekable. In contrast to the channels created by <b>tcl::chan::memchan</b> the data is not hidden in the channel however, but stored in an associated variable, specified at the time of construction.</p>
<p>Packages related to this are <b>tcl::chan::memchan</b> and <b>tcl::chan::string</b>.</p>
<p>The internal <b>TclOO</b> class implementing the channel handler is a sub-class of the <b>tcl::chan::events</b> framework.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::chan::variable</b> <i>varname</i></dt> 
<dd>This command creates a new variable channel and returns its handle. The content of the channel is stored in the associated namespace variable <i>varname</i>.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>in-memory channel, reflected channel, tip 219, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
