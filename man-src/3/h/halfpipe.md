---
title: "halfpipe(3)"
name: "halfpipe"
section: "3"
letter: "h"
url: "/docs/linux/man/3-halfpipe/"
description: "tcl::chan::halfpipe – In-memory channel, half of a fifo2"
---

<p>tcl::chan::halfpipe – In-memory channel, half of a fifo2</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require TclOO</p><p>package require tcl::chan::events ?1.1?</p><p>package require tcl::chan::halfpipe ?1.0.2?</p><p>::tcl::chan::halfpipe ?-option value...?</p><p>objectCmd put bytes</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::chan::halfpipe</b> package provides a command creating one half of a <b>tcl::chan::fifo2</b> pair. Writing into such a channel invokes a set of callbacks which then handle the data. This is similar to a channel handler, except having a much simpler API.</p>
<p>The internal <b>TclOO</b> class implementing the channel handler is a sub-class of the <b>tcl::chan::events</b> framework.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::chan::halfpipe</b> ?<b>-option</b> <i>value</i>...?</dt> 
<dd>This command creates a halfpipe channel and configures it with the callbacks to run when the channel is closed, data was written to it, or ran empty. See the section <b>Options</b> for the list of options and associated semantics. The result of the command is a list containing two elements, the handle of the new channel, and the object command of the channel handler, in this order. The latter is supplied to the caller to provide her with access to the <b>put</b> method for adding data to the channel. <p>Two halfpipes with a bit of glue logic in the callbacks make for one <b>tcl::chan::fifo2</b>.</p> </dd> 
<dt><i>objectCmd</i> <b>put</b> <i>bytes</i></dt> 
<dd>This method of the channel handler object puts the data <i>bytes</i> into the channel so that it can be read from it.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-close-command</b> cmdprefix</dt> 
<dd>This callback is invoked when the channel is closed. A single argument is supplied, the handle of the channel being closed. The result of the callback is ignored.</dd> 
<dt><b>-write-command</b> cmdprefix</dt> 
<dd>This callback is invoked when data is written to the channel. Two arguments are supplied, the handle of the channel written to, and the data written. The result of the callback is ignored.</dd> 
<dt><b>-empty-command</b> cmdprefix</dt> 
<dd>This callback is invoked when the channel has run out of data to read. A single argument is supplied, the handle of the channel.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>callbacks, fifo, in-memory channel, reflected channel, tip 219, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009, 2019 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
