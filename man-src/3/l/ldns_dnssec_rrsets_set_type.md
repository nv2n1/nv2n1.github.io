---

title: "ldns_dnssec_rrsets_set_type(3)"
name: "ldns_dnssec_rrsets_set_type"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dnssec_rrsets_set_type/"
description: "ldns_dnssec_rrsets_new, ldns_dnssec_rrsets_free, ldns_dnssec_rrsets_type, ldns_dnssec_rrsets_set_type, ldns_dnssec_rrsets_add_rr, ldns_dnssec_rrsets_print – functions for ldns_dnssec_rrsets"
---

<p>ldns_dnssec_rrsets_new, ldns_dnssec_rrsets_free, ldns_dnssec_rrsets_type, ldns_dnssec_rrsets_set_type, ldns_dnssec_rrsets_add_rr, ldns_dnssec_rrsets_print – functions for ldns_dnssec_rrsets</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_dnssec_rrsets* ldns_dnssec_rrsets_new(void);
void ldns_dnssec_rrsets_free(ldns_dnssec_rrsets *rrsets);
ldns_rr_type ldns_dnssec_rrsets_type(const ldns_dnssec_rrsets *rrsets);
ldns_status ldns_dnssec_rrsets_set_type(ldns_dnssec_rrsets *rrsets, ldns_rr_type type);
ldns_status ldns_dnssec_rrsets_add_rr(ldns_dnssec_rrsets *rrsets, ldns_rr *rr);
void ldns_dnssec_rrsets_print(FILE *out, const ldns_dnssec_rrsets *rrsets, bool follow);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dnssec_rrsets_new</i>() Creates a new list (entry) of RRsets <br/> Returns the newly allocated structure</p>
<p><i>ldns_dnssec_rrsets_free</i>() Frees the list of rrsets and their rrs, but *not* the ldns_rr records in the sets</p>
<p><b>rrsets</b>: the data structure to free</p>
<p><i>ldns_dnssec_rrsets_type</i>() Returns the rr type of the rrset (that is head of the given list)</p>
<p><b>rrsets</b>: the rrset to get the type of <br/> Returns the rr type</p>
<p><i>ldns_dnssec_rrsets_set_type</i>() Sets the RR type of the rrset (that is head of the given list)</p>
<p><b>rrsets</b>: the rrset to set the type of <br/> <b>type</b>: the type to set <br/> Returns LDNS_STATUS_OK on success</p>
<p><i>ldns_dnssec_rrsets_add_rr</i>() Add an ldns_rr to the corresponding RRset in the given list of RRsets. If it is not present, add it as a new RRset with 1 record.</p>
<p><b>rrsets</b>: the list of rrsets to add the RR to <br/> <b>rr</b>: the rr to add to the list of rrsets <br/> Returns LDNS_STATUS_OK on success and LDNS_STATUS_EQUAL_ERR when and RR with equal ownername, class, type and rdata already exists.</p>
<p><i>ldns_dnssec_rrsets_print</i>() Print the given list of rrsets to the given file descriptor</p>
<p><b>out</b>: the file descriptor to print to <br/> <b>rrsets</b>: the list of RRsets to print <br/> <b>follow</b>: if set to false, only print the first RRset</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_dnssec_zone</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
