---
title: "randseed(3)"
name: "randseed"
section: "3"
letter: "r"
url: "/docs/linux/man/3-randseed/"
description: "tcl::randomseed – Utilities for random channels"
---

<p>tcl::randomseed – Utilities for random channels</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require TclOO</p><p>package require tcl::randomseed ?1.1?</p><p>::tcl::randomseed</p><p>::tcl::combine seed1 seed2</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>tcl::randomseed</b> package provides a a few utility commands to help with the seeding of <b>tcl::chan::random</b> channels.</p> <h2>API</h2>
<dl> 
<dt><b>::tcl::randomseed</b></dt> 
<dd>This command creates returns a list of seed integers suitable as seed argument for random channels. The numbers are derived from the process id, current time, and Tcl random number generator.</dd> 
<dt><b>::tcl::combine</b> <i>seed1</i> <i>seed2</i></dt> 
<dd>This command takes to seed lists and combines them into a single list by XORing them elementwise, modulo 256. If the lists are not of equial length the shorter of the two is padded with 0s before merging.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>virtchannel</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>/dev/random, merge, random, reflected channel, seed, tip 219, virtual channel</p> <h2>CATEGORY</h2>
<p>Channels</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2009 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
