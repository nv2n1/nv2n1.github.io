---
title: "zt_location(3)"
name: "zt_location"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zt_location/"
description: "zt_location – description of a specific line in a source file"
---

<p><code>zt_location</code> – description of a specific line in a source file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zt.h&gt;
typedef struct zt_location { ... } zt_location;</code></pre><h2>DESCRIPTION</h2>
<p><code>zt_location</code> contains a file name and a line number.</p>
<table> <tr> <td><b>Type</b></td> <td><b>Entry</b></td> <td><b>Description</b></td> </tr> <tr> <td><var>const char *</var></td> <td>filename</td> <td>Name of the source file, from __FILE__</td> </tr> <tr> <td><var>int</var></td> <td>lineno</td> <td>Number of the line in said file, from __LINE__</td> </tr>
</table>
<p>Use <code>ZT_CURRENT_LOCATION</code>() macro to obtain a location describing the current file and line number.</p> <h2>IMPLEMENTATION NOTES</h2>
<p><code>zt_location</code> is used to report the location of failing test checks and assertions.</p> <h2>SEE ALSO</h2>
<p>ZT_CURRENT_LOCATION(3), zt_location_at(3)</p> <h2>HISTORY</h2>
<p><code>zt_location</code> first appeared in libzt 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
