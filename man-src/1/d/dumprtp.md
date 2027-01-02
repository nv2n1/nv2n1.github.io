---
title: "dumprtp(1)"
name: "dumprtp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dumprtp/"
description: "dumprtp – get an RTP unicast/multicast/broadcast stream and output it"
---

<p>dumprtp – get an RTP unicast/multicast/broadcast stream and output it</p>
 <h2>SYNOPSIS</h2>
<pre><code>ts_filter [ip_addr port]</code></pre><h2>DESCRIPTION</h2>
<p><b>dumprtp</b> fetches a unicast,broadcast or multicast stream from an IP address and outputs it to stdout. It may be used with <b>dvbstream</b> to broadcast, for example, DVB video and audio over a LAN.</p>
<p>With no arguments, <b>dumprtp</b> outputs from multicast address <i>224.0.1.2</i>, port <i>5004</i> by default (this is the default used by <b>dvbstream</b>. To change this, give the address and the port number on the command line.</p>

 <h2>SEE ALSO</h2>
<p><b>mpegtools(1)</b> and <b>dvbstream(1).</b></p>
 <h2>AUTHORS</h2>
<p><b>dumprtp</b> was written by David Podeur (&lt;david@convergence.de&gt;) for Convergence integrated media GmbH and is made available under the GNU General Public License.</p>
<p>This man page was written by Alastair McKinstry, &lt;mckinstry@computer.org&gt;.</p>
