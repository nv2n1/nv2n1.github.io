---
title: "umad_debug(3)"
name: "umad_debug"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_debug/"
description: "umad_debug – set debug level"
---

<p>umad_debug – set debug level</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_debug(int level);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_debug()</b> sets the umad library internal debug level to <i>level.</i> The following debug levels are supported: 0 - no debug (the default), 1 - basic debug information, 2 - verbose debug information. Negative values are ignored in terms of set. Note that the current debug level can be queried by passing a negative value as <i>level.</i></p> <h2>RETURN VALUE</h2>
<p><b>umad_debug()</b> returns the actual debug level.</p> <h2>AUTHORS</h2>
<dl> 
<dt>Hal Rosenstock &lt;halr@voltaire.com&gt;</dt> 
 
<dt>Dotan Barak &lt;dotanb@mellanox.co.il&gt;</dt> 

</dl>
