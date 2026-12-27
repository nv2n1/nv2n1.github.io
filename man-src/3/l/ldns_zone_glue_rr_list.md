---

title: "ldns_zone_glue_rr_list(3)"
name: "ldns_zone_glue_rr_list"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_zone_glue_rr_list/"
description: "ldns_zone_sort, ldns_zone_glue_rr_list – sort a zone and get the glue records"
---

<p>ldns_zone_sort, ldns_zone_glue_rr_list – sort a zone and get the glue records</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
void ldns_zone_sort(ldns_zone *zone);
ldns_rr_list* ldns_zone_glue_rr_list(const ldns_zone *z);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_zone_sort</i>() Sort the rrs in a zone, with the current impl. this is slow <br/> <b>zone</b>: the zone to sort</p>
<p><i>ldns_zone_glue_rr_list</i>() Retrieve all resource records from the zone that are glue records. The resulting list does are pointer references to the zone's data.</p>
<p>Due to the current zone implementation (as a list of rr's), this function is extremely slow. Another (probably better) way to do this is to use an ldns_dnssec_zone structure and the ldns_dnssec_mark_and_get_glue() function.</p>
<p><b>z</b>: the zone to look for glue <br/> Returns the rr_list with the glue</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_zone</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
