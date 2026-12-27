---

title: "ldns_dnssec_rrs_add_rr(3)"
name: "ldns_dnssec_rrs_add_rr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dnssec_rrs_add_rr/"
description: "ldns_dnssec_rrs_new, ldns_dnssec_rrs_free, ldns_dnssec_rrs_add_rr, ldns_dnssec_rrs_print – functions for ldns_dnssecrrs"
---

<p>ldns_dnssec_rrs_new, ldns_dnssec_rrs_free, ldns_dnssec_rrs_add_rr, ldns_dnssec_rrs_print – functions for ldns_dnssecrrs</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_dnssec_rrs_new();
void ldns_dnssec_rrs_free(ldns_dnssec_rrs *rrs);
ldns_status ldns_dnssec_rrs_add_rr(ldns_dnssec_rrs *rrs, ldns_rr *rr);
void ldns_dnssec_rrs_print(FILE *out, const ldns_dnssec_rrs *rrs);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dnssec_rrs_new</i>()</p>
<p><i>ldns_dnssec_rrs_free</i>() Frees the list of rrs, but *not* the individual ldns_rr records contained in the list</p>
<p><b>rrs</b>: the data structure to free</p>
<p><i>ldns_dnssec_rrs_add_rr</i>() Adds an RR to the list of RRs. The list will remain ordered. If an equal RR already exists, this RR will not be added.</p>
<p><b>rrs</b>: the list to add to <br/> <b>rr</b>: the RR to add <br/> Returns LDNS_STATUS_OK on success and LDNS_STATUS_EQUAL_ERR when and RR with equal ownername, class, type and rdata already exists.</p>
<p><i>ldns_dnssec_rrs_print</i>() Prints the given rrs to the file descriptor</p>
<p><b>out</b>: the file descriptor to print to <br/> <b>rrs</b>: the list of RRs to print</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_dnssec_zone</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
