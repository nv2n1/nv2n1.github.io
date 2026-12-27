---

title: "ldns_wire2dname(3)"
name: "ldns_wire2dname"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_wire2dname/"
description: "ldns_wire2rr, ldns_wire2pkt, ldns_wire2rdf, ldns_wire2dname – convert from wire format to host type"
---

<p>ldns_wire2rr, ldns_wire2pkt, ldns_wire2rdf, ldns_wire2dname – convert from wire format to host type</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_status ldns_wire2rr(ldns_rr **rr, const uint8_t *wire, size_t max, size_t *pos, ldns_pkt_section section);
ldns_status ldns_wire2pkt(ldns_pkt **packet, const uint8_t *data, size_t len);
ldns_status ldns_wire2rdf(ldns_rr *rr, const uint8_t *wire, size_t max, size_t *pos);
ldns_status ldns_wire2dname(ldns_rdf **dname, const uint8_t *wire, size_t max, size_t *pos);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_wire2rr</i>() converts the data on the uint8_t bytearray (in wire format) to a DNS resource record. This function will initialize and allocate memory space for the rr structure. The length of the wiredata of this rr is added to the *pos value.</p>
<p><b>rr</b>: pointer to the structure to hold the rdata value <br/> <b>wire</b>: pointer to the buffer with the data <br/> <b>max</b>: the length of the data buffer (in bytes) <br/> <b>pos</b>: the position of the rr in the buffer (ie. the number of bytes from the start of the buffer) <br/> <b>section</b>: the section in the packet the rr is meant for <br/> Returns LDNS_STATUS_OK if everything succeeds, error otherwise</p>
<p><i>ldns_wire2pkt</i>() converts the data on the uint8_t bytearray (in wire format) to a DNS packet. This function will initialize and allocate memory space for the packet structure.</p>
<p><b>packet</b>: pointer to the structure to hold the packet <br/> <b>data</b>: pointer to the buffer with the data <br/> <b>len</b>: the length of the data buffer (in bytes) <br/> Returns LDNS_STATUS_OK if everything succeeds, error otherwise</p>
<p><i>ldns_wire2rdf</i>() converts the data on the uint8_t bytearray (in wire format) to DNS rdata fields, and adds them to the list of rdfs of the given rr. This function will initialize and allocate memory space for the dname structures. The length of the wiredata of these rdfs is added to the *pos value.</p>
<p>All rdfs belonging to the RR are read; the rr should have no rdfs yet. An error is returned if the format cannot be parsed.</p>
<p><b>rr</b>: pointer to the ldns_rr structure to hold the rdata value <br/> <b>wire</b>: pointer to the buffer with the data <br/> <b>max</b>: the length of the data buffer (in bytes) <br/> <b>pos</b>: the position of the rdf in the buffer (ie. the number of bytes from the start of the buffer) <br/> Returns LDNS_STATUS_OK if everything succeeds, error otherwise</p>
<p><i>ldns_wire2dname</i>() converts the data on the uint8_t bytearray (in wire format) to a DNS dname rdata field. This function will initialize and allocate memory space for the dname structure. The length of the wiredata of this rdf is added to the *pos value.</p>
<p><b>dname</b>: pointer to the structure to hold the rdata value <br/> <b>wire</b>: pointer to the buffer with the data <br/> <b>max</b>: the length of the data buffer (in bytes) <br/> <b>pos</b>: the position of the rdf in the buffer (ie. the number of bytes from the start of the buffer) <br/> Returns LDNS_STATUS_OK if everything succeeds, error otherwise</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_rr2wire</i>, <i>ldns_pkt2wire</i>, <i>ldns_rdf2wire</i>, <i>ldns_dname2wire</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
