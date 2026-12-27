---

title: "ldns_dnssec_rrsets(3)"
name: "ldns_dnssec_rrsets"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_dnssec_rrsets/"
description: "ldns_dnssec_zone, ldns_dnssec_name, ldns_dnssec_rrs, ldns_dnssec_rrsets – data structures"
---

<p>ldns_dnssec_zone, ldns_dnssec_name, ldns_dnssec_rrs, ldns_dnssec_rrsets – data structures</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_dnssec_zone();</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_dnssec_zone</i>()</p>
<p><i>ldns_dnssec_name</i> <br/> Structure containing all resource records for a domain name <br/> Including the derived NSEC3, if present <br/> struct ldns_struct_dnssec_name <br/> { <br/> /** <br/> * pointer to a dname containing the name. <br/> * Usually points to the owner name of the first RR of the first RRset <br/> */ <br/> ldns_rdf *name; <br/> /** <br/> * Usually, the name is a pointer to the owner name of the first rr for <br/> * this name, but sometimes there is no actual data to point to, <br/> * for instance in <br/> * names representing empty nonterminals. If so, set name_alloced to true to <br/> * indicate that this data must also be freed when the name is freed <br/> */ <br/> bool name_alloced; <br/> /** <br/> * The rrsets for this name <br/> */ <br/> ldns_dnssec_rrsets *rrsets; <br/> /** <br/> * NSEC pointing to the next name (or NSEC3 pointing to the next NSEC3) <br/> */ <br/> ldns_rr *nsec; <br/> /** <br/> * signatures for the NSEC record <br/> */ <br/> ldns_dnssec_rrs *nsec_signatures; <br/> /** <br/> * Unlike what the name is_glue suggests, this field is set to true by <br/> * ldns_dnssec_zone_mark_glue() or ldns_dnssec_zone_mark_and_get_glue() <br/> * when the name, this dnssec_name struct represents, is occluded. <br/> * Names that contain other occluded rrsets and records with glue on <br/> * the delegation point will NOT have this bool set to true. <br/> * This field should NOT be read directly, but only via the <br/> * ldns_dnssec_name_is_glue() function! <br/> */ <br/> bool is_glue; <br/> /** <br/> * pointer to store the hashed name (only used when in an NSEC3 zone <br/> */ <br/> ldns_rdf *hashed_name; <br/> };</p>
<p>typedef struct ldns_struct_dnssec_name ldns_dnssec_name;</p>
<p><i>ldns_dnssec_rrs</i> <br/> Singly linked list of rrs <br/> struct ldns_struct_dnssec_rrs <br/> { <br/> ldns_rr *rr; <br/> ldns_dnssec_rrs *next; <br/> };</p>
<p>typedef struct ldns_struct_dnssec_rrs ldns_dnssec_rrs;</p>
<p><i>ldns_dnssec_rrsets</i> <br/> Singly linked list of RRsets <br/> struct ldns_struct_dnssec_rrsets <br/> { <br/> ldns_dnssec_rrs *rrs; <br/> ldns_rr_type type; <br/> ldns_dnssec_rrs *signatures; <br/> ldns_dnssec_rrsets *next; <br/> };</p>
<p>typedef struct ldns_struct_dnssec_rrsets ldns_dnssec_rrsets;</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_dnssec_zone_new</i>, <i>ldns_dnssec_name_new</i>, <i>ldns_dnssec_rrs_new</i>, <i>ldns_dnssec_rrsets_new</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
