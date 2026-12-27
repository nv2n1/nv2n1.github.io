---

title: "ldns_zone_set_soa(3)"
name: "ldns_zone_set_soa"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldns_zone_set_soa/"
description: "ldns_zone_set_rrs, ldns_zone_set_soa – ldns_zone set content"
---

<p>ldns_zone_set_rrs, ldns_zone_set_soa – ldns_zone set content</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;ldns/ldns.h&gt;
void ldns_zone_set_rrs(ldns_zone *z, ldns_rr_list *rrlist);
void ldns_zone_set_soa(ldns_zone *z, ldns_rr *soa);</code></pre><h2>DESCRIPTION</h2>
<p><i>ldns_zone_set_rrs</i>() Set the zone's contents <br/> <b>z</b>: the zone to put the new soa in <br/> <b>rrlist</b>: the rrlist to use</p>
<p><i>ldns_zone_set_soa</i>() Set the zone's soa record <br/> <b>z</b>: the zone to put the new soa in <br/> <b>soa</b>: the soa to set</p> <h2>AUTHOR</h2>
<p>The ldns team at NLnet Labs.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs to dns-team@nlnetlabs.nl or on GitHub at https://github.com/NLnetLabs/ldns/issues</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2006 NLnet Labs.</p>
<p>Licensed under the BSD License. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><i>ldns_zone</i>, <i>ldns_zone_rrs</i>, <i>ldns_zone_soa</i>. And <b>perldoc Net::DNS</b>, <b>RFC1034</b>, <b>RFC1035</b>, <b>RFC4033</b>, <b>RFC4034</b> and <b>RFC4035</b>.</p> <h2>REMARKS</h2>
<p>This manpage was automatically generated from the ldns source code.</p>
