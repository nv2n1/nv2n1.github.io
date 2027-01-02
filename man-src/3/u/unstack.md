---
title: "unstack(3)"
name: "unstack"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unstack/"
description: "unstack – Unstacking channels"
---

<p>unstack – Unstacking channels</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.2?</p><p>package require Trf ?2.1.3?</p><p>unstack channel</p><h2>DESCRIPTION</h2>
<p>The command <b>unstack</b> is an interface to the public Tcl API function <b>TclUnstackChannel</b>. It unstacks the topmost transformation from the specified channel if there is any.</p>
<dl> 
<dt><b>unstack</b> <i>channel</i></dt> 
<dd>Removes the topmost transformation from the specified <i>channel</i>. If the <i>channel</i> has no transformation associated with it it will be closed. In other words, in this situation the command is equivalent to <b>close</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>trf-intro</p> <h2>KEYWORDS</h2>
<p>removal, transformation, unstacking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1996-2003, Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
