---

title: "ldns_pkt_set_edns_extended_rcode(3)"
name: "ldns_pkt_set_edns_extended_rcode"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_pkt_set_edns_extended_rcode/"
description: "ldns_pkt_edns, ldns_pkt_edns_udp_size, ldns_pkt_edns_extended_rcode, ldns_pkt_edns_version, ldns_pkt_edns_z, ldns_pkt_edns_data, ldns_pkt_set_edns_udp_size, ldns_pkt_set_edns_extended_rcode, ldns_pkt_set_edns_version, ldns_pkt_set_edns_z, ldns_pkt_set_edns_data – ldns_pkt ends0 related functions"
---

<p>ldns_pkt_edns, ldns_pkt_edns_udp_size, ldns_pkt_edns_extended_rcode, ldns_pkt_edns_version, ldns_pkt_edns_z, ldns_pkt_edns_data, ldns_pkt_set_edns_udp_size, ldns_pkt_set_edns_extended_rcode, ldns_pkt_set_edns_version, ldns_pkt_set_edns_z, ldns_pkt_set_edns_data - ldns_pkt ends0 related functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
bool ldns_pkt_edns(const ldns_pkt *packet);
uint16_t ldns_pkt_edns_udp_size(const ldns_pkt *packet);
uint8_t ldns_pkt_edns_extended_rcode(const ldns_pkt *packet);
uint8_t ldns_pkt_edns_version(const ldns_pkt *packet);
uint16_t ldns_pkt_edns_z(const ldns_pkt *packet);
ldns_rdf* ldns_pkt_edns_data(const ldns_pkt *packet);
void ldns_pkt_set_edns_udp_size(ldns_pkt *packet, uint16_t s);
void ldns_pkt_set_edns_extended_rcode(ldns_pkt *packet, uint8_t c);
void ldns_pkt_set_edns_version(ldns_pkt *packet, uint8_t v);
void ldns_pkt_set_edns_z(ldns_pkt *packet, uint16_t z);
void ldns_pkt_set_edns_data(ldns_pkt *packet, ldns_rdf *data);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_pkt_edns</i>() returns true if this packet needs and EDNS rr to be sent. At the moment the only reason is an expected packet size larger than 512 bytes, but for instance dnssec would be a good reason too.</p>
<p><b>packet</b>: the packet to check <br/> Returns true if packet needs edns rr</p>
<p><i>ldns_pkt_edns_udp_size</i>() return the packet's edns udp size <br/> <b>packet</b>: the packet <br/> Returns the size</p>
<p><i>ldns_pkt_edns_extended_rcode</i>() return the packet's edns extended rcode <br/> <b>packet</b>: the packet <br/> Returns the rcode</p>
<p><i>ldns_pkt_edns_version</i>() return the packet's edns version <br/> <b>packet</b>: the packet <br/> Returns the version</p>
<p><i>ldns_pkt_edns_z</i>() return the packet's edns z value <br/> <b>packet</b>: the packet <br/> Returns the z value</p>
<p><i>ldns_pkt_edns_data</i>() return the packet's EDNS data <br/> <b>packet</b>: the packet <br/> Returns the data</p>
<p><i>ldns_pkt_set_edns_udp_size</i>() Set the packet's edns udp size <br/> <b>packet</b>: the packet <br/> <b>s</b>: the size</p>
<p><i>ldns_pkt_set_edns_extended_rcode</i>() Set the packet's edns extended rcode <br/> <b>packet</b>: the packet <br/> <b>c</b>: the code</p>
<p><i>ldns_pkt_set_edns_version</i>() Set the packet's edns version <br/> <b>packet</b>: the packet <br/> <b>v</b>: the version</p>
<p><i>ldns_pkt_set_edns_z</i>() Set the packet's edns z value <br/> <b>packet</b>: the packet <br/> <b>z</b>: the value</p>
<p><i>ldns_pkt_set_edns_data</i>() Set the packet's EDNS data <br/> <b>packet</b>: the packet <br/> <b>data</b>: the data</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_pkt</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
