---

title: "ldns_dnssec_verify_denial_nsec3(3)"
name: "ldns_dnssec_verify_denial_nsec3"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dnssec_verify_denial_nsec3/"
description: "ldns_dnssec_verify_denial, ldns_dnssec_verify_denial_nsec3 – verify denial of existence"
---

<p>ldns_dnssec_verify_denial, ldns_dnssec_verify_denial_nsec3 – verify denial of existence</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_status ldns_dnssec_verify_denial(ldns_rr *rr, ldns_rr_list *nsecs, ldns_rr_list *rrsigs);
ldns_status ldns_dnssec_verify_denial_nsec3(ldns_rr *rr, ldns_rr_list *nsecs, ldns_rr_list *rrsigs, ldns_pkt_rcode packet_rcode, ldns_rr_type packet_qtype, bool packet_nodata);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dnssec_verify_denial</i>() denial is not just a river in egypt</p>
<p><b>rr</b>: The (query) RR to check the denial of existence for <br/> <b>nsecs</b>: The list of NSEC RRs that are supposed to deny the existence of the RR <br/> <b>rrsigs</b>: The RRSIG RR covering the NSEC RRs <br/> Returns LDNS_STATUS_OK if the NSEC RRs deny the existence, error code containing the reason they do not otherwise</p>
<p><i>ldns_dnssec_verify_denial_nsec3</i>() Denial of existence using NSEC3 records Since NSEC3 is a bit more complicated than normal denial, some context arguments are needed</p>
<p><b>rr</b>: The (query) RR to check the denial of existence for <br/> <b>nsecs</b>: The list of NSEC3 RRs that are supposed to deny the existence of the RR <br/> <b>rrsigs</b>: The RRSIG rr covering the NSEC RRs <br/> <b>packet_rcode</b>: The RCODE value of the packet that provided the NSEC3 RRs <br/> <b>packet_qtype</b>: The original query RR type <br/> <b>packet_nodata</b>: True if the providing packet had an empty ANSWER section <br/> Returns LDNS_STATUS_OK if the NSEC3 RRs deny the existence, error code containing the reason they do not otherwise</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_dnssec_trust_tree</i>, <i>ldns_dnssec_data_chain</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
