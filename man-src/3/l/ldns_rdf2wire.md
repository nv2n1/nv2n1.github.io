---

title: "ldns_rdf2wire(3)"
name: "ldns_rdf2wire"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rdf2wire/"
description: "ldns_rr2wire, ldns_pkt2wire, ldns_rdf2wire – conversion functions"
---

<p>ldns_rr2wire, ldns_pkt2wire, ldns_rdf2wire – conversion functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_status ldns_rr2wire(uint8_t **dest, const ldns_rr *rr, int section, size_t *size);
ldns_status ldns_pkt2wire(uint8_t **dest, const ldns_pkt *p, size_t *size);
ldns_status ldns_rdf2wire(uint8_t **dest, const ldns_rdf *rdf, size_t *size);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_rr2wire</i>() Allocates an array of uint8_t at dest, and puts the wireformat of the given rr in that array. The result_size value contains the length of the array, if it succeeds, and 0 otherwise (in which case the function also returns NULL)</p>
<p>If the section argument is LDNS_SECTION_QUESTION, data like ttl and rdata are not put into the result</p>
<p><b>dest</b>: pointer to the array of bytes to be created <br/> <b>rr</b>: the rr to convert <br/> <b>section</b>: the rr section, determines how the rr is written. <br/> <b>size</b>: the size of the converted result</p>
<p><i>ldns_pkt2wire</i>() Allocates an array of uint8_t at dest, and puts the wireformat of the given packet in that array. The result_size value contains the length of the array, if it succeeds, and 0 otherwise (in which case the function also returns NULL)</p>
<p><b>dest</b>: pointer to the array of bytes to be created <br/> <b>p</b>: the packet to convert <br/> <b>size</b>: the size of the converted result</p>
<p><i>ldns_rdf2wire</i>() Allocates an array of uint8_t at dest, and puts the wireformat of the given rdf in that array. The result_size value contains the length of the array, if it succeeds, and 0 otherwise (in which case the function also returns NULL)</p>
<p><b>dest</b>: pointer to the array of bytes to be created <br/> <b>rdf</b>: the rdata field to convert <br/> <b>size</b>: the size of the converted result</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_wire2rr</i>, <i>ldns_wire2pkt</i>, <i>ldns_wire2rdf</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
