---

title: "ldns_dnssec_name_find_rrset(3)"
name: "ldns_dnssec_name_find_rrset"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dnssec_name_find_rrset/"
description: "ldns_dnssec_name_new, ldns_dnssec_name_new_frm_rr, ldns_dnssec_name_free, ldns_dnssec_name_name, ldns_dnssec_name_set_name, ldns_dnssec_name_set_nsec, ldns_dnssec_name_cmp, ldns_dnssec_name_add_rr, ldns_dnssec_name_find_rrset, ldns_dnssec_name_print – functions for ldns_dnssec_name"
---

<p>ldns_dnssec_name_new, ldns_dnssec_name_new_frm_rr, ldns_dnssec_name_free, ldns_dnssec_name_name, ldns_dnssec_name_set_name, ldns_dnssec_name_set_nsec, ldns_dnssec_name_cmp, ldns_dnssec_name_add_rr, ldns_dnssec_name_find_rrset, ldns_dnssec_name_print - functions for ldns_dnssec_name</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_dnssec_name* ldns_dnssec_name_new(void);
ldns_dnssec_name* ldns_dnssec_name_new_frm_rr(ldns_rr *rr);
void ldns_dnssec_name_free(ldns_dnssec_name *name);
ldns_rdf* ldns_dnssec_name_name(const ldns_dnssec_name *name);
void ldns_dnssec_name_set_name(ldns_dnssec_name *name, ldns_rdf *dname);
void ldns_dnssec_name_set_nsec(ldns_dnssec_name *name, ldns_rr *nsec);
int ldns_dnssec_name_cmp(const void *a, const void *b);
ldns_status ldns_dnssec_name_add_rr(ldns_dnssec_name *name, ldns_rr *rr);
ldns_dnssec_rrsets* ldns_dnssec_name_find_rrset(const ldns_dnssec_name *name, ldns_rr_type type);
void ldns_dnssec_name_print(FILE *out, const ldns_dnssec_name *name);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dnssec_name_new</i>() Create a new data structure for a dnssec name <br/> Returns the allocated structure</p>
<p><i>ldns_dnssec_name_new_frm_rr</i>() Create a new data structure for a dnssec name for the given RR</p>
<p><b>rr</b>: the RR to derive properties from, and to add to the name</p>
<p><i>ldns_dnssec_name_free</i>() Frees the name structure and its rrs and rrsets. Individual ldns_rr records therein are not freed</p>
<p><b>name</b>: the structure to free</p>
<p><i>ldns_dnssec_name_name</i>() Returns the domain name of the given dnssec_name structure</p>
<p><b>name</b>: the dnssec name to get the domain name from <br/> Returns the domain name</p>
<p><i>ldns_dnssec_name_set_name</i>() Sets the domain name of the given dnssec_name structure</p>
<p><b>name</b>: the dnssec name to set the domain name of <br/> <b>dname</b>: the domain name to set it to. This data is *not* copied.</p>
<p><i>ldns_dnssec_name_set_nsec</i>() Sets the NSEC(3) RR of the given dnssec_name structure</p>
<p><b>name</b>: the dnssec name to set the domain name of <br/> <b>nsec</b>: the nsec rr to set it to. This data is *not* copied.</p>
<p><i>ldns_dnssec_name_cmp</i>() Compares the domain names of the two arguments in their canonical ordering.</p>
<p><b>a</b>: The first dnssec_name to compare <br/> <b>b</b>: The second dnssec_name to compare <br/> Returns -1 if the domain name of a comes before that of b in canonical ordering, 1 if it is the other way around, and 0 if they are equal</p>
<p><i>ldns_dnssec_name_add_rr</i>() Inserts the given rr at the right place in the current dnssec_name No checking is done whether the name matches</p>
<p><b>name</b>: The ldns_dnssec_name to add the RR to <br/> <b>rr</b>: The RR to add <br/> Returns LDNS_STATUS_OK on success and LDNS_STATUS_EQUAL_ERR when and RR with equal ownername, class, type and rdata already exists, and an error code otherwise</p>
<p><i>ldns_dnssec_name_find_rrset</i>() Find the RRset with the given type in within this name structure</p>
<p><b>name</b>: the name to find the RRset in <br/> <b>type</b>: the type of the RRset to find <br/> Returns the RRset, or NULL if not present</p>
<p><i>ldns_dnssec_name_print</i>() Prints the RRs in the dnssec name structure to the given file descriptor</p>
<p><b>out</b>: the file descriptor to print to <br/> <b>name</b>: the name structure to print the contents of</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_dnssec_zone</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
