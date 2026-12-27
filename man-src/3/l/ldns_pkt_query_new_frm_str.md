---

title: "ldns_pkt_query_new_frm_str(3)"
name: "ldns_pkt_query_new_frm_str"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_pkt_query_new_frm_str/"
description: "ldns_pkt_new, ldns_pkt_free, ldns_pkt_print, ldns_pkt_query_new, ldns_pkt_query_new_frm_str, ldns_pkt_reply_type – ldns_pkt creation, destruction and printing"
---

<p>ldns_pkt_new, ldns_pkt_free, ldns_pkt_print, ldns_pkt_query_new, ldns_pkt_query_new_frm_str, ldns_pkt_reply_type – ldns_pkt creation, destruction and printing</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_pkt* ldns_pkt_new(void);
void ldns_pkt_free(ldns_pkt *packet);
void ldns_pkt_print(FILE *output, const ldns_pkt *pkt);
ldns_pkt* ldns_pkt_query_new(ldns_rdf *rr_name, ldns_rr_type rr_type, ldns_rr_class rr_class, uint16_t flags);
ldns_status ldns_pkt_query_new_frm_str(ldns_pkt **p, const char *rr_name, ldns_rr_type rr_type, ldns_rr_class rr_class , uint16_t flags);
ldns_pkt_type ldns_pkt_reply_type(const ldns_pkt *p);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_pkt_new</i>() allocates and initializes a ldns_pkt structure. <br/> Returns pointer to the new packet</p>
<p><i>ldns_pkt_free</i>() frees the packet structure and all data that it contains. <br/> <b>packet</b>: The packet structure to free <br/> Returns void</p>
<p><i>ldns_pkt_print</i>() Prints the data in the DNS packet to the given file stream (in presentation format)</p>
<p><b>output</b>: the file stream to print to <br/> <b>pkt</b>: the packet to print <br/> Returns void</p>
<p><i>ldns_pkt_query_new</i>() creates a packet with a query in it for the given name, type and class. <br/> <b>rr_name</b>: the name to query for (not copied). The returned packet will take ownership of rr_name, so the caller should not free it. <br/> <b>rr_type</b>: the type to query for <br/> <b>rr_class</b>: the class to query for <br/> <b>flags</b>: packet flags <br/> Returns ldns_pkt* a pointer to the new pkt</p>
<p><i>ldns_pkt_query_new_frm_str</i>() creates a query packet for the given name, type, class. <br/> <b>p</b>: the packet to be returned <br/> <b>rr_name</b>: the name to query for (as string) <br/> <b>rr_type</b>: the type to query for <br/> <b>rr_class</b>: the class to query for <br/> <b>flags</b>: packet flags <br/> Returns LDNS_STATUS_OK or a ldns_status mesg with the error</p>
<p><i>ldns_pkt_reply_type</i>() looks inside the packet to determine what kind of packet it is, AUTH, NXDOMAIN, REFERRAL, etc. <br/> <b>p</b>: the packet to examine <br/> Returns the type of packet</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_pkt</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
