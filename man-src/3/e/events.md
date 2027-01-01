---
title: "events(3)"
name: "events"
section: "3"
letter: "e"
url: "/docs/linux/man/3-events/"
description: "tcl::chan::events – Event support for reflected/virtual channels"
---

<p>tcl::chan::events – Event support for reflected/virtual channels</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require TclOO</p><p>package require tcl::chan::core ?1.1?</p><p>package require tcl::chan::events ?1.1?</p><p>::tcl::chan::events objectName</p><p>objectName finalize thechannel</p><p>objectName watch thechannel eventmask</p><p>objectName allow eventname...</p><p>objectName disallow eventname...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::chan::events</b> package provides a <b>TclOO</b> class implementing common behaviour needed by virtually every reflected or virtual channel supporting event driven IO. It is a sub-class of <b>tcl::chan::core</b>, inheriting all of its behaviour.</p>
<p>This class expects to be used as either superclass of a concrete channel class, or to be mixed into such a class.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>::tcl::chan::events</b> <i>objectName</i></dt> 
<dd>This command creates a new channel event core object with an associated global Tcl command whose name is <i>objectName</i>. This command may be used to invoke various operations on the object, as described in the section for the <b>Instance API</b>.</dd>
</dl> <h2>INSTANCE API</h2>
<p>The API of channel event core instances provides only four methods, two corresponding to channel handler commands (For reference see <i>TIP 219</i> [http:/tip.tcl.tk/219]), and the other two for use by sub-classes to control event generation. They former expect to be called from whichever object instance the channel event core was made a part of.</p>
<dl> 
<dt><i>objectName</i> <b>finalize</b> <i>thechannel</i></dt> 
<dd>This method implements standard behaviour for the <b>finalize</b> method of channel handlers. It overrides the behaviour inherited from <b>tcl::chan::core</b> and additionally disables any and all event generation before destroying itself.</dd> 
<dt><i>objectName</i> <b>watch</b> <i>thechannel</i> <i>eventmask</i></dt> 
<dd>This method implements standard behaviour for the <b>watch</b> method of channel handlers. Called by the IO system whenever the interest in event changes it updates the instance state to activate and/or suppress the generation of the events of (non-)interest.</dd> 
<dt><i>objectName</i> <b>allow</b> <i>eventname</i>...</dt> 
 
<dt><i>objectName</i> <b>disallow</b> <i>eventname</i>...</dt> 
<dd>These two methods are exported to sub-classes, so that their instances can notify their event core of the events the channel they implement can (allow) or cannot (disallow) generate. Together with the information about the events requested by Tcl's IO system coming in through the <b>watch</b> method the event core is able to determine which events it should (not) generate and act accordingly.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>event management, reflected channel, tip 219, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
