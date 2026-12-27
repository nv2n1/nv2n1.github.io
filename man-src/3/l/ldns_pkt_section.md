---

title: "ldns_pkt_section(3)"
name: "ldns_pkt_section"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_pkt_section/"
description: "ldns_pkt, ldns_pkt_section, ldns_pkt_type – request or answer packets types"
---

<p>ldns_pkt, ldns_pkt_section, ldns_pkt_type – request or answer packets types</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_pkt_section();
ldns_pkt_type();</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_pkt</i> <br/> DNS packet</p>
<p>This structure contains a complete DNS packet (either a query or an answer)</p>
<p>It is the complete representation of what you actually send to a <br/> nameserver, and what it sends back (assuming you are the client here). <br/> struct ldns_struct_pkt <br/> { <br/> <b>Header section:</b> <br/> ldns_hdr *_header; <br/> /* extra items needed in a packet */ <br/> <b>an rdf (A or AAAA) with the IP address of the server it is from:</b> <br/> ldns_rdf *_answerfrom; <br/> <b>Timestamp of the time the packet was sent or created:</b> <br/> struct timeval timestamp; <br/> <b>The duration of the query this packet is an answer to:</b> <br/> uint32_t _querytime; <br/> <b>The size of the wire format of the packet in octets:</b> <br/> size_t _size; <br/> <b>Optional tsig rr:</b> <br/> ldns_rr *_tsig_rr; <br/> <b>EDNS0 available buffer size, see RFC2671:</b> <br/> uint16_t _edns_udp_size; <br/> <b>EDNS0 Extended rcode:</b> <br/> uint8_t _edns_extended_rcode; <br/> <b>EDNS Version:</b> <br/> uint8_t _edns_version; <br/> /* OPT pseudo-RR presence flag */ <br/> uint8_t _edns_present; <br/> <b>Reserved EDNS data bits:</b> <br/> uint16_t _edns_z; <br/> <b>Arbitrary EDNS rdata:</b> <br/> ldns_rdf *_edns_data; <br/> <b>Structed EDNS data:</b> <br/> ldns_edns_option_list *_edns_list; <br/> <b>Question section:</b> <br/> ldns_rr_list	*_question; <br/> <b>Answer section:</b> <br/> ldns_rr_list	*_answer; <br/> <b>Authority section:</b> <br/> ldns_rr_list	*_authority; <br/> <b>Additional section:</b> <br/> ldns_rr_list	*_additional; <br/> }; <br/> typedef struct ldns_struct_pkt ldns_pkt;</p>
<p><i>ldns_pkt_section</i>()</p>
<p><i>ldns_pkt_type</i>()</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_pkt_new</i>, <i>ldns_pkt_free</i>, <i>ldns_pkt_print</i>, <i>ldns_pkt_query_new</i>, <i>ldns_pkt_query_new_frm_str</i>, <i>ldns_pkt_reply_type</i>, <i>ldns_pkt_id</i>, <i>ldns_pkt_qr</i>, <i>ldns_pkt_aa</i>, <i>ldns_pkt_tc</i>, <i>ldns_pkt_rd</i>, <i>ldns_pkt_cd</i>, <i>ldns_pkt_ra</i>, <i>ldns_pkt_ad</i>, <i>ldns_pkt_get_opcode</i>, <i>ldns_pkt_get_rcode</i>, <i>ldns_pkt_qdcount</i>, <i>ldns_pkt_ancount</i>, <i>ldns_pkt_nscount</i>, <i>ldns_pkt_arcount</i>, <i>ldns_pkt_answerfrom</i>, <i>ldns_pkt_querytime</i>, <i>ldns_pkt_size</i>, <i>ldns_pkt_tsig</i>, <i>ldns_pkt_question</i>, <i>ldns_pkt_answer</i>, <i>ldns_pkt_authority</i>, <i>ldns_pkt_additional</i>, <i>ldns_pkt_get_section_clone</i>, <i>ldns_pkt_rr_list_by_name</i>, <i>ldns_pkt_rr_list_by_type</i>, <i>ldns_pkt_rr_list_by_name_and_type</i>, <i>ldns_pkt_set_flags</i>, <i>ldns_pkt_set_id</i>, <i>ldns_pkt_set_qr</i>, <i>ldns_pkt_set_aa</i>, <i>ldns_pkt_set_tc</i>, <i>ldns_pkt_set_rd</i>, <i>ldns_pkt_set_cd</i>, <i>ldns_pkt_set_ra</i>, <i>ldns_pkt_set_ad</i>, <i>ldns_pkt_set_opcode</i>, <i>ldns_pkt_set_rcode</i>, <i>ldns_pkt_set_qdcount</i>, <i>ldns_pkt_set_ancount</i>, <i>ldns_pkt_set_nscount</i>, <i>ldns_pkt_set_arcount</i>, <i>ldns_pkt_set_answerfrom</i>, <i>ldns_pkt_set_querytime</i>, <i>ldns_pkt_set_size</i>, <i>ldns_pkt_set_section_count</i>, <i>ldns_pkt_set_tsig</i>, <i>ldns_pkt_edns</i>, <i>ldns_pkt_edns_udp_size</i>, <i>ldns_pkt_edns_extended_rcode</i>, <i>ldns_pkt_edns_version</i>, <i>ldns_pkt_edns_z</i>, <i>ldns_pkt_edns_unassigned</i>, <i>ldns_pkt_edns_data</i>, <i>ldns_pkt_set_edns_udp_size</i>, <i>ldns_pkt_set_edns_extended_rcode</i>, <i>ldns_pkt_set_edns_version</i>, <i>ldns_pkt_set_edns_z</i>, <i>ldns_pkt_set_edns_unassigned</i>, <i>ldns_pkt_set_edns_data</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
