---

title: "ldns_dnssec_zone_add_empty_nonterminals(3)"
name: "ldns_dnssec_zone_add_empty_nonterminals"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dnssec_zone_add_empty_nonterminals/"
description: "ldns_dnssec_zone_find_rrset, ldns_dnssec_zone_new, ldns_dnssec_zone_free, ldns_dnssec_zone_add_rr, ldns_dnssec_zone_names_print, ldns_dnssec_zone_print, ldns_dnssec_zone_add_empty_nonterminals – functions for ldns_dnssec_zone"
---

<p>ldns_dnssec_zone_find_rrset, ldns_dnssec_zone_new, ldns_dnssec_zone_free, ldns_dnssec_zone_add_rr, ldns_dnssec_zone_names_print, ldns_dnssec_zone_print, ldns_dnssec_zone_add_empty_nonterminals – functions for ldns_dnssec_zone</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_dnssec_rrsets* ldns_dnssec_zone_find_rrset(const ldns_dnssec_zone *zone, const ldns_rdf *dname, ldns_rr_type type);
ldns_dnssec_zone* ldns_dnssec_zone_new(void);
void ldns_dnssec_zone_free(ldns_dnssec_zone *zone);
ldns_status ldns_dnssec_zone_add_rr(ldns_dnssec_zone *zone, ldns_rr *rr);
void ldns_dnssec_zone_names_print(FILE *out, const ldns_rbtree_t *tree, bool print_soa);
void ldns_dnssec_zone_print(FILE *out, const ldns_dnssec_zone *zone);
ldns_status ldns_dnssec_zone_add_empty_nonterminals(ldns_dnssec_zone *zone);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dnssec_zone_find_rrset</i>() Find the RRset with the given name and type in the zone</p>
<p><b>zone</b>: the zone structure to find the RRset in <br/> <b>dname</b>: the domain name of the RRset to find <br/> <b>type</b>: the type of the RRset to find <br/> Returns the RRset, or NULL if not present</p>
<p><i>ldns_dnssec_zone_new</i>() Creates a new dnssec_zone structure <br/> Returns the allocated structure</p>
<p><i>ldns_dnssec_zone_free</i>() Frees the given zone structure, and its rbtree of dnssec_names Individual ldns_rr RRs within those names are *not* freed <br/> <b>*zone</b>: the zone to free</p>
<p><i>ldns_dnssec_zone_add_rr</i>() Adds the given RR to the zone. It find whether there is a dnssec_name with that name present. If so, add it to that, if not create a new one. Special handling of NSEC and RRSIG provided</p>
<p><b>zone</b>: the zone to add the RR to <br/> <b>rr</b>: The RR to add <br/> Returns LDNS_STATUS_OK on success and LDNS_STATUS_EQUAL_ERR when and RR with equal ownername, class, type and rdata already exists, and an error code otherwise</p>
<p><i>ldns_dnssec_zone_names_print</i>() Prints the rbtree of ldns_dnssec_name structures to the file descriptor</p>
<p><b>out</b>: the file descriptor to print the names to <br/> <b>tree</b>: the tree of ldns_dnssec_name structures to print <br/> <b>print_soa</b>: if true, print SOA records, if false, skip them</p>
<p><i>ldns_dnssec_zone_print</i>() Prints the complete zone to the given file descriptor</p>
<p><b>out</b>: the file descriptor to print to <br/> <b>zone</b>: the dnssec_zone to print</p>
<p><i>ldns_dnssec_zone_add_empty_nonterminals</i>() Adds explicit dnssec_name structures for the empty nonterminals in this zone. (this is needed for NSEC3 generation)</p>
<p><b>zone</b>: the zone to check for empty nonterminals return LDNS_STATUS_OK on success.</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_dnssec_zone</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
