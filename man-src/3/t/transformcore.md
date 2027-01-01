---
title: "transformcore(3)"
name: "transformcore"
section: "3"
letter: "t"
url: "/docs/linux/man/3-transformcore/"
description: "tcl::transform::core – Basic reflected/virtual channel transform support"
---

<p>tcl::transform::core – Basic reflected/virtual channel transform support</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require TclOO</p><p>package require tcl::transform::core ?1.1?</p><p>::tcl::transform::core objectName</p><p>objectName initialize thechannel mode</p><p>objectName finalize thechannel</p><p>objectName destroy</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::transform::core</b> package provides a <b>TclOO</b> class implementing common behaviour needed by virtually every reflected or virtual channel transformation (initialization, finalization).</p>
<p>This class expects to be used as either superclass of a concrete channel class, or to be mixed into such a class.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>::tcl::transform::core</b> <i>objectName</i></dt> 
<dd>This command creates a new transform core object with an associated global Tcl command whose name is <i>objectName</i>. This command may be used to invoke various operations on the object, as described in the section for the <b>Instance API</b>.</dd>
</dl> <h2>INSTANCE API</h2>
<p>The API of transform core instances provides only two methods, both corresponding to transform handler commands (For reference see <i>TIP 230</i> [http:/tip.tcl.tk/230]). They expect to be called from whichever object instance the transform core was made a part of.</p>
<dl> 
<dt><i>objectName</i> <b>initialize</b> <i>thechannel</i> <i>mode</i></dt> 
<dd>This method implements standard behaviour for the <b>initialize</b> method of transform handlers. Using introspection it finds the handler methods supported by the instance and returns a list containing their names, as expected by the support for reflected transformation in the Tcl core. <p>It further remembers the channel handle in an instance variable for access by sub-classes.</p> </dd> 
<dt><i>objectName</i> <b>finalize</b> <i>thechannel</i></dt> 
<dd>This method implements standard behaviour for the <b>finalize</b> method of channel handlers. It simply destroys itself.</dd> 
<dt><i>objectName</i> <b>destroy</b></dt> 
<dd>Destroying the transform core instance closes the channel and transform it was initialized for, see the method <b>initialize</b>. When destroyed from within a call of <b>finalize</b> this does not happen, under the assumption that the channel and transform are being destroyed by Tcl.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>reflected channel, tip 219, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
