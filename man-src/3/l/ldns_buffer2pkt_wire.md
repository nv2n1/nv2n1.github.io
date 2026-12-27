---

title: "ldns_buffer2pkt_wire(3)"
name: "ldns_buffer2pkt_wire"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_buffer2pkt_wire/"
description: "ldns_buffer2pkt_wire – convert buffer/wire format to ldns_pkt"
---

<p>ldns_buffer2pkt_wire – convert buffer/wire format to ldns_pkt</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_status ldns_buffer2pkt_wire(ldns_pkt **packet, const ldns_buffer *buffer);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_buffer2pkt_wire</i>() converts the data in the ldns_buffer (in wire format) to a DNS packet. This function will initialize and allocate memory space for the packet structure.</p>
<p><b>packet</b>: pointer to the structure to hold the packet <br/> <b>buffer</b>: the buffer with the data <br/> Returns LDNS_STATUS_OK if everything succeeds, error otherwise</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
