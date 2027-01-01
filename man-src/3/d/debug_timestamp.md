---
title: "debug_timestamp(3)"
name: "debug_timestamp"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debug_timestamp/"
description: "debug::timestamp – debug narrative – timestamping"
---

<p>debug::timestamp – debug narrative - timestamping</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require debug::timestamp ?1.1?</p><p>package require debug ?1.0.7?</p><p>debug timestamp</p><pre><code></code></pre> <h2>API</h2>
<dl> 
<dt><b>debug</b> <b>timestamp</b></dt> 
<dd>This method returns millisecond timing information since a baseline or last call, making it useful in a tag-specific prefix to automatically provide caller information for all uses of the tag. Or in a message, when only specific places need such detail.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>debug</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>debug, log, narrative, timestamps, trace</p> <h2>CATEGORY</h2>
<p>debugging, tracing, and logging</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 200?, Colin McCormack, Wub Server Utilities
Copyright (c) 2012, Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
