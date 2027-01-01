---
title: "prioqueue(3)"
name: "prioqueue"
section: "3"
letter: "p"
url: "/docs/linux/man/3-prioqueue/"
description: "struct::prioqueue – Create and manipulate prioqueue objects"
---

<p>struct::prioqueue – Create and manipulate prioqueue objects</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require struct::prioqueue ?1.5?</p><p>::struct::prioqueue ?-ascii|-dictionary|-integer|-real? ?prioqueueName?</p><p>prioqueueName option ?arg arg ...?</p><p>prioqueueName clear</p><p>prioqueueName remove item</p><p>prioqueueName destroy</p><p>prioqueueName get ?count?</p><p>prioqueueName peek ?count?</p><p>prioqueueName peekpriority ?count?</p><p>prioqueueName put item prio ?item prio ...?</p><p>prioqueueName size</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package implements a simple priority queue using nested tcl lists.</p>
<p>The command <b>::struct::prioqueue</b> creates a new priority queue with default priority key type <i>-integer</i>. This means that keys given to the <b>put</b> subcommand must have this type.</p>
<p>This also sets the priority ordering. For key types <i>-ascii</i> and <i>-dictionary</i> the data is sorted in ascending order (as with <b>lsort</b> <i>-increasing</i>), thereas for <i>-integer</i> and <i>-real</i> the data is sorted in descending order (as with <b>lsort</b> <i>-decreasing</i>).</p>
<p>Prioqueue names are unrestricted, but may be recognized as options if no priority type is given.</p>
<dl> 
<dt><b>::struct::prioqueue</b> ?<b>-ascii|-dictionary|-integer|-real</b>? ?<i>prioqueueName</i>?</dt> 
<dd>The <b>::struct::prioqueue</b> command creates a new prioqueue object with an associated global Tcl command whose name is <i>prioqueueName</i>. This command may be used to invoke various operations on the prioqueue. It has the following general form:</dd> 
<dt><i>prioqueueName</i> <b>option</b> ?<i>arg arg ...</i>?</dt> 
<dd><b>option</b> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for prioqueue objects:</dd> 
<dt><i>prioqueueName</i> <b>clear</b></dt> 
<dd>Remove all items from the prioqueue.</dd> 
<dt><i>prioqueueName</i> <b>remove</b> <i>item</i></dt> 
<dd>Remove the selected item from this priority queue.</dd> 
<dt><i>prioqueueName</i> <b>destroy</b></dt> 
<dd>Destroy the prioqueue, including its storage space and associated command.</dd> 
<dt><i>prioqueueName</i> <b>get</b> ?<i>count</i>?</dt> 
<dd>Return the front <i>count</i> items of the prioqueue (but not their priorities) and remove them from the prioqueue. If <i>count</i> is not specified, it defaults to 1. If <i>count</i> is 1, the result is a simple string; otherwise, it is a list. If specified, <i>count</i> must be greater than or equal to 1. If there are no or too few items in the prioqueue, this command will throw an error.</dd> 
<dt><i>prioqueueName</i> <b>peek</b> ?<i>count</i>?</dt> 
<dd>Return the front <i>count</i> items of the prioqueue (but not their priorities), without removing them from the prioqueue. If <i>count</i> is not specified, it defaults to 1. If <i>count</i> is 1, the result is a simple string; otherwise, it is a list. If specified, <i>count</i> must be greater than or equal to 1. If there are no or too few items in the queue, this command will throw an error.</dd> 
<dt><i>prioqueueName</i> <b>peekpriority</b> ?<i>count</i>?</dt> 
<dd>Return the front <i>count</i> items priority keys, without removing them from the prioqueue. If <i>count</i> is not specified, it defaults to 1. If <i>count</i> is 1, the result is a simple string; otherwise, it is a list. If specified, <i>count</i> must be greater than or equal to 1. If there are no or too few items in the queue, this command will throw an error.</dd> 
<dt><i>prioqueueName</i> <b>put</b> <i>item prio</i> ?<i>item prio ...</i>?</dt> 
<dd>Put the <i>item</i> or items specified into the prioqueue. <i>prio</i> must be a valid priority key for this type of prioqueue, otherwise an error is thrown and no item is added. Items are inserted at their priority ranking. Items with equal priority are added in the order they were added.</dd> 
<dt><i>prioqueueName</i> <b>size</b></dt> 
<dd>Return the number of items in the prioqueue.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>struct :: prioqueue</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>ordered list, prioqueue, priority queue</p> <h2>CATEGORY</h2>
<p>Data structures</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2003 Michael Schlenker &lt;mic42@users.sourceforge.net&gt;
</pre>
