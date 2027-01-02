---
title: "carrousel(8)"
name: "carrousel"
section: "8"
letter: "c"
url: "/docs/linux/man/8-carrousel/"
description: "carrousel – perform load balancing services"
---

<p><code>carrousel</code> – perform load balancing services</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>carrousel</code></td> <td>[<code>-c</code> <var>config</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Relays incoming connections to any of a number of available backend nodes. Backends register themselves using the transponder(8) program.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-c</code> <var>config</var></dt> 
<dd>Read configuration from <var>config</var> instead of the default configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p>carrousel(8), fair.conf(5), fair(7)</p>
