---

title: "ldns_pkt_set_section_count(3)"
name: "ldns_pkt_set_section_count"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_pkt_set_section_count/"
description: "ldns_pkt_set_flags, ldns_pkt_set_id, ldns_pkt_set_qr, ldns_pkt_set_aa, ldns_pkt_set_tc, ldns_pkt_set_rd, ldns_pkt_set_cd, ldns_pkt_set_ra, ldns_pkt_set_ad, ldns_pkt_set_opcode, ldns_pkt_set_rcode, ldns_pkt_set_qdcount, ldns_pkt_set_ancount, ldns_pkt_set_nscount, ldns_pkt_set_arcount, ldns_pkt_set_answerfrom, ldns_pkt_set_querytime, ldns_pkt_set_size, ldns_pkt_set_section_count, ldns_pkt_set_tsig – set ldns_pkt attributes"
---

<p>ldns_pkt_set_flags, ldns_pkt_set_id, ldns_pkt_set_qr, ldns_pkt_set_aa, ldns_pkt_set_tc, ldns_pkt_set_rd, ldns_pkt_set_cd, ldns_pkt_set_ra, ldns_pkt_set_ad, ldns_pkt_set_opcode, ldns_pkt_set_rcode, ldns_pkt_set_qdcount, ldns_pkt_set_ancount, ldns_pkt_set_nscount, ldns_pkt_set_arcount, ldns_pkt_set_answerfrom, ldns_pkt_set_querytime, ldns_pkt_set_size, ldns_pkt_set_section_count, ldns_pkt_set_tsig - set ldns_pkt attributes</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
bool ldns_pkt_set_flags(ldns_pkt *pkt, uint16_t flags);
void ldns_pkt_set_id(ldns_pkt *p, uint16_t id);
void ldns_pkt_set_qr(ldns_pkt *p, bool b);
void ldns_pkt_set_aa(ldns_pkt *p, bool b);
void ldns_pkt_set_tc(ldns_pkt *p, bool b);
void ldns_pkt_set_rd(ldns_pkt *p, bool b);
void ldns_pkt_set_cd(ldns_pkt *p, bool b);
void ldns_pkt_set_ra(ldns_pkt *p, bool b);
void ldns_pkt_set_ad(ldns_pkt *p, bool b);
void ldns_pkt_set_opcode(ldns_pkt *p, ldns_pkt_opcode c);
void ldns_pkt_set_rcode(ldns_pkt *p, uint8_t c);
void ldns_pkt_set_qdcount(ldns_pkt *p, uint16_t c);
void ldns_pkt_set_ancount(ldns_pkt *p, uint16_t c);
void ldns_pkt_set_nscount(ldns_pkt *p, uint16_t c);
void ldns_pkt_set_arcount(ldns_pkt *p, uint16_t c);
void ldns_pkt_set_answerfrom(ldns_pkt *p, ldns_rdf *r);
void ldns_pkt_set_querytime(ldns_pkt *p, uint32_t t);
void ldns_pkt_set_size(ldns_pkt *p, size_t s);
void ldns_pkt_set_section_count(ldns_pkt *p, ldns_pkt_section s, uint16_t x);
void ldns_pkt_set_tsig(ldns_pkt *p, ldns_rr *t);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_pkt_set_flags</i>() sets the flags in a packet. <br/> <b>pkt</b>: the packet to operate on <br/> <b>flags</b>: ORed values: LDNS_QR| LDNS_AR for instance <br/> Returns true on success otherwise false</p>
<p><i>ldns_pkt_set_id</i>() Set the packet's id <br/> <b>p</b>: the packet <br/> <b>id</b>: the id to set</p>
<p><i>ldns_pkt_set_qr</i>() Set the packet's qr bit <br/> <b>p</b>: the packet <br/> <b>b</b>: the value to set (boolean)</p>
<p><i>ldns_pkt_set_aa</i>() Set the packet's aa bit <br/> <b>p</b>: the packet <br/> <b>b</b>: the value to set (boolean)</p>
<p><i>ldns_pkt_set_tc</i>() Set the packet's tc bit <br/> <b>p</b>: the packet <br/> <b>b</b>: the value to set (boolean)</p>
<p><i>ldns_pkt_set_rd</i>() Set the packet's rd bit <br/> <b>p</b>: the packet <br/> <b>b</b>: the value to set (boolean)</p>
<p><i>ldns_pkt_set_cd</i>() Set the packet's cd bit <br/> <b>p</b>: the packet <br/> <b>b</b>: the value to set (boolean)</p>
<p><i>ldns_pkt_set_ra</i>() Set the packet's ra bit <br/> <b>p</b>: the packet <br/> <b>b</b>: the value to set (boolean)</p>
<p><i>ldns_pkt_set_ad</i>() Set the packet's ad bit <br/> <b>p</b>: the packet <br/> <b>b</b>: the value to set (boolean)</p>
<p><i>ldns_pkt_set_opcode</i>() Set the packet's opcode <br/> <b>p</b>: the packet <br/> <b>c</b>: the opcode</p>
<p><i>ldns_pkt_set_rcode</i>() Set the packet's response code <br/> <b>p</b>: the packet <br/> <b>c</b>: the rcode</p>
<p><i>ldns_pkt_set_qdcount</i>() Set the packet's qd count <br/> <b>p</b>: the packet <br/> <b>c</b>: the count</p>
<p><i>ldns_pkt_set_ancount</i>() Set the packet's an count <br/> <b>p</b>: the packet <br/> <b>c</b>: the count</p>
<p><i>ldns_pkt_set_nscount</i>() Set the packet's ns count <br/> <b>p</b>: the packet <br/> <b>c</b>: the count</p>
<p><i>ldns_pkt_set_arcount</i>() Set the packet's arcount <br/> <b>p</b>: the packet <br/> <b>c</b>: the count</p>
<p><i>ldns_pkt_set_answerfrom</i>() Set the packet's answering server <br/> <b>p</b>: the packet <br/> <b>r</b>: the address</p>
<p><i>ldns_pkt_set_querytime</i>() Set the packet's query time <br/> <b>p</b>: the packet <br/> <b>t</b>: the querytime in msec</p>
<p><i>ldns_pkt_set_size</i>() Set the packet's size <br/> <b>p</b>: the packet <br/> <b>s</b>: the size</p>
<p><i>ldns_pkt_set_section_count</i>() Set a packet's section count to x <br/> <b>p</b>: the packet <br/> <b>s</b>: the section <br/> <b>x</b>: the section count</p>
<p><i>ldns_pkt_set_tsig</i>() Set the packet's tsig rr <br/> <b>p</b>: the packet <br/> <b>t</b>: the tsig rr</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_pkt</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
