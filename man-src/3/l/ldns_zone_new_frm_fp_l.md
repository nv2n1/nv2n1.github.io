---

title: "ldns_zone_new_frm_fp_l(3)"
name: "ldns_zone_new_frm_fp_l"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_zone_new_frm_fp_l/"
description: "ldns_zone, ldns_zone_new, ldns_zone_free, ldns_zone_deep_free, ldns_zone_new_frm_fp, ldns_zone_new_frm_fp_l, ldns_zone_print, ldns_zone_print_fmt – ldns_zone creation, destruction and printing"
---

<p>ldns_zone, ldns_zone_new, ldns_zone_free, ldns_zone_deep_free, ldns_zone_new_frm_fp, ldns_zone_new_frm_fp_l, ldns_zone_print, ldns_zone_print_fmt – ldns_zone creation, destruction and printing</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
ldns_zone * ldns_zone_new(void);
void ldns_zone_free(ldns_zone *zone);
void ldns_zone_deep_free(ldns_zone *zone);
ldns_status ldns_zone_new_frm_fp(ldns_zone **z, FILE *fp, const ldns_rdf *origin, uint32_t ttl, ldns_rr_class c);
ldns_status ldns_zone_new_frm_fp_l(ldns_zone **z, FILE *fp, const ldns_rdf *origin, uint32_t ttl, ldns_rr_class c, int *line_nr);
void ldns_zone_print(FILE *output, const ldns_zone *z);
void ldns_zone_print_fmt(FILE *output, const ldns_output_format *fmt, const ldns_zone *z);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_zone</i> <br/> DNS Zone</p>
<p>A list of RR's with some <br/> extra information which comes from the SOA RR <br/> Note: nothing has been done to make this efficient (yet). <br/> struct ldns_struct_zone <br/> { <br/> <b>the soa defines a zone:</b> <br/> ldns_rr 	*_soa; <br/> /* basically a zone is a list of rr's */ <br/> ldns_rr_list 	*_rrs; <br/> /* we could change this to be a b-tree etc etc todo */ <br/> }; <br/> typedef struct ldns_struct_zone ldns_zone;	</p>
<p><i>ldns_zone_new</i>() create a new ldns_zone structure <br/> Returns a pointer to a ldns_zone structure</p>
<p><i>ldns_zone_free</i>() Frees the allocated memory for the zone, and the rr_list structure in it <br/> <b>zone</b>: the zone to free</p>
<p><i>ldns_zone_deep_free</i>() Frees the allocated memory for the zone, the soa rr in it, and the rr_list structure in it, including the rr's in that. etc. <br/> <b>zone</b>: the zone to free</p>
<p><i>ldns_zone_new_frm_fp</i>() Create a new zone from a file <br/> <b>z</b>: the new zone <br/> <b>*fp</b>: the filepointer to use <br/> <b>*origin</b>: the zones' origin <br/> <b>ttl</b>: default ttl to use <br/> <b>c</b>: default class to use (IN)</p>
<p>Returns ldns_status mesg with an error or LDNS_STATUS_OK</p>
<p><i>ldns_zone_new_frm_fp_l</i>() Create a new zone from a file, keep track of the line numbering <br/> <b>z</b>: the new zone <br/> <b>*fp</b>: the filepointer to use <br/> <b>*origin</b>: the zones' origin <br/> <b>ttl</b>: default ttl to use <br/> <b>c</b>: default class to use (IN) <br/> <b>line_nr</b>: used for error msg, to get to the line number</p>
<p>Returns ldns_status mesg with an error or LDNS_STATUS_OK</p>
<p><i>ldns_zone_print</i>() Print a zone structure * to output. Note the SOA record is included in this output <br/> <b>output</b>: the fd to print to <br/> <b>z</b>: the zone to print</p>
<p><i>ldns_zone_print_fmt</i>() Print a zone structure * to output. Note the SOA record is included in this output <br/> <b>output</b>: the fd to print to <br/> <b>fmt</b>: format of the textual representation <br/> <b>z</b>: the zone to print</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
