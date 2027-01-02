---
title: "transponder(8)"
name: "transponder"
section: "8"
letter: "t"
url: "/docs/linux/man/8-transponder/"
description: "transponder – backend node for load balancing services"
---

<p><code>transponder</code> – backend node for load balancing services</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>transponder</code></td> <td>[<code>-c</code> <var>config</var>] <var>address</var> [<var>address</var> <code>...</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>For each <var>address</var> specified, registers with the carrousel(8) program running at that address and announces willingness to serve connections. It also transmits information about the current capacity, so that connections are distributed fairly amongst backend nodes. Multiple addresses may be specified for a single host for multipath routing.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-c</code> <var>config</var></dt> 
<dd>Read configuration from <var>config</var> instead of the default configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p>carrousel(8), fair.conf(5), fair(7)</p>
