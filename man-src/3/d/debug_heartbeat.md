---
title: "debug_heartbeat(3)"
name: "debug_heartbeat"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debug_heartbeat/"
description: "debug::heartbeat – debug narrative – heartbeat"
---

<p>debug::heartbeat – debug narrative - heartbeat</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require debug::heartbeat ?1.0.2?</p><p>package require debug ?1?</p><p>debug heartbeat ?delta?</p><pre><code></code></pre> <h2>API</h2>
<dl> 
<dt><b>debug</b> <b>heartbeat</b> ?<i>delta</i>?</dt> 
<dd>This method activates or disables a heartbeat with which to monitor the event loop of an event-based Tcl application. <p>It reserves the debug tag <b>heartbeat</b> for its operation and writes a message every <i>delta</i> milliseconds.</p> <p>A <i>delta</i>-value &lt;= 0 disables the heartbeat.</p> <p>The message produced by the heartbeat contains a sequence counter and the time in milliseconds since the last beat, thus providing insight into timing variationsn and deviations from the nominal <i>delta</i>.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>debug</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>debug, heartbeat, log, narrative, trace</p> <h2>CATEGORY</h2>
<p>debugging, tracing, and logging</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 200?, Colin McCormack, Wub Server Utilities
Copyright (c) 2012, Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
