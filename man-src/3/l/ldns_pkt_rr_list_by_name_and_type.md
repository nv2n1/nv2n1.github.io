---

title: "ldns_pkt_rr_list_by_name_and_type(3)"
name: "ldns_pkt_rr_list_by_name_and_type"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_pkt_rr_list_by_name_and_type/"
description: "ldns_pkt_id, ldns_pkt_qr, ldns_pkt_aa, ldns_pkt_tc, ldns_pkt_rd, ldns_pkt_cd, ldns_pkt_ra, ldns_pkt_ad, ldns_pkt_get_opcode, ldns_pkt_get_rcode, ldns_pkt_qdcount, ldns_pkt_ancount, ldns_pkt_nscount, ldns_pkt_arcount, ldns_pkt_answerfrom, ldns_pkt_querytime, ldns_pkt_size, ldns_pkt_tsig, ldns_pkt_question, ldns_pkt_answer, ldns_pkt_authority, ldns_pkt_additional, ldns_pkt_get_section_clone, ldns_pkt_rr_list_by_name, ldns_pkt_rr_list_by_type, ldns_pkt_rr_list_by_name_and_type – get ldns_pkt attributes"
---

<p>ldns_pkt_id, ldns_pkt_qr, ldns_pkt_aa, ldns_pkt_tc, ldns_pkt_rd, ldns_pkt_cd, ldns_pkt_ra, ldns_pkt_ad, ldns_pkt_get_opcode, ldns_pkt_get_rcode, ldns_pkt_qdcount, ldns_pkt_ancount, ldns_pkt_nscount, ldns_pkt_arcount, ldns_pkt_answerfrom, ldns_pkt_querytime, ldns_pkt_size, ldns_pkt_tsig, ldns_pkt_question, ldns_pkt_answer, ldns_pkt_authority, ldns_pkt_additional, ldns_pkt_get_section_clone, ldns_pkt_rr_list_by_name, ldns_pkt_rr_list_by_type, ldns_pkt_rr_list_by_name_and_type - get ldns_pkt attributes</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_pkt_id();
bool ldns_pkt_qr(const ldns_pkt *p);
bool ldns_pkt_aa(const ldns_pkt *p);
bool ldns_pkt_tc(const ldns_pkt *p);
bool ldns_pkt_rd(const ldns_pkt *p);
bool ldns_pkt_cd(const ldns_pkt *p);
bool ldns_pkt_ra(const ldns_pkt *p);
bool ldns_pkt_ad(const ldns_pkt *p);
ldns_pkt_opcode ldns_pkt_get_opcode(const ldns_pkt *p);
ldns_pkt_rcode ldns_pkt_get_rcode(const ldns_pkt *p);
uint16_t ldns_pkt_qdcount(const ldns_pkt *p);
uint16_t ldns_pkt_ancount(const ldns_pkt *p);
uint16_t ldns_pkt_nscount(const ldns_pkt *p);
uint16_t ldns_pkt_arcount(const ldns_pkt *p);
ldns_rdf* ldns_pkt_answerfrom(const ldns_pkt *p);
uint32_t ldns_pkt_querytime(const ldns_pkt *p);
size_t ldns_pkt_size(const ldns_pkt *p);
ldns_rr* ldns_pkt_tsig(const ldns_pkt *p);
ldns_rr_list* ldns_pkt_question(const ldns_pkt *p);
ldns_rr_list* ldns_pkt_answer(const ldns_pkt *p);
ldns_rr_list* ldns_pkt_authority(const ldns_pkt *p);
ldns_rr_list* ldns_pkt_additional(const ldns_pkt *p);
ldns_rr_list* ldns_pkt_get_section_clone(const ldns_pkt *p, ldns_pkt_section s);
ldns_rr_list* ldns_pkt_rr_list_by_name(const ldns_pkt *p, const ldns_rdf *r, ldns_pkt_section s);
ldns_rr_list* ldns_pkt_rr_list_by_type(const ldns_pkt *p, ldns_rr_type t, ldns_pkt_section s);
ldns_rr_list* ldns_pkt_rr_list_by_name_and_type(const ldns_pkt *packet, const ldns_rdf *ownername, ldns_rr_type type, ldns_pkt_section sec);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_pkt_id</i>()</p>
<p><i>ldns_pkt_qr</i>() Read the packet's qr bit <br/> <b>p</b>: the packet <br/> Returns value of the bit</p>
<p><i>ldns_pkt_aa</i>() Read the packet's aa bit <br/> <b>p</b>: the packet <br/> Returns value of the bit</p>
<p><i>ldns_pkt_tc</i>() Read the packet's tc bit <br/> <b>p</b>: the packet <br/> Returns value of the bit</p>
<p><i>ldns_pkt_rd</i>() Read the packet's rd bit <br/> <b>p</b>: the packet <br/> Returns value of the bit</p>
<p><i>ldns_pkt_cd</i>() Read the packet's cd bit <br/> <b>p</b>: the packet <br/> Returns value of the bit</p>
<p><i>ldns_pkt_ra</i>() Read the packet's ra bit <br/> <b>p</b>: the packet <br/> Returns value of the bit</p>
<p><i>ldns_pkt_ad</i>() Read the packet's ad bit <br/> <b>p</b>: the packet <br/> Returns value of the bit</p>
<p><i>ldns_pkt_get_opcode</i>() Read the packet's code <br/> <b>p</b>: the packet <br/> Returns the opcode</p>
<p><i>ldns_pkt_get_rcode</i>() Return the packet's response code <br/> <b>p</b>: the packet <br/> Returns the response code</p>
<p><i>ldns_pkt_qdcount</i>() Return the packet's qd count <br/> <b>p</b>: the packet <br/> Returns the qd count</p>
<p><i>ldns_pkt_ancount</i>() Return the packet's an count <br/> <b>p</b>: the packet <br/> Returns the an count</p>
<p><i>ldns_pkt_nscount</i>() Return the packet's ns count <br/> <b>p</b>: the packet <br/> Returns the ns count</p>
<p><i>ldns_pkt_arcount</i>() Return the packet's ar count <br/> <b>p</b>: the packet <br/> Returns the ar count</p>
<p><i>ldns_pkt_answerfrom</i>() Return the packet's answerfrom <br/> <b>p</b>: packet <br/> Returns the name of the server</p>
<p><i>ldns_pkt_querytime</i>() Return the packet's querytime <br/> <b>p</b>: the packet <br/> Returns the querytime</p>
<p><i>ldns_pkt_size</i>() Return the packet's size in bytes <br/> <b>p</b>: the packet <br/> Returns the size</p>
<p><i>ldns_pkt_tsig</i>() Return the packet's tsig pseudo rr's <br/> <b>p</b>: the packet <br/> Returns the tsig rr</p>
<p><i>ldns_pkt_question</i>() Return the packet's question section <br/> <b>p</b>: the packet <br/> Returns the section</p>
<p><i>ldns_pkt_answer</i>() Return the packet's answer section <br/> <b>p</b>: the packet <br/> Returns the section</p>
<p><i>ldns_pkt_authority</i>() Return the packet's authority section <br/> <b>p</b>: the packet <br/> Returns the section</p>
<p><i>ldns_pkt_additional</i>() Return the packet's additional section <br/> <b>p</b>: the packet <br/> Returns the section</p>
<p><i>ldns_pkt_get_section_clone</i>() return all the rr_list's in the packet. Clone the lists, instead of returning pointers. <br/> <b>p</b>: the packet to look in <br/> <b>s</b>: what section(s) to return <br/> Returns ldns_rr_list with the rr's or NULL if none were found</p>
<p><i>ldns_pkt_rr_list_by_name</i>() return all the rr with a specific name from a packet. Optionally specify from which section in the packet <br/> <b>p</b>: the packet <br/> <b>r</b>: the name <br/> <b>s</b>: the packet's section <br/> Returns a list with the rr's or NULL if none were found</p>
<p><i>ldns_pkt_rr_list_by_type</i>() return all the rr with a specific type from a packet. Optionally specify from which section in the packet <br/> <b>p</b>: the packet <br/> <b>t</b>: the type <br/> <b>s</b>: the packet's section <br/> Returns a list with the rr's or NULL if none were found</p>
<p><i>ldns_pkt_rr_list_by_name_and_type</i>() return all the rr with a specific type and type from a packet. Optionally specify from which section in the packet <br/> <b>packet</b>: the packet <br/> <b>ownername</b>: the name <br/> <b>type</b>: the type <br/> <b>sec</b>: the packet's section <br/> Returns a list with the rr's or NULL if none were found</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_pkt</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
