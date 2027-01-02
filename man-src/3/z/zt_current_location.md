---
title: "ZT_CURRENT_LOCATION(3)"
name: "zt_current_location"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_current_location/"
description: "ZT_CURRENT_LOCATION – get the current location in the source file"
---

<p><code>ZT_CURRENT_LOCATION</code> – get the current location in the source file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
#define ZT_CURRENT_LOCATION() zt_location_at(__FILE__, __LINE__)</code></pre><h2>DESCRIPTION</h2>
<p><code>ZT_CURRENT_LOCATION</code> provides <code>zt_location</code> describing the location of the source file invoking the macro.</p> <h2>RETURN VALUES</h2>
<p>A <code>zt_location</code> containing the current values of <code>__FILE__</code> and <code>__LINE</code>.</p> <h2>SEE ALSO</h2>
<p>zt_location_at(3), zt_location(3)</p> <h2>HISTORY</h2>
<p><code>ZT_CURRENT_LOCATION</code> first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
