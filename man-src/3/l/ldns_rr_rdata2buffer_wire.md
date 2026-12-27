---

title: "ldns_rr_rdata2buffer_wire(3)"
name: "ldns_rr_rdata2buffer_wire"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_rr_rdata2buffer_wire/"
description: "ldns_pkt2buffer_str, ldns_pktheader2buffer_str, ldns_rr2buffer_str, ldns_rr_list2buffer_str, ldns_rdf2buffer_str, ldns_key2buffer_str, ldns_pkt2buffer_wire, ldns_rr2buffer_wire, ldns_rdf2buffer_wire, ldns_rrsig2buffer_wire, ldns_rr_rdata2buffer_wire – lower level conversions"
---

<p>ldns_pkt2buffer_str, ldns_pktheader2buffer_str, ldns_rr2buffer_str, ldns_rr_list2buffer_str, ldns_rdf2buffer_str, ldns_key2buffer_str, ldns_pkt2buffer_wire, ldns_rr2buffer_wire, ldns_rdf2buffer_wire, ldns_rrsig2buffer_wire, ldns_rr_rdata2buffer_wire - lower level conversions</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_status ldns_pkt2buffer_str(ldns_buffer *output, const ldns_pkt *pkt);
ldns_status ldns_pktheader2buffer_str(ldns_buffer *output, const ldns_pkt *pkt);
ldns_status ldns_rr2buffer_str(ldns_buffer *output, const ldns_rr *rr);
ldns_status ldns_rr_list2buffer_str(ldns_buffer *output, const ldns_rr_list *list);
ldns_status ldns_rdf2buffer_str(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_key2buffer_str(ldns_buffer *output, const ldns_key *k);
ldns_status ldns_pkt2buffer_wire(ldns_buffer *output, const ldns_pkt *pkt);
ldns_status ldns_rr2buffer_wire(ldns_buffer *output, const ldns_rr *rr, int section);
ldns_status ldns_rdf2buffer_wire(ldns_buffer *output, const ldns_rdf *rdf);
ldns_status ldns_rrsig2buffer_wire(ldns_buffer *output, const ldns_rr *sigrr);
ldns_status ldns_rr_rdata2buffer_wire(ldns_buffer *output, const ldns_rr *rr);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_pkt2buffer_str</i>() Converts the data in the DNS packet to presentation format (as char *) and appends it to the given buffer</p>
<p><b>output</b>: pointer to the buffer to append the data to <br/> <b>pkt</b>: the pointer to the packet to convert <br/> Returns status</p>
<p><i>ldns_pktheader2buffer_str</i>() Converts the header of a packet to presentation format and appends it to the output buffer <br/> <b>output</b>: the buffer to append output to <br/> <b>pkt</b>: the packet to convert the header of <br/> Returns ldns_status</p>
<p><i>ldns_rr2buffer_str</i>() Converts the data in the resource record to presentation format (as char *) and appends it to the given buffer. The presentation format of DNSKEY record is annotated with comments giving the id, type and size of the key.</p>
<p><b>output</b>: pointer to the buffer to append the data to <br/> <b>rr</b>: the pointer to the rr field to convert <br/> Returns status</p>
<p><i>ldns_rr_list2buffer_str</i>() Converts a rr_list to presentation format and appends it to the output buffer <br/> <b>output</b>: the buffer to append output to <br/> <b>list</b>: the ldns_rr_list to print <br/> Returns ldns_status</p>
<p><i>ldns_rdf2buffer_str</i>() Converts the data in the rdata field to presentation format (as char *) and appends it to the given buffer</p>
<p><b>output</b>: pointer to the buffer to append the data to <br/> <b>rdf</b>: the pointer to the rdafa field containing the data <br/> Returns status</p>
<p><i>ldns_key2buffer_str</i>() Converts the data in the DNS packet to presentation format (as char *) and appends it to the given buffer</p>
<p><b>output</b>: pointer to the buffer to append the data to <br/> <b>k</b>: the pointer to the private key to convert <br/> Returns status</p>
<p><i>ldns_pkt2buffer_wire</i>() Copies the packet data to the buffer in wire format <br/> <b>*output</b>: buffer to append the result to <br/> <b>*pkt</b>: packet to convert <br/> Returns ldns_status</p>
<p><i>ldns_rr2buffer_wire</i>() Copies the rr data to the buffer in wire format <br/> <b>*output</b>: buffer to append the result to <br/> <b>*rr</b>: resource record to convert <br/> <b>section</b>: the section in the packet this rr is supposed to be in (to determine whether to add rdata or not) <br/> Returns ldns_status</p>
<p><i>ldns_rdf2buffer_wire</i>() Copies the rdata data to the buffer in wire format <br/> <b>*output</b>: buffer to append the result to <br/> <b>*rdf</b>: rdata to convert <br/> Returns ldns_status</p>
<p><i>ldns_rrsig2buffer_wire</i>() Converts a rrsig to wireformat BUT EXCLUDE the rrsig rdata This is needed in DNSSEC verification <br/> <b>output</b>: buffer to append the result to <br/> <b>sigrr</b>: signature rr to operate on <br/> Returns ldns_status</p>
<p><i>ldns_rr_rdata2buffer_wire</i>() Converts an rr's rdata to wireformat, while excluding the ownername and all the stuff before the rdata. This is needed in DNSSEC keytag calculation, the ds calculation from the key and maybe elsewhere.</p>
<p><b>*output</b>: buffer where to put the result <br/> <b>*rr</b>: rr to operate on <br/> Returns ldns_status</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_pkt2str</i>, <i>ldns_rr2str</i>, <i>ldns_rdf2str</i>, <i>ldns_rr_list2str</i>, <i>ldns_key2str</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
